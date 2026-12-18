#!/usr/bin/env python3
"""Cek otomatis paket carousel. Jalankan setelah tools/render.py.

    python3 tools/lint.py runs/2026-12-14/MO/slides.json

Membaca slides.json, caption.txt, render/laporan.json, JPEG final dan brand/cek-otomatis.json.
Menulis lint.json di folder yang sama. Exit 1 bila ada GAGAL.
GAGAL = wajib diperbaiki. PERINGATAN = QA wajib melihat dan memutuskan, lalu menulis alasannya di qa.md.
Setiap temuan menyebut ID aturan (lihat brand/*.md), supaya revisi bisa merujuk aturan yang sama.
"""
import json, re, sys
from datetime import date, datetime
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
CFG = json.loads((ROOT / 'brand' / 'cek-otomatis.json').read_text())
B = CFG['batas']
W, H = 1080, 1350
TEKS = {'judul', 'teks', 'kartu', 'butir', 'sumber', 'dua-kartu', 'balon', 'wa-head', 'avatar'}
BAGIAN_HP = {'ponsel', 'ponsel-wrap', 'obrolan', 'ketik'}


def kotak(e):
    return [e['x'], e['y'], e['x'] + e['w'], e['y'] + e['h']]


def iris(a, b, toleransi=4):
    return min(a[2], b[2]) - max(a[0], b[0]) > toleransi and min(a[3], b[3]) - max(a[1], b[1]) > toleransi


def luminans(rgb):
    def ch(c):
        c = c / 255
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (ch(x) for x in rgb[:3])
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def teks_slide(s, tanpa=()):
    out = []
    def jalan(x):
        if isinstance(x, dict):
            for k, v in x.items():
                if k in tanpa or k in ('src', 'blok', 'jenis', 'rata', 'rata_v', 'ukuran', 'tema', 'peran', 'rasio', 'tinggi', 'jam', 'jam_status', 'latar', 'latar_posisi', 'dari', 'ekor', 'klaim', 'gaya', 'warna'):
                    continue
                jalan(v)
        elif isinstance(x, list):
            for v in x:
                jalan(v)
        elif isinstance(x, str):
            out.append(x)
    jalan(s)
    return '\n'.join(out)


JENIS_SUMBER = {'meta-analisis', 'paper', 'lembaga', 'media', 'produk'}


def cek_klaim(d, slides, catat):
    """R-01..R-08: klaim.json, rujukan klaim per slide, footer sumber, fakta produk."""
    path = d / 'klaim.json'
    dipakai = any(s.get('klaim') or s.get('sumber') for s in slides)
    if not path.exists():
        if dipakai:
            catat('GAGAL', 'R-06', None, 'Slide memakai klaim/sumber tetapi klaim.json tidak ada.')
        return
    try:
        daftar = {k['id']: k for k in json.loads(path.read_text())['klaim']}
    except (ValueError, KeyError, TypeError):
        catat('GAGAL', 'R-06', None, 'klaim.json tidak bisa dibaca. Format: {"klaim": [{"id": "K1", ...}]}')
        return
    produk = (ROOT / 'brand' / 'produk.md').read_text()
    fakta_produk = set(re.findall(r'\*\*(F-\d\d)\*\*', produk))
    for kid, k in daftar.items():
        sb = k.get('sumber') or {}
        js = sb.get('jenis_sumber')
        if js not in JENIS_SUMBER:
            catat('GAGAL', 'R-01', kid, f'jenis_sumber "{js}" tidak dikenal. Pakai: {", ".join(sorted(JENIS_SUMBER))}.')
            continue
        if js == 'produk':
            hilang = [f for f in k.get('fakta', []) if f not in fakta_produk]
            if not k.get('fakta') or hilang:
                catat('GAGAL', 'R-08', kid, f'Klaim produk harus merujuk ID fakta di brand/produk.md (field "fakta"). Tidak ditemukan: {hilang or "kosong"}.')
            continue
        if js == 'media' and k.get('jenis') == 'fakta':
            catat('GAGAL', 'R-01', kid, 'Fakta ilmiah tidak boleh hanya bersumber media. Cari paper/lembaga aslinya, atau tandai jenis "trivia" bila bukan klaim ilmiah.')
        if js == 'media' and k.get('jenis') == 'trivia':
            dom = re.sub(r'^https?://(www\.)?', '', str(sb.get('url', ''))).split('/')[0]
            if not any(dom == m or dom.endswith('.' + m) for m in CFG.get('media_kurasi', [])):
                catat('GAGAL', 'R-01', kid, f'Media "{dom}" belum ada di daftar media_kurasi (brand/cek-otomatis.json). Pakai media terkurasi atau minta pemilik menambahkannya.')
        if k.get('status') == 'terverifikasi':
            if not sb.get('dibuka') or not str(sb.get('url', '')).startswith('https://') or not sb.get('diakses'):
                catat('GAGAL', 'R-02', kid, 'Klaim terverifikasi wajib: sumber.url https, sumber.dibuka true, sumber.diakses tanggal.')
            if not k.get('kutipan'):
                catat('GAGAL', 'R-02', kid, 'Isi kutipan singkat dari sumber aslinya.')
            if js in ('paper', 'meta-analisis') and not k.get('replikasi'):
                catat('GAGAL', 'R-03', kid, 'Isi hasil cek replikasi/kritik (field "replikasi").')
            if not k.get('batas'):
                catat('GAGAL', 'R-04', kid, 'Isi batas kesimpulan (peserta, setting, apa yang tidak dibuktikan).')
            if not sb.get('penulis') or not sb.get('tahun'):
                catat('GAGAL', 'R-07', kid, 'sumber.penulis dan sumber.tahun wajib untuk footer.')
    m = re.search(r'terakhir_dicek:\s*(\d{4}-\d{2}-\d{2})', produk)
    if any(daftar.get(x, {}).get('sumber', {}).get('jenis_sumber') == 'produk' for s in slides for x in s.get('klaim', [])):
        if not m or (date.today() - date.fromisoformat(m.group(1))).days > 30:
            catat('PERINGATAN', 'R-08', None, 'brand/produk.md belum dicek ulang dalam 30 hari. Cek memoris.id dan perbarui.')
    for i, s in enumerate(slides, 1):
        ids = s.get('klaim', [])
        for x in ids:
            if x not in daftar:
                catat('GAGAL', 'R-06', i, f'Klaim {x} tidak ada di klaim.json.')
            elif daftar[x].get('status') != 'terverifikasi':
                catat('GAGAL', 'R-06', i, f'Klaim {x} berstatus "{daftar[x].get("status")}". Hanya klaim terverifikasi yang boleh dipakai.')
        ilmiah = [daftar[x] for x in ids if x in daftar and daftar[x].get('sumber', {}).get('jenis_sumber') != 'produk']
        if s.get('sumber') and not ids:
            catat('GAGAL', 'R-07', i, 'Slide punya footer sumber tetapi tidak mencantumkan "klaim".')
        if ilmiah and not s.get('sumber'):
            catat('GAGAL', 'R-07', i, 'Slide memakai klaim riset tetapi tidak punya footer sumber (C-08).')
        if ilmiah and s.get('sumber'):
            f = s['sumber'].lower()
            cocok = any(str(k['sumber'].get('tahun')) in f and re.split(r'[ ,&]', k['sumber'].get('penulis', '').strip())[0].lower() in f
                        for k in ilmiah)
            if not cocok:
                catat('GAGAL', 'R-07', i, 'Footer sumber tidak memuat penulis pertama dan tahun dari klaim yang dirujuk.')


def lint(slides_path, izinkan_slot=False):
    slides_path = Path(slides_path).resolve()
    d = slides_path.parent
    temuan = []

    def catat(level, aturan, slide, pesan):
        temuan.append({'level': level, 'aturan': aturan, 'slide': slide, 'pesan': pesan})

    data = json.loads(slides_path.read_text())
    slides = data['slides'] if isinstance(data, dict) else data
    lap_path = d / 'render' / 'laporan.json'
    if not lap_path.exists():
        sys.exit('Belum ada render/laporan.json. Jalankan tools/render.py dulu.')
    lap = json.loads(lap_path.read_text())['slides']
    if len(lap) != len(slides):
        catat('GAGAL', 'V-15', None, 'Jumlah render berbeda dengan slides.json. Render ulang.')

    # V-15 file final
    files = sorted(d.glob('[0-9][0-9].jpg'))
    if [f.name for f in files] != [f'{i:02}.jpg' for i in range(1, len(slides) + 1)]:
        catat('GAGAL', 'V-15', None, 'File JPEG harus 01.jpg sampai NN.jpg berurutan sesuai jumlah slide.')
    for f in files:
        with Image.open(f) as im:
            if im.format != 'JPEG' or im.size != (W, H) or im.mode != 'RGB':
                catat('GAGAL', 'V-15', f.name, f'Harus JPEG RGB 1080x1350, ditemukan {im.format} {im.mode} {im.size}.')
    if f'{d.stat().st_mtime}' and files and slides_path.stat().st_mtime > min(f.stat().st_mtime for f in files) + 1:
        catat('GAGAL', 'V-15', None, 'slides.json lebih baru dari JPEG. Render ulang sebelum lint.')

    sumber_gambar = {}
    ada_maskot = False
    for s, r in zip(slides, lap):
        n = r['nomor']
        if not all(r['font'].values()):
            catat('GAGAL', 'V-05', n, f'Font tidak termuat: {r["font"]}. Cek brand/aset/font.')
        el = r['elemen']
        isi = next(e for e in el if e['peran'] == 'isi')
        if isi['luber_v'] > 1:
            catat('GAGAL', 'V-10', n, f'Konten lebih tinggi {isi["luber_v"]} px dari area aman. Kurangi teks atau kecilkan blok.')
        for e in el:
            p = e['peran']
            if (p in ('judul', 'teks', 'kartu', 'butir') and e['luber_h'] > 2) or (p in ('obrolan', 'kartu', 'butir') and e['luber_v'] > 2):
                catat('GAGAL', 'V-10', n, f'{p} terpotong/luber: "{e["teks"][:50]}"')
            if p == 'sumber' and e['luber_h'] > 0:
                catat('GAGAL', 'C-08', n, 'Baris sumber lebih dari satu baris atau terpotong. Singkat judul penelitian.')
            if p == 'judul' and e['data'].get('dekoratif') == '1' and s.get('peran') != 'cover' and not s.get('puncak'):
                catat('GAGAL', 'V-06', n, 'Font dekoratif hanya untuk judul sampul dan slide puncak.')
            if p == 'judul' and e['data'].get('yatim'):
                catat('GAGAL', 'V-25', n, f'Kata pendek tertinggal sendirian di satu baris: "{e["data"]["yatim"]}". Ubah pemenggalan (\\n per kalimat) atau ukuran judul.')
            if p == 'teks' and e['font_px'] < 38:
                catat('GAGAL', 'V-26', n, f'Teks deskripsi {e["font_px"]:.0f} px, minimal 38 px.')
            if p == 'gelembung' and e['font_px'] < 28:
                catat('GAGAL', 'V-26', n, f'Teks chat {e["font_px"]:.0f} px, minimal 28 px.')
            if p == 'logo' and r['logo'] != {'terang': 'ungu.svg', 'lavender': 'abu.svg', 'gelap': 'putih.svg'}[r['tema']]:
                catat('GAGAL', 'L-01', n, 'Varian logo tidak sesuai tema.')

        # V-01 zona aman (berdasarkan konten terlihat, padding transparan diabaikan)
        potong = any(e['peran'] == 'ponsel' and e['data'].get('potong') == '1' for e in el)
        konten = []
        for e in el:
            if e['peran'] in ('header', 'logo', 'kapsul', 'isi', 'latar', 'meta'):
                continue
            k = e.get('terlihat') if e['peran'] == 'gambar' else kotak(e)
            if not k:
                if e['peran'] == 'gambar':
                    catat('GAGAL', 'M-03', n, f'Gambar kosong/transparan penuh: {e["src"]}')
                continue
            konten.append((e, k))
            t = B['tepi_px'] - 1
            bawah_bebas = potong and e['peran'] in BAGIAN_HP   # A-08: HP parsial boleh melewati tepi bawah
            if k[0] < t or k[2] > W - t or (k[3] > H - t and not bawah_bebas) or (k[1] < B['atas_isi_px'] and e['peran'] != 'balon'):
                if not (e['peran'] == 'gambar' and e.get('close_up')):
                    catat('GAGAL', 'V-01', n, f'{e["peran"]} keluar zona aman ({[round(v) for v in k]}). Tepi 80 px, di bawah garis header.')

        # V-19 kontras teks di atas latar adegan penuh (pakai render/NN-latar.png)
        latar_png = d / 'render' / f'{n:02}-latar.png'
        if s.get('latar') and latar_png.exists():
            bg = Image.open(latar_png).convert('RGB')
            for e in el:
                if e['peran'] not in ('judul', 'teks', 'sumber') or e['w'] < 4:
                    continue
                kot = tuple(int(max(0, min(v, lim))) for v, lim in zip(kotak(e), (W, H, W, H)))
                area = bg.crop(kot).convert('L')
                from PIL import ImageStat
                st = ImageStat.Stat(bg.crop(kot))
                lum_bg = luminans(st.mean)
                lum_tx = luminans([int(x) for x in re.findall(r'\d+', e['warna'])[:3]])
                rasio = (max(lum_bg, lum_tx) + 0.05) / (min(lum_bg, lum_tx) + 0.05)
                if rasio < 4.5:
                    catat('GAGAL', 'V-19', n, f'Kontras {e["peran"]} {rasio:.1f}:1 di atas latar (minimal 4,5:1): "{e["teks"][:40]}"')
                if ImageStat.Stat(area).stddev[0] > 38:
                    catat('PERINGATAN', 'S-03', n, f'Latar di belakang {e["peran"]} ramai detail. Pindahkan judul ke bidang tenang.')

        # Tabrakan teks dengan ilustrasi
        gambar = [(e, k) for e, k in konten if e['peran'] == 'gambar']
        tulisan = [(e, k) for e, k in konten if e['peran'] in TEKS | {'gelembung'}]
        for g, gk in gambar:
            for t, tk in tulisan:
                if iris(gk, tk) and not g['boleh_tumpuk']:
                    catat('GAGAL', 'M-06', n, f'Ilustrasi {g["src"]} menimpa {t["peran"]} "{t["teks"][:40]}".')

        # Gambar: maskot, alpha, tepi, ukuran, duplikat
        for g, gk in gambar:
            sumber_gambar.setdefault(g['src'], []).append(n)
            if g['data'].get('slot') == '1':
                catat('PERINGATAN' if izinkan_slot else 'GAGAL', 'M-13', n, f'Slot ilustrasi belum terisi: {g["src"]} ({round(g["w"])}x{round(g["h"])} px).')
                if g['jenis'] == 'maskot':
                    ada_maskot = True
                continue
            if g['jenis'] == 'maskot':
                ada_maskot = True
                if g['src'].startswith('brand/maskot/'):
                    catat('GAGAL', 'M-11', n, f'Gambar referensi dipakai langsung sebagai maskot final: {g["src"]}. Generate adegan baru (M-05).')
                if not g['punya_alpha']:
                    catat('GAGAL', 'M-03', n, f'Maskot harus PNG transparan: {g["src"]}')
                luas = (gk[2] - gk[0]) * (gk[3] - gk[1]) / (W * H) * 100
                hp = [kotak(x) for x in el if x['peran'] in ('ponsel', 'kartu', 'dua-kartu')]
                if not g['close_up'] and gk[3] < H - B['tepi_px'] - 90 and not any(iris(gk, h) for h in hp) and g['data'].get('closeUp') != '1':
                    atas_isi = [kotak(x) for x in el if x['peran'] in ('judul', 'teks', 'daftar', 'butir') and x['y'] > gk[3]]
                    if not atas_isi:
                        catat('PERINGATAN', 'M-15', n, f'Maskot {g["src"]} tampak melayang (kaki di y={round(gk[3])}, tidak bertumpu pada dasar, objek, atau HP). Pastikan memang disengaja.')
                if luas < B['maskot_min_persen_kanvas']:
                    catat('PERINGATAN', 'M-08', n, f'Maskot hanya {luas:.1f}% kanvas. Pastikan memang pendamping kecil yang disengaja.')
                p = (d / g['src']) if not g['src'].startswith('brand/') else ROOT / g['src']
                with Image.open(p) as im:
                    if im.mode == 'RGBA' and not g['close_up']:
                        a = im.getchannel('A')
                        w_, h_ = im.size
                        tepi = [a.crop((0, 0, w_, 1)), a.crop((0, h_ - 1, w_, h_)), a.crop((0, 0, 1, h_)), a.crop((w_ - 1, 0, w_, h_))]
                        if any(x.getextrema()[1] > 128 for x in tepi):
                            catat('GAGAL', 'M-04', n, f'Maskot terpotong di tepi file {g["src"]}. Generate ulang utuh, atau tandai "close_up": true bila memang close-up/mengintip.')

        # V-13 celah kosong vertikal di area isi
        if s.get('rata') not in ('tengah',) and not s.get('latar'):
            ys = sorted([k[1], k[3]] for e, k in konten if e['peran'] not in ('sumber',) and k[1] >= isi['y'] - 2)
            atas = isi['y']
            for y0, y1 in ys:
                if y0 - atas > B['celah_kosong_maks_px'] and atas > isi['y']:
                    catat('PERINGATAN', 'V-13', n, f'Celah kosong {round(y0 - atas)} px di y={round(atas)}. Rapatkan atau besarkan ilustrasi.')
                atas = max(atas, y1)
            bawah = isi['y'] + isi['h']
            if s.get('rata') != 'bawah' and bawah - atas > B['celah_kosong_maks_px'] + 80:
                catat('PERINGATAN', 'V-13', n, f'Bagian bawah kosong {round(bawah - atas)} px.')

    # V-23 tema gelap hanya untuk satu slide puncak
    gelap = [i for i, s in enumerate(slides, 1) if s.get('tema') == 'gelap']
    if len(gelap) > 1:
        catat('GAGAL', 'V-23', gelap, f'Tema gelap dipakai di {len(gelap)} slide. Maksimal 1 slide per carousel, khusus puncak informasi atau sorotan utama.')
    for i in gelap:
        if not slides[i - 1].get('puncak'):
            catat('GAGAL', 'V-23', i, 'Slide bertema gelap harus ditandai "puncak": true (puncak informasi/sorotan utama). Slide lain pakai terang atau lavender.')

    # V-24 variasi layout
    def pola(s):
        bl = []
        for b in s.get('isi', []):
            j = b.get('blok')
            if j == 'baris':
                j = 'baris[' + ','.join(x.get('blok') for k in b.get('kolom', []) for x in k) + ']'
            if j in ('judul', 'teks') and bl and bl[-1] in ('judul', 'teks'):
                bl[-1] = 'teks-blok'
                continue
            bl.append(j)
        return (tuple(bl), bool(s.get('latar')), bool(s.get('tumpuk')), s.get('rata', 'atas'))
    VISUAL = ('gambar', 'dua_kartu', 'daftar', 'angka_judul', 'ponsel', 'baris')
    def visual(s):
        return bool(s.get('latar') or s.get('tumpuk')) or any(any(v in str(b.get('blok')) for v in VISUAL) for b in s.get('isi', []))
    pol = [pola(s) for s in slides]
    for i in range(1, len(slides)):
        if pol[i] == pol[i - 1]:
            catat('GAGAL', 'V-24', [i, i + 1], 'Dua slide berurutan memakai komposisi yang sama. Ganti susunan blok, posisi ilustrasi, atau rata.')
    isi_slide = [i for i, s in enumerate(slides, 1) if s.get('peran', 'isi') == 'isi']
    teks_saja = [i for i in isi_slide if not visual(slides[i - 1])]
    if len(teks_saja) > 1:
        catat('GAGAL', 'V-24', teks_saja, f'{len(teks_saja)} slide isi hanya berisi teks. Maksimal 1; slide lain wajib punya elemen visual (ilustrasi, maskot, kartu, daftar, angka besar, chat).')
    if isi_slide and len(set(pol[i - 1] for i in isi_slide)) < min(len(isi_slide), 3):
        catat('GAGAL', 'V-24', isi_slide, 'Slide isi kurang variatif: minimal 3 komposisi berbeda.')
    if sum(1 for s in slides if visual(s) and any(b.get('jenis') in ('maskot', 'ilustrasi') for b in list(s.get('isi', [])) + [x for b in s.get('isi', []) for k in b.get('kolom', []) for x in k] + s.get('tumpuk', [])) or s.get('latar')) < (len(slides) + 1) // 2:
        catat('GAGAL', 'V-24', None, 'Ilustrasi (maskot atau objek) harus muncul di minimal separuh slide.')

    for src, ns in sumber_gambar.items():
        if len(ns) > 1:
            catat('GAGAL', 'V-07', ns, f'Ilustrasi yang sama dipakai lebih dari sekali: {src}')
    if not ada_maskot:
        catat('GAGAL', 'M-01', None, 'Tidak ada gambar jenis maskot di carousel.')

    # A-01..A-04 CTA
    akhir, lap_akhir = slides[-1], lap[-1]
    if akhir.get('peran') != 'cta':
        catat('GAGAL', 'A-01', len(slides), 'Slide terakhir harus peran "cta".')
    if 'memoris.id' not in teks_slide(akhir):
        catat('GAGAL', 'A-01', len(slides), 'Teks CTA harus menyebut memoris.id (selain header).')
    ponsel = [e for e in lap_akhir['elemen'] if e['peran'] == 'ponsel']
    if not ponsel:
        catat('GAGAL', 'A-02', len(slides), 'CTA wajib memuat ponsel dengan percakapan WhatsApp Memoris.')
    else:
        el_akhir = lap_akhir['elemen']
        ketik = next(e for e in el_akhir if e['peran'] == 'ketik')
        pk = kotak(ponsel[0])
        hp_potong = ponsel[0]['data'].get('potong') == '1'
        if not hp_potong and pk[3] - (ketik['y'] + ketik['h']) > 70:
            catat('GAGAL', 'A-03', len(slides), 'Kolom ketik tidak di dasar layar HP.')
        gel = [e for e in el_akhir if e['peran'] == 'gelembung']
        for e in gel + [x for x in el_akhir if x['peran'] in ('wa-head', 'avatar')]:
            if e['y'] + e['h'] > H - B['tepi_px'] or e['luber_v'] > 2:
                catat('GAGAL', 'A-08', len(slides), f'{e["peran"]} terpotong atau terlalu dekat tepi bawah: "{e["teks"][:40]}"')
        if len({round(e['font_px'], 1) for e in gel} | set()) > 1 or len({(e['font_fam'], e['font_berat'], e['tinggi_baris']) for e in gel}) > 1:
            catat('GAGAL', 'A-09', len(slides), 'Gaya teks pesan pengguna dan balasan Memoris harus sama.')
        if any(e['data'].get('dari') == 'user' for e in gel) is False or not any(e['data'].get('dari') == 'memoris' for e in gel):
            catat('GAGAL', 'A-02', len(slides), 'Chat butuh minimal satu pesan pengguna dan satu balasan Memoris.')
        jam = [c.get('jam', '') for b in akhir.get('isi', []) for c in (b.get('chat') or [])]
        hp_blok = next((b for b in akhir.get('isi', []) if b.get('blok') == 'ponsel'), {})
        if jam and max(jam) > hp_blok.get('jam_status', '12.43'):
            catat('GAGAL', 'A-15', len(slides), f'Jam status bar HP ({hp_blok.get("jam_status", "12.43")}) lebih awal dari pesan terakhir ({max(jam)}). Isi "jam_status" sama atau setelahnya.')
        jam = [c.get('jam', '') for b in akhir.get('isi', []) for c in (b.get('chat') or [])]
        hp_blok = next((b for b in akhir.get('isi', []) if b.get('blok') == 'ponsel'), {})
        if jam and max(jam) > hp_blok.get('jam_status', '12.43'):
            catat('GAGAL', 'A-15', len(slides), f'Jam status bar HP ({hp_blok.get("jam_status", "12.43")}) lebih awal dari pesan terakhir ({max(jam)}). Isi "jam_status" sama atau setelahnya.')
        av = next((e for e in el_akhir if e['peran'] == 'avatar'), None)
        if av and av['data'].get('avatar') != 'asli':
            catat('GAGAL', 'A-07', len(slides), 'Avatar Memoris.id asli belum ada. Simpan file dari pemilik sebagai brand/aset/logo/avatar.png atau .svg. Tahan finalisasi.')
        if not hp_potong and ponsel[0]['h'] < 560:
            catat('PERINGATAN', 'A-04', len(slides), f'Ponsel hanya {round(ponsel[0]["h"])} px tinggi. Chat mungkin sulit dibaca di HP.')
        if not any(e['peran'] == 'gelembung' for e in lap_akhir['elemen']):
            catat('GAGAL', 'A-02', len(slides), 'Ponsel tanpa percakapan.')

    # Teks: larangan, kata pengisi, pengulangan
    cap_path = d / 'caption.txt'
    caption = cap_path.read_text().strip() if cap_path.exists() else ''
    if not caption:
        catat('GAGAL', 'C-10', None, 'caption.txt kosong atau tidak ada.')
    if len(caption) > B['caption_maks_karakter']:
        catat('GAGAL', 'C-10', None, f'Caption {len(caption)} karakter, maksimal {B["caption_maks_karakter"]}.')
    semua = [(i + 1, teks_slide(s)) for i, s in enumerate(slides)] + [('caption', caption)]
    for aturan in CFG['teks_terlarang_slide_dan_caption']:
        for n, t in semua:
            if re.search(aturan['pola'], t):
                level = aturan.get('level', 'GAGAL').upper()
                if aturan['id'] == 'C-04' and isinstance(n, int) and not slides[n - 1].get('klaim'):
                    level, aturan = 'GAGAL', {**aturan, 'pesan': 'Ada angka/persentase tanpa "klaim" di slide ini (C-04, R-05).'}
                catat(level, aturan['id'], n, aturan['pesan'])
    cek_klaim(d, slides, catat)
    for r in lap:
        for e in r['elemen']:
            if e['peran'] == 'latar' and e['data'].get('slot') == '1':
                catat('PERINGATAN' if izinkan_slot else 'GAGAL', 'M-13', r['nomor'], f'Slot latar adegan belum terisi: {e["data"]["src"]}.')
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from kunci import cek as cek_kunci
    berubah = cek_kunci(d)
    if berubah:
        catat('GAGAL', 'M-14', None, f'File terkunci berubah setelah diserahkan ke ilustrator: {", ".join(berubah)}. Kembalikan isinya atau minta Claude membuat kunci baru.')
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        from riwayat import cek as cek_riwayat
        rel = str(d.relative_to(ROOT)) if ROOT in d.parents else str(d)
        for r in cek_riwayat((data.get('topik') or data.get('judul_kampanye', '')) if isinstance(data, dict) else '', kecuali_folder=rel):
            catat('PERINGATAN', 'R-10', None, f'Topik mirip carousel {r["tanggal"]} "{r["judul"]}" ({r["alasan"]}).')
    except (ValueError, KeyError, OSError):
        pass
    for aturan in CFG['teks_terlarang_caption']:
        if re.search(aturan['pola'], caption):
            catat(aturan.get('level', 'GAGAL').upper(), aturan['id'], 'caption', aturan['pesan'])
    gabung = ' '.join(t for _, t in semua).lower()
    for k in CFG['kata_pengisi']:
        c = len(re.findall(r'(?<!\w)' + re.escape(k) + r'(?!\w)', gabung))
        if c > 1:
            catat('PERINGATAN', 'C-07', None, f'Kata pengisi "{k}" muncul {c}x di slide + caption.')
    kalimat = {}
    for n, t in [(i + 1, teks_slide(s, tanpa=('sumber',))) for i, s in enumerate(slides)] + [('caption', caption)]:
        for k in re.split(r'[.!?\n]+', t.lower()):
            k = re.sub(r'[^\w ]', '', k).strip()
            if len(k.split()) >= 4:
                kalimat.setdefault(k, []).append(n)
    for k, ns in kalimat.items():
        if len(ns) > 1:
            catat('PERINGATAN', 'C-06', ns, f'Kalimat berulang: "{k[:60]}"')
    if re.search(r'[\U0001F300-\U0001FAFF\u2600-\u27BF]', ' '.join(t for n, t in semua if n != 'caption')):
        catat('PERINGATAN', 'V-10', None, 'Ada emoji di teks slide. Cek di kontak.jpg bahwa emoji tampil (bukan kotak).')

    gagal = [t for t in temuan if t['level'] == 'GAGAL']
    hasil = {'lulus': not gagal, 'gagal': len(gagal), 'peringatan': len(temuan) - len(gagal), 'temuan': temuan}
    (d / 'lint.json').write_text(json.dumps(hasil, ensure_ascii=False, indent=1))
    return hasil


if __name__ == '__main__':
    arg = [a for a in sys.argv[1:] if not a.startswith('--')]
    if len(arg) != 1:
        sys.exit(__doc__)
    h = lint(arg[0], izinkan_slot='--izinkan-slot' in sys.argv)
    for t in h['temuan']:
        lok = ("klaim " if str(t["slide"]).startswith("K") else "slide ") + str(t["slide"])
        print(f"{t['level']:<10} {t['aturan']:<5} {lok}: {t['pesan']}")
    print(('LULUS' if h['lulus'] else 'GAGAL') + f" · {h['gagal']} gagal · {h['peringatan']} peringatan · detail di lint.json")
    sys.exit(0 if h['lulus'] else 1)
