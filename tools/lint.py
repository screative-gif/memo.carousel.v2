#!/usr/bin/env python3
"""Cek otomatis paket carousel. Jalankan setelah tools/render.py.

    python3 tools/lint.py runs/2026-12-14/MO/slides.json

Membaca slides.json, caption.txt, render/laporan.json, JPEG final dan brand/cek-otomatis.json.
Menulis lint.json di folder yang sama. Exit 1 bila ada GAGAL.
GAGAL = wajib diperbaiki. PERINGATAN = QA wajib melihat dan memutuskan, lalu menulis alasannya di qa.md.
Setiap temuan menyebut ID aturan (lihat brand/*.md), supaya revisi bisa merujuk aturan yang sama.
"""
import json, re, sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
CFG = json.loads((ROOT / 'brand' / 'cek-otomatis.json').read_text())
B = CFG['batas']
W, H = 1080, 1350
TEKS = {'judul', 'teks', 'kartu', 'butir', 'sumber', 'ponsel', 'dua-kartu'}


def kotak(e):
    return [e['x'], e['y'], e['x'] + e['w'], e['y'] + e['h']]


def iris(a, b, toleransi=4):
    return min(a[2], b[2]) - max(a[0], b[0]) > toleransi and min(a[3], b[3]) - max(a[1], b[1]) > toleransi


def teks_slide(s, tanpa=()):
    out = []
    def jalan(x):
        if isinstance(x, dict):
            for k, v in x.items():
                if k in tanpa or k in ('src', 'blok', 'jenis', 'rata', 'rata_v', 'ukuran', 'tema', 'peran', 'rasio', 'tinggi', 'jam', 'jam_status'):
                    continue
                jalan(v)
        elif isinstance(x, list):
            for v in x:
                jalan(v)
        elif isinstance(x, str):
            out.append(x)
    jalan(s)
    return '\n'.join(out)


def lint(slides_path):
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
            if (p in ('judul', 'teks', 'kartu', 'butir', 'gelembung') and e['luber_h'] > 2) or (p in ('obrolan', 'kartu', 'butir') and e['luber_v'] > 2):
                catat('GAGAL', 'V-10', n, f'{p} terpotong/luber: "{e["teks"][:50]}"')
            if p == 'sumber' and e['luber_h'] > 0:
                catat('GAGAL', 'C-08', n, 'Baris sumber lebih dari satu baris atau terpotong. Singkat judul penelitian.')
            if p == 'logo' and r['logo'] != {'terang': 'ungu.svg', 'lavender': 'abu.svg', 'gelap': 'putih.svg'}[r['tema']]:
                catat('GAGAL', 'L-01', n, 'Varian logo tidak sesuai tema.')

        # V-01 zona aman (berdasarkan konten terlihat, padding transparan diabaikan)
        konten = []
        for e in el:
            if e['peran'] in ('header', 'logo', 'kapsul', 'isi'):
                continue
            k = e.get('terlihat') if e['peran'] == 'gambar' else kotak(e)
            if not k:
                if e['peran'] == 'gambar':
                    catat('GAGAL', 'M-03', n, f'Gambar kosong/transparan penuh: {e["src"]}')
                continue
            konten.append((e, k))
            t = B['tepi_px'] - 1
            if k[0] < t or k[2] > W - t or k[3] > H - t or k[1] < B['atas_isi_px']:
                if not (e['peran'] == 'gambar' and e.get('close_up')):
                    catat('GAGAL', 'V-01', n, f'{e["peran"]} keluar zona aman ({[round(v) for v in k]}). Tepi 80 px, di bawah garis header.')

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
            if g['jenis'] == 'maskot':
                ada_maskot = True
                if not g['punya_alpha']:
                    catat('GAGAL', 'M-03', n, f'Maskot harus PNG transparan: {g["src"]}')
                luas = (gk[2] - gk[0]) * (gk[3] - gk[1]) / (W * H) * 100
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
        if s.get('rata') not in ('tengah',):
            ys = sorted([k[1], k[3]] for e, k in konten if e['peran'] not in ('sumber',) and k[1] >= isi['y'] - 2)
            atas = isi['y']
            for y0, y1 in ys:
                if y0 - atas > B['celah_kosong_maks_px'] and atas > isi['y']:
                    catat('PERINGATAN', 'V-13', n, f'Celah kosong {round(y0 - atas)} px di y={round(atas)}. Rapatkan atau besarkan ilustrasi.')
                atas = max(atas, y1)
            bawah = isi['y'] + isi['h']
            if s.get('rata') != 'bawah' and bawah - atas > B['celah_kosong_maks_px'] + 80:
                catat('PERINGATAN', 'V-13', n, f'Bagian bawah kosong {round(bawah - atas)} px.')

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
        ketik = next(e for e in lap_akhir['elemen'] if e['peran'] == 'ketik')
        pk = kotak(ponsel[0])
        if pk[3] - (ketik['y'] + ketik['h']) > 70:
            catat('GAGAL', 'A-03', len(slides), 'Kolom Ketik pesan tidak di dasar layar.')
        if ponsel[0]['h'] < 560:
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
                catat(aturan.get('level', 'GAGAL').upper(), aturan['id'], n, aturan['pesan'])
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
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    h = lint(sys.argv[1])
    for t in h['temuan']:
        print(f"{t['level']:<10} {t['aturan']:<5} slide {t['slide']}: {t['pesan']}")
    print(('LULUS' if h['lulus'] else 'GAGAL') + f" · {h['gagal']} gagal · {h['peringatan']} peringatan · detail di lint.json")
    sys.exit(0 if h['lulus'] else 1)
