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
    def __init__(self, data, folder, nomor):
        self.d, self.folder, self.nomor = data, folder, nomor

    def src(self, path):
        p = (self.folder / path) if not str(path).startswith('brand/') else ROOT / path
        if not p.is_file():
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
        return f'<h1 class="judul {uk}{rata}" data-peran="judul">{fmt(b["teks"])}</h1>'

    def b_teks(self, b):
        uk = b.get('ukuran', '')
        if uk not in ('', 'besar', 'kecil'):
            raise SalahFormat(f'slide {self.nomor}: ukuran teks besar/kecil')
        rata = ' tengah' if b.get('rata') == 'tengah' else ''
        return f'<p class="teks {uk}{rata}" data-peran="teks">{fmt(b["teks"])}</p>'

    def b_dorong(self, b):
        return '<div class="dorong"></div>'

    def img_attrs(self, b):
        p = self.src(b['src'])
        jenis = b.get('jenis', 'ilustrasi')
        if jenis not in ('maskot', 'ilustrasi', 'latar'):
            raise SalahFormat(f'slide {self.nomor}: jenis gambar maskot/ilustrasi/latar')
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
        kls, gaya = self.tinggi(b)
        ikon = (BRAND / 'aset' / 'logo' / 'putih.svg').read_text()
        ikon = re.sub(r'width="[^"]*" height="[^"]*" viewBox="[^"]*"', 'width="22" height="29" viewBox="0 0 22 29"', ikon, count=1)
        ikon_uri = 'data:image/svg+xml;charset=utf-8,' + re.sub(r'[\n#"<>]', lambda m: '%%%02X' % ord(m.group()), ikon)
        chat = ''
        for c in b['chat']:
            dari = c.get('dari')
            if dari not in ('user', 'memoris'):
                raise SalahFormat(f'slide {self.nomor}: chat.dari harus user/memoris')
            chat += f'<div class="gelembung {dari}" data-peran="gelembung">{fmt(c["teks"])}<span class="jam">{html.escape(c.get("jam", ""))}</span></div>'
        return (f'<div class="ponsel-wrap{kls}" style="{gaya}justify-content:{ {"kiri": "flex-start", "kanan": "flex-end"}.get(b.get("rata"), "center") }">'
                f'<div class="ponsel" data-peran="ponsel"><div class="layar">'
                f'<div class="status"><span>{html.escape(b.get("jam_status", "09.41"))}</span><span class="pulau"></span><span>5G ▮</span></div>'
                f'<div class="wa-head"><span class="kembali">‹</span><div class="avatar"><img src="{ikon_uri}"></div>'
                f'<div><div class="nama">Memoris</div><div class="online">online</div></div></div>'
                f'<div class="obrolan" data-peran="obrolan">{chat}</div>'
                f'<div class="ketik" data-peran="ketik"><div class="kolom-ketik">Ketik pesan</div><div class="mic"></div></div>'
                f'<div class="indikator"><span></span></div></div></div></div>')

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
        sumber = f'<div class="sumber" data-peran="sumber">{html.escape(d["sumber"])}</div>' if d.get('sumber') else ''
        return (f'<!doctype html><html lang="id"><head><meta charset="utf-8"><style>{css}</style></head><body>'
                f'<div class="{" ".join(kls)}" data-tema="{tema}" data-logo="{LOGO[tema]}">'
                f'<div class="header" data-peran="header"><img class="logo" src="{logo}" data-peran="logo">'
                f'<span class="kapsul" data-peran="kapsul">memoris.id</span></div><div class="garis"></div>'
                f'<div class="isi" data-peran="isi">{isi}</div>{lapis}{sumber}</div></body></html>')


UKUR = """async () => {
  await Promise.all(['700 40px Poppins', '400 40px Inter', 'italic 40px Playfair'].map(f => document.fonts.load(f)));
  await document.fonts.ready;
  await Promise.all([...document.images].map(i => i.complete ? 0 : new Promise(r => { i.onload = i.onerror = r; })));
  const out = [];
  for (const el of document.querySelectorAll('[data-peran]')) {
    const r = el.getBoundingClientRect();
    const o = { peran: el.dataset.peran, x: r.left, y: r.top, w: r.width, h: r.height,
                luber_v: el.scrollHeight - el.clientHeight, luber_h: el.scrollWidth - el.clientWidth,
                teks: (el.innerText || '').slice(0, 400) };
    if (el.dataset.peran === 'isi') {   // luber diukur dari kotak elemen, bukan tinta huruf
      let b = r.bottom, ka = r.right;
      for (const c of el.querySelectorAll('*')) { if (getComputedStyle(c).display === 'inline' || c.tagName === 'BR') continue; const q = c.getBoundingClientRect(); b = Math.max(b, q.bottom); ka = Math.max(ka, q.right); }
      o.luber_v = Math.round(b - r.bottom); o.luber_h = Math.round(ka - r.right);
    }
    if (el.tagName === 'IMG') Object.assign(o, { src: el.dataset.src, jenis: el.dataset.jenis, pos: el.dataset.pos,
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


def render(slides_path):
    from playwright.sync_api import sync_playwright
    slides_path = Path(slides_path).resolve()
    folder = slides_path.parent
    data = json.loads(slides_path.read_text())
    slides = data['slides'] if isinstance(data, dict) else data
    if not 2 <= len(slides) <= 10:
        raise SalahFormat('Carousel harus 2-10 slide')
    css = (CSS.read_text().replace('{{FONT}}', (BRAND / 'aset' / 'font').resolve().as_uri())
           .replace('{{TEKSTUR}}', uri(BRAND / 'aset' / 'tekstur' / 'kertas.png')))
    out = folder / 'render'
    out.mkdir(exist_ok=True)
    for old in folder.glob('[0-9][0-9].jpg'):
        old.unlink()
    laporan = {'slides_json': str(slides_path.relative_to(ROOT)) if ROOT in slides_path.parents else str(slides_path), 'slides': []}
    with sync_playwright() as pw:
        try:
            browser = pw.chromium.launch()
        except Exception:
            browser = pw.chromium.launch(channel='chrome')
        page = browser.new_page(viewport={'width': W, 'height': H}, device_scale_factor=1)
        for i, s in enumerate(slides, 1):
            f = out / f'{i:02}.html'
            f.write_text(Slide(s, folder, i).html(css))
            page.goto(f.as_uri())
            info = page.evaluate(UKUR)
            jpg = folder / f'{i:02}.jpg'
            page.screenshot(path=str(out / 'tmp.png'), clip={'x': 0, 'y': 0, 'width': W, 'height': H})
            Image.open(out / 'tmp.png').convert('RGB').save(jpg, 'JPEG', quality=95, subsampling=0)
            for e in info['elemen']:
                if e['peran'] == 'gambar':
                    e['terlihat'], e['punya_alpha'] = kotak_terlihat(e, folder)
            info.update(nomor=i, file=jpg.name, peran_slide=s.get('peran', 'isi'))
            laporan['slides'].append(info)
        browser.close()
    (out / 'tmp.png').unlink(missing_ok=True)
    (out / 'laporan.json').write_text(json.dumps(laporan, ensure_ascii=False, indent=1))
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
    a = ap.parse_args()
    try:
        lap = render(a.slides_json)
    except SalahFormat as e:
        sys.exit('slides.json salah: ' + str(e))
    print(f"Render {len(lap['slides'])} slide selesai. Lanjut: python3 tools/lint.py {a.slides_json}")
