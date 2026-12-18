#!/usr/bin/env python3
"""Render slides.json menjadi JPEG 1080x1350 + laporan layout untuk lint.

Pakai dari akar repo:
    python3 tools/render.py runs/2026-12-14/MO/slides.json

Hasil di folder yang sama dengan slides.json:
    01.jpg, 02.jpg, ...      slide final (RGB, sRGB, tanpa ICC)
    kontak.jpg               semua slide di lebar 360 px (pratinjau HP) untuk QA
    render/laporan.json      posisi tiap elemen, overflow, font; dibaca tools/lint.py
    render/NN.html           HTML per slide (bisa dibuka di browser untuk debug)

Format slides.json dijelaskan di templates/README.md.
"""
import argparse, html, json, re, sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
BRAND = ROOT / 'brand'
CSS = ROOT / 'templates' / 'slide.css'
W, H = 1080, 1350
LOGO = {'terang': 'ungu.svg', 'lavender': 'abu.svg', 'gelap': 'putih.svg'}   # L-01
TEMA = set(LOGO)
PANAH = '<svg viewBox="0 0 24 24"><path d="M4 12h14M12 5l7 7-7 7" stroke="#fff" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CEK = '<svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5" stroke="#fff" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'


_G = 'fill="none" stroke="#111" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"'
IKON = {
    'centang': '<svg viewBox="0 0 22 14"><path d="M1 7.5l4 4L13 2.5M8 11.5L17 2.5" fill="none" stroke="#3FA9F5" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    'kembali': f'<svg viewBox="0 0 14 24"><path d="M12 2L2 12l10 10" {_G} stroke-width="2.4"/></svg>',
    'telepon': f'<svg viewBox="0 0 24 24"><path d="M5 3h4l2 5-2.5 1.5a11 11 0 005 5L15 12l5 2v4a2 2 0 01-2 2A16 16 0 013 5a2 2 0 012-2z" {_G}/></svg>',
    'panah_bawah': f'<svg viewBox="0 0 12 8" style="height:9px"><path d="M1 1l5 5 5-5" {_G}/></svg>',
    'tambah': f'<svg viewBox="0 0 24 24"><path d="M12 4v16M4 12h16" {_G} stroke-width="2"/></svg>',
    'stiker': f'<svg viewBox="0 0 24 24"><path d="M20 12a8 8 0 11-8-8h8v8zM20 12c-5 0-8 3-8 8" {_G}/></svg>',
    'kamera': f'<svg viewBox="0 0 26 22"><path d="M3 6h5l2-3h6l2 3h5v13H3z" {_G}/><circle cx="13" cy="12" r="4" {_G}/></svg>',
    'mic': f'<svg viewBox="0 0 20 26"><rect x="6" y="2" width="8" height="14" rx="4" {_G}/><path d="M2 12a8 8 0 0016 0M10 20v4" {_G}/></svg>',
    'sinyal': '<svg viewBox="0 0 22 14"><rect x="0" y="9" width="4" height="5" rx="1"/><rect x="6" y="6" width="4" height="8" rx="1"/><rect x="12" y="3" width="4" height="11" rx="1"/><rect x="18" y="0" width="4" height="14" rx="1"/></svg>',
    'wifi': '<svg viewBox="0 0 20 14"><path d="M10 13l3-3.5a4.5 4.5 0 00-6 0zM3.5 6.5a9 9 0 0113 0l-2 2a6 6 0 00-9 0zM0.5 3.5a13.5 13.5 0 0119 0l-1.6 1.7a11 11 0 00-15.8 0z"/></svg>',
    'baterai': '<svg viewBox="0 0 30 14"><rect x="0.8" y="0.8" width="25" height="12.4" rx="3.5" fill="none" stroke="#111" stroke-width="1.3"/><rect x="3" y="3" width="20.5" height="8" rx="2"/><rect x="27.3" y="4.5" width="2" height="5" rx="1"/></svg>',
}


class SalahFormat(ValueError):
    pass


def fmt(teks):
    """Markup sebaris: ==sorotan ungu==, _aksen Playfair italic_, **tebal**, baris baru = <br>."""
    s = html.escape(str(teks))
    s = re.sub(r'==(.+?)==', r'<span class="sorot">\1</span>', s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
    s = re.sub(r'(?<![\w/])_(.+?)_(?![\w])', r'<span class="aksen">\1</span>', s)
    return s.replace('\n', '<br>')


def uri(p):
    return Path(p).resolve().as_uri()


class Slide:
    def __init__(self, data, folder, nomor, izinkan_slot=False):
        self.d, self.folder, self.nomor, self.izinkan_slot = data, folder, nomor, izinkan_slot

    def src(self, path, boleh_slot=False):
        p = (self.folder / path) if not str(path).startswith('brand/') else ROOT / path
        if not p.is_file():
            if boleh_slot and self.izinkan_slot and str(path).startswith('aset/'):
                return None   # slot ilustrasi: diisi Codex (workflow/dua-mesin.md)
            raise SalahFormat(f'slide {self.nomor}: gambar tidak ditemukan: {path}')
        return p

    def tinggi(self, b, default='sisa'):
        t = b.get('tinggi', default)
        if t == 'sisa':
            return ' isi-sisa', ''
        if isinstance(t, int) and 40 <= t <= 1100:
            return '', f'height:{t}px;flex:none;'
        raise SalahFormat(f'slide {self.nomor}: tinggi harus "sisa" atau angka 40-1100, bukan {t!r}')

    def blok(self, b):
        jenis = b.get('blok')
        f = getattr(self, 'b_' + str(jenis), None)
        if not f:
            raise SalahFormat(f'slide {self.nomor}: blok tidak dikenal: {jenis!r}')
        return f(b)

    def b_judul(self, b):
        uk = b.get('ukuran', 'l')
        if uk not in ('xl', 'l', 'm', 's'):
            raise SalahFormat(f'slide {self.nomor}: ukuran judul xl/l/m/s')
        rata = ' tengah' if b.get('rata') == 'tengah' else ''
        dek = ''
        if b.get('dekoratif'):
            warna = b.get('warna', 'biru')
            if warna not in ('biru', 'ungu', 'hitam', 'lime', 'putih'):
                raise SalahFormat(f'slide {self.nomor}: warna judul dekoratif biru/ungu/hitam/lime/putih')
            dek = f' dekoratif warna-{warna}'
        return f'<h1 class="judul {uk}{rata}{dek}" data-peran="judul" data-dekoratif="{1 if dek else 0}">{fmt(b["teks"])}</h1>'

    def b_teks(self, b):
        uk = b.get('ukuran', '')
        if uk not in ('', 'besar', 'kecil'):
            raise SalahFormat(f'slide {self.nomor}: ukuran teks besar/kecil')
        rata = ' tengah' if b.get('rata') == 'tengah' else ''
        return f'<p class="teks {uk}{rata}" data-peran="teks">{fmt(b["teks"])}</p>'

    def b_dorong(self, b):
        return '<div class="dorong"></div>'

    def img_attrs(self, b):
        p = self.src(b['src'], boleh_slot=True)
        jenis = b.get('jenis', 'ilustrasi')
        if jenis not in ('maskot', 'ilustrasi', 'latar'):
            raise SalahFormat(f'slide {self.nomor}: jenis gambar maskot/ilustrasi/latar')
        if p is None:
            return (f'<div class="slot" data-peran="gambar" data-slot="1" data-jenis="{jenis}" '
                    f'data-src="{html.escape(str(b["src"]))}" data-pos="50% 50%" data-cermin="0" '
                    f'data-boleh-tumpuk="{1 if b.get("boleh_tumpuk") else 0}" data-close-up="{1 if b.get("close_up") else 0}">'
                    f'<span>SLOT {html.escape(jenis.upper())}<br>{html.escape(str(b["src"]))}</span></div>')
        h = {'kiri': '0%', 'tengah': '50%', 'kanan': '100%'}[b.get('rata', 'tengah')]
        v = {'atas': '0%', 'tengah': '50%', 'bawah': '100%'}[b.get('rata_v', 'tengah')]
        flip = 'transform:scaleX(-1);' if b.get('cermin') else ''
        return (f'<img src="{uri(p)}" style="object-position:{h} {v};{flip}" data-peran="gambar" '
                f'data-jenis="{jenis}" data-src="{html.escape(str(b["src"]))}" data-pos="{h} {v}" '
                f'data-cermin="{1 if b.get("cermin") else 0}" data-boleh-tumpuk="{1 if b.get("boleh_tumpuk") else 0}" '
                f'data-close-up="{1 if b.get("close_up") else 0}">')

    def b_gambar(self, b):
        kls, gaya = self.tinggi(b)
        return f'<div class="gambar{kls}" style="{gaya}">{self.img_attrs(b)}</div>'

    def b_dua_kartu(self, b):
        def kartu(k, sisi):
            return (f'<div class="kartu {sisi}" data-peran="kartu"><div class="label">{fmt(k.get("label", ""))}</div>'
                    f'<div class="isi-kartu">{fmt(k["isi"])}</div></div>')
        return (f'<div class="dua-kartu" data-peran="dua-kartu">{kartu(b["kiri"], "kiri")}'
                f'<div class="panah" data-peran="panah">{PANAH}</div>{kartu(b["kanan"], "kanan")}</div>')

    def b_angka_judul(self, b):
        return (f'<div class="angka-judul"><div class="angka" data-peran="judul">{html.escape(str(b["angka"]))}</div>'
                f'<h1 class="judul {b.get("ukuran", "m")}" data-peran="judul">{fmt(b["judul"])}</h1></div>')

    def b_daftar(self, b):
        rows = ''.join(f'<div class="butir" data-peran="butir"><div class="cek">{CEK}</div><div>'
                       f'<div class="j">{fmt(x["judul"])}</div>'
                       + (f'<div class="d">{fmt(x["isi"])}</div>' if x.get('isi') else '') + '</div></div>'
                       for x in b['butir'])
        return f'<div class="daftar">{rows}</div>'

    def b_ponsel(self, b):
        """Mockup iPhone + WhatsApp iOS. potong=true: hanya bagian atas HP, sisanya melewati tepi bawah (A-08)."""
        potong = bool(b.get('potong'))
        kls, gaya = ('', '') if potong else self.tinggi(b)
        if potong:
            kls = ' isi-sisa potong'
            th = int(b.get('tinggi_ponsel', 1180))
            gaya = f'--tinggi-ponsel:{th}px;'
        avatar = next((p for p in (BRAND / 'aset' / 'logo').glob('avatar.*')), None)
        av = (f'<div class="avatar" data-peran="avatar" data-avatar="asli"><img src="{uri(avatar)}"></div>' if avatar
              else '<div class="avatar hilang" data-peran="avatar" data-avatar="hilang"></div>')
        if not 1 <= len(b['chat']) <= 4:
            raise SalahFormat(f'slide {self.nomor}: chat 1-4 gelembung (A-04)')
        chat = ''
        for c in b['chat']:
            dari = c.get('dari')
            if dari not in ('user', 'memoris'):
                raise SalahFormat(f'slide {self.nomor}: chat.dari harus user/memoris')
            centang = IKON['centang'] if dari == 'user' else ''
            chat += (f'<div class="gelembung {dari}" data-peran="gelembung" data-dari="{dari}">{fmt(c["teks"])}'
                     f'<span class="meta" data-peran="meta" data-centang="{1 if centang else 0}">{html.escape(c.get("jam", ""))}{centang}</span></div>')
        rata = {"kiri": "flex-start", "kanan": "flex-end"}.get(b.get("rata"), "center")
        return (f'<div class="ponsel-wrap{kls}" data-peran="ponsel-wrap" style="{gaya}justify-content:{rata}">'
                f'<div class="ponsel" data-peran="ponsel" data-potong="{1 if potong else 0}"><div class="bezel"><div class="layar">'
                f'<div class="status"><span>{html.escape(b.get("jam_status", "12.43"))}</span><span class="pulau"></span>'
                f'<span class="ikon">{IKON["sinyal"]}{IKON["wifi"]}{IKON["baterai"]}</span></div>'
                f'<div class="wa-head" data-peran="wa-head"><span class="kembali">{IKON["kembali"]}{html.escape(str(b.get("belum_dibaca", 76)))}</span>'
                f'{av}<div class="nama">Memoris.id</div><div class="telp">{IKON["telepon"]}{IKON["panah_bawah"]}</div></div>'
                f'<div class="obrolan" data-peran="obrolan">{chat}</div>'
                f'<div class="ketik" data-peran="ketik">{IKON["tambah"]}<div class="kolom-ketik">{IKON["stiker"]}</div>{IKON["kamera"]}{IKON["mic"]}</div>'
                f'<div class="indikator"><span></span></div></div></div></div></div>')

    def b_baris(self, b):
        kolom = b['kolom']
        if len(kolom) != 2:
            raise SalahFormat(f'slide {self.nomor}: baris butuh tepat 2 kolom')
        kls, gaya = self.tinggi(b, default='sisa')
        rasio = b.get('rasio', '1fr 1fr')
        if not re.fullmatch(r'\d(\.\d{1,2})?fr \d(\.\d{1,2})?fr', rasio):
            raise SalahFormat(f'slide {self.nomor}: rasio seperti "1fr 1fr" atau "1.2fr 1fr"')
        isi = ''.join('<div class="kolom">' + ''.join(self.blok(x) for x in k) + '</div>' for k in kolom)
        return f'<div class="baris{kls}" style="{gaya}grid-template-columns:{rasio}">{isi}</div>'

    def tumpuk(self, t):
        x, y, w, h = (int(t[k]) for k in ('x', 'y', 'lebar', 'tinggi'))
        return f'<div class="tumpuk" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">{self.img_attrs(t)}</div>'

    def balon(self, t):
        x, y, w = (int(t[k]) for k in ('x', 'y', 'lebar'))
        gaya = t.get('gaya', 'dialog')
        ekor = t.get('ekor', 'bawah-kiri')
        if gaya not in ('dialog', 'papan') or ekor not in ('bawah-kiri', 'bawah-kanan', 'kiri', 'kanan'):
            raise SalahFormat(f'slide {self.nomor}: balon gaya dialog/papan, ekor bawah-kiri/bawah-kanan/kiri/kanan')
        miring = max(-8.0, min(8.0, float(t.get('miring', 0))))
        kls = 'papan' if gaya == 'papan' else f'ekor-{ekor}'
        return (f'<div class="balon {kls}" data-peran="balon" style="left:{x}px;top:{y}px;width:{w}px;'
                f'transform:rotate({miring}deg)">{fmt(t["teks"])}</div>')

    def html(self, css):
        d = self.d
        tema = d.get('tema', 'terang')
        if tema not in TEMA:
            raise SalahFormat(f'slide {self.nomor}: tema terang/lavender/gelap')
        kls = [f'slide tema-{tema}']
        if d.get('sumber'):
            kls.append('ada-sumber')
        if d.get('rata') in ('tengah', 'bawah'):
            kls.append('rata-' + d['rata'])
        logo = uri(BRAND / 'aset' / 'logo' / LOGO[tema])
        isi = ''.join(self.blok(b) for b in d.get('isi', []))
        lapis = ''.join(self.tumpuk(t) for t in d.get('tumpuk', []))
        lapis += ''.join(self.balon(t) for t in d.get('balon', []))
        latar = ''
        if d.get('latar'):
            kls.append('ada-latar')
            p = self.src(d['latar'], boleh_slot=True)
            if p is None:
                latar = (f'<div class="latar-penuh"><div class="slot" data-peran="latar" data-slot="1" data-src="{html.escape(d["latar"])}">'
                         f'<span>SLOT LATAR ADEGAN PENUH<br>{html.escape(d["latar"])}</span></div></div>')
            else:
                latar = (f'<div class="latar-penuh"><img src="{uri(p)}" data-peran="latar" data-src="{html.escape(d["latar"])}" '
                         f'style="object-position:{d.get("latar_posisi", "50% 50%")}"></div>')
        sumber = f'<div class="sumber" data-peran="sumber">{html.escape(d["sumber"])}</div>' if d.get('sumber') else ''
        return (f'<!doctype html><html lang="id"><head><meta charset="utf-8"><style>{css}</style></head><body>'
                f'<div class="{" ".join(kls)}" data-tema="{tema}" data-logo="{LOGO[tema]}">{latar}'
                f'<div class="header" data-peran="header"><img class="logo" src="{logo}" data-peran="logo">'
                f'<span class="kapsul" data-peran="kapsul">memoris.id</span></div><div class="garis"></div>'
                f'<div class="isi" data-peran="isi">{isi}</div>{lapis}{sumber}</div></body></html>')


UKUR = r"""async () => {
  await Promise.all(['700 40px Poppins', '400 40px Inter', 'italic 40px Playfair', '40px Dekoratif'].map(f => document.fonts.load(f)));
  await document.fonts.ready;
  await Promise.all([...document.images].map(i => i.complete ? 0 : new Promise(r => { i.onload = i.onerror = r; })));
  // V-25: baris judul berisi satu kata pendek akibat wrap otomatis ("kata yatim") -> kecilkan judul bertahap, maks 20%
  const baris = el => {
    const kata = [];
    const jalan = n => {
      if (n.nodeType === 3) {
        for (const m of n.textContent.matchAll(/\S+/g)) {
          const r = document.createRange(); r.setStart(n, m.index); r.setEnd(n, m.index + m[0].length);
          const k = r.getClientRects()[0]; if (k) kata.push({ t: m[0], y: k.top, h: k.height });
        }
      } else if (n.nodeName === 'BR') kata.push({ br: true });
      else n.childNodes.forEach(jalan);
    };
    jalan(el);
    const segmen = []; let s = [];
    for (const k of kata) { if (k.br) { segmen.push(s); s = []; } else s.push(k); }
    segmen.push(s);
    const yatim = [];
    for (const sg of segmen) {
      if (sg.length < 2) continue;
      const grup = [];
      for (const k of sg) { const g = grup.find(x => Math.abs(x.y - k.y) < k.h * 0.5); if (g) g.k.push(k.t); else grup.push({ y: k.y, k: [k.t] }); }
      for (const g of grup) if (g.k.length === 1 && g.k[0].replace(/[^\p{L}\p{N}]/gu, '').length <= 7) yatim.push(g.k[0]);
    }
    return yatim;
  };
  for (const el of document.querySelectorAll('.judul')) {
    const awal = parseFloat(getComputedStyle(el).fontSize);
    let skala = 1;
    while (baris(el).length && skala > 0.8) { skala -= 0.03; el.style.fontSize = (awal * skala) + 'px'; }
    if (baris(el).length) el.style.fontSize = awal + 'px';
    el.dataset.skala = skala.toFixed(2);
    el.dataset.yatim = baris(el).join(' ');
  }
  const out = [];
  for (const el of document.querySelectorAll('[data-peran]')) {
    const r = el.getBoundingClientRect();
    const o = { peran: el.dataset.peran, x: r.left, y: r.top, w: r.width, h: r.height,
                luber_v: el.scrollHeight - el.clientHeight, luber_h: el.scrollWidth - el.clientWidth,
                teks: (el.innerText || '').slice(0, 400), warna: getComputedStyle(el).color,
                font_px: parseFloat(getComputedStyle(el).fontSize), font_fam: getComputedStyle(el).fontFamily,
                font_berat: getComputedStyle(el).fontWeight, tinggi_baris: getComputedStyle(el).lineHeight,
                data: Object.assign({}, el.dataset) };
    if (el.dataset.peran === 'isi') {   // luber diukur dari kotak elemen, bukan tinta huruf
      let b = r.bottom, ka = r.right;
      for (const c of el.querySelectorAll('*')) { if (getComputedStyle(c).display === 'inline' || c.tagName === 'BR' || c.closest('.potong')) continue; const q = c.getBoundingClientRect(); b = Math.max(b, q.bottom); ka = Math.max(ka, q.right); }
      o.luber_v = Math.round(b - r.bottom); o.luber_h = Math.round(ka - r.right);
    }
    if (el.dataset.peran === 'gambar') Object.assign(o, { src: el.dataset.src, jenis: el.dataset.jenis, pos: el.dataset.pos,
        cermin: el.dataset.cermin === '1', boleh_tumpuk: el.dataset.bolehTumpuk === '1', close_up: el.dataset.closeUp === '1', nw: el.naturalWidth, nh: el.naturalHeight });
    out.push(o);
  }
  const s = document.querySelector('.slide');
  return { tema: s.dataset.tema, logo: s.dataset.logo, elemen: out,
           font: { poppins: document.fonts.check('700 40px Poppins'), inter: document.fonts.check('400 40px Inter'),
                   playfair: document.fonts.check('italic 40px Playfair') } };
}"""


def kotak_terlihat(e, folder):
    """Hitung kotak piksel ilustrasi yang benar-benar terlihat (abaikan padding transparan)."""
    p = (folder / e['src']) if not e['src'].startswith('brand/') else ROOT / e['src']
    im = Image.open(p)
    nw, nh = im.size
    alpha = im.getchannel('A') if im.mode in ('RGBA', 'LA') else None
    bb = alpha.point(lambda a: 255 if a > 24 else 0).getbbox() if alpha else (0, 0, nw, nh)
    if not bb:
        return None, False
    if e['cermin']:
        bb = (nw - bb[2], bb[1], nw - bb[0], bb[3])
    sk = min(e['w'] / nw, e['h'] / nh)
    dw, dh = nw * sk, nh * sk
    px, py = (float(v.rstrip('%')) / 100 for v in e['pos'].split())
    ox, oy = e['x'] + (e['w'] - dw) * px, e['y'] + (e['h'] - dh) * py
    return [ox + bb[0] * sk, oy + bb[1] * sk, ox + bb[2] * sk, oy + bb[3] * sk], alpha is not None


def render(slides_path, izinkan_slot=False):
    from playwright.sync_api import sync_playwright
    slides_path = Path(slides_path).resolve()
    folder = slides_path.parent
    data = json.loads(slides_path.read_text())
    slides = data['slides'] if isinstance(data, dict) else data
    if not 2 <= len(slides) <= 10:
        raise SalahFormat('Carousel harus 2-10 slide')
    css = (CSS.read_text().replace('{{FONT}}', (BRAND / 'aset' / 'font').resolve().as_uri())
           .replace('{{TEKSTUR}}', uri(BRAND / 'aset' / 'tekstur' / 'kertas.png'))
           .replace('{{DOODLE}}', uri(BRAND / 'aset' / 'tekstur' / 'wa-doodle.png')))
    out = folder / 'render'
    out.mkdir(exist_ok=True)
    for old in folder.glob('[0-9][0-9].jpg'):
        old.unlink()
    slot = []
    laporan = {'slides_json': str(slides_path.relative_to(ROOT)) if ROOT in slides_path.parents else str(slides_path), 'slides': []}
    with sync_playwright() as pw:
        try:
            browser = pw.chromium.launch()
        except Exception:
            browser = pw.chromium.launch(channel='chrome')
        page = browser.new_page(viewport={'width': W, 'height': H}, device_scale_factor=1)
        for i, s in enumerate(slides, 1):
            f = out / f'{i:02}.html'
            f.write_text(Slide(s, folder, i, izinkan_slot).html(css))
            page.goto(f.as_uri())
            info = page.evaluate(UKUR)
            jpg = folder / f'{i:02}.jpg'
            page.screenshot(path=str(out / 'tmp.png'), clip={'x': 0, 'y': 0, 'width': W, 'height': H})
            Image.open(out / 'tmp.png').convert('RGB').save(jpg, 'JPEG', quality=95, subsampling=0)
            if s.get('latar'):   # latar tanpa teks, untuk cek kontras V-19 di lint
                page.add_style_tag(content='.judul,.teks,.angka,.kartu,.butir,.sumber{visibility:hidden!important}')
                page.screenshot(path=str(out / f'{i:02}-latar.png'), clip={'x': 0, 'y': 0, 'width': W, 'height': H})
            for e in info['elemen']:
                if e['peran'] == 'gambar' and e['data'].get('slot') == '1':
                    e['terlihat'], e['punya_alpha'] = [e['x'], e['y'], e['x'] + e['w'], e['y'] + e['h']], True
                    slot.append({'slide': i, 'file': e['src'], 'jenis': e['jenis'], 'lebar_px': round(e['w']), 'tinggi_px': round(e['h']),
                                 'rasio': round(e['w'] / max(e['h'], 1), 3), 'close_up': e['close_up']})
                elif e['peran'] == 'latar' and e['data'].get('slot') == '1':
                    slot.append({'slide': i, 'file': e['data']['src'], 'jenis': 'latar', 'lebar_px': W, 'tinggi_px': H, 'rasio': round(W / H, 3), 'close_up': False})
                elif e['peran'] == 'gambar':
                    e['terlihat'], e['punya_alpha'] = kotak_terlihat(e, folder)
            info.update(nomor=i, file=jpg.name, peran_slide=s.get('peran', 'isi'))
            laporan['slides'].append(info)
        browser.close()
    (out / 'tmp.png').unlink(missing_ok=True)
    laporan['slot'] = slot
    (out / 'laporan.json').write_text(json.dumps(laporan, ensure_ascii=False, indent=1))
    if slot:   # spesifikasi untuk Codex: ukuran tampil tiap ilustrasi yang belum ada
        (folder / 'aset').mkdir(exist_ok=True)
        (folder / 'aset' / 'slot.json').write_text(json.dumps({'slot': slot}, ensure_ascii=False, indent=1))
    kontak(folder, len(slides))
    return laporan


def kontak(folder, n):
    """Lembar kontak lebar 360 px per slide = ukuran baca di HP, plus urutan feed."""
    tw, th, g = 360, 450, 16
    kol = min(n, 5)
    baris = (n + kol - 1) // kol
    sheet = Image.new('RGB', (kol * tw + (kol + 1) * g, baris * th + (baris + 1) * g), (40, 40, 48))
    for i in range(n):
        im = Image.open(folder / f'{i + 1:02}.jpg').resize((tw, th), Image.LANCZOS)
        sheet.paste(im, (g + (i % kol) * (tw + g), g + (i // kol) * (th + g)))
    sheet.save(folder / 'kontak.jpg', quality=88)


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('slides_json')
    ap.add_argument('--izinkan-slot', action='store_true', help='gambar aset/ yang belum ada dirender sebagai kotak slot (draf sebelum Codex)')
    a = ap.parse_args()
    try:
        lap = render(a.slides_json, a.izinkan_slot)
    except SalahFormat as e:
        sys.exit('slides.json salah: ' + str(e))
    print(f"Render {len(lap['slides'])} slide selesai. Lanjut: python3 tools/lint.py {a.slides_json}")
