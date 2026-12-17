#!/usr/bin/env python3
"""Riwayat topik dan sumber yang sudah dipakai (R-10). Disimpan di runs/riwayat-topik.json (persisten, tidak di-commit).

    python3 tools/riwayat.py tambah runs/2026-12-14/MO        # setelah carousel terbit / disetujui
    python3 tools/riwayat.py cek "Judul topik" [--sumber URL] [--sumber-teks "Penulis, 2011"]
    python3 tools/riwayat.py daftar                             # tampilkan riwayat
"""
import argparse, json, re, sys
from datetime import date, datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILE = ROOT / 'runs' / 'riwayat-topik.json'
MINGGU = 8
KATA_UMUM = {'yang', 'dan', 'di', 'ke', 'dari', 'kok', 'kenapa', 'bisa', 'apa', 'aja', 'ini', 'itu', 'kita', 'kamu', 'udah',
             'masih', 'malah', 'jadi', 'buat', 'pas', 'sama', 'lebih', 'the', 'of', 'a', 'and', 'tapi', 'mau'}


def muat():
    return json.loads(FILE.read_text()) if FILE.exists() else []


def kata(t):
    return {w for w in re.findall(r'[a-z0-9]+', t.lower()) if w not in KATA_UMUM and len(w) > 2}


def mirip(a, b):
    x, y = kata(a), kata(b)
    return len(x & y) / max(1, len(x | y))


def norm_url(u):
    return re.sub(r'^https?://(www\.|dx\.)?', '', (u or '').strip().lower()).rstrip('/')


def cek(judul, sumber_url=None, hari_ini=None, kecuali_folder=None, sumber_teks=None):
    """Kembalikan daftar entri riwayat yang bentrok dalam 8 minggu terakhir."""
    hari_ini = hari_ini or date.today()
    batas = hari_ini - timedelta(weeks=MINGGU)
    bentrok = []
    for r in muat():
        if kecuali_folder and r.get('folder') == kecuali_folder:
            continue
        if datetime.strptime(r['tanggal'], '%Y-%m-%d').date() < batas:
            continue
        alasan = []
        if max(mirip(judul, r['judul']), mirip(judul, r.get('topik', ''))) >= 0.5:
            alasan.append('judul mirip')
        if sumber_url and norm_url(sumber_url) in {norm_url(s.get('url')) for s in r.get('sumber', [])}:
            alasan.append('sumber sama')
        if sumber_teks:
            st = sumber_teks.lower()
            for x in r.get('sumber', []):
                nama = re.split(r'[ ,&]', str(x.get('penulis') or '').strip())[0].lower()
                if nama and nama in st and str(x.get('tahun')) in st:
                    alasan.append('penulis dan tahun sumber sama')
                    break
        if alasan:
            bentrok.append({**r, 'alasan': ', '.join(alasan)})
    return bentrok


def tambah(folder):
    d = (ROOT / folder) if not Path(folder).is_absolute() else Path(folder)
    slides = json.loads((d / 'slides.json').read_text())
    judul = slides.get('judul_kampanye') if isinstance(slides, dict) else None
    if not judul:
        sys.exit('slides.json perlu field "judul_kampanye".')
    sumber = []
    if (d / 'klaim.json').exists():
        for k in json.loads((d / 'klaim.json').read_text())['klaim']:
            s = k.get('sumber', {})
            if s.get('jenis_sumber') != 'produk':
                sumber.append({'penulis': s.get('penulis'), 'tahun': s.get('tahun'), 'url': s.get('url')})
    rel = str(d.resolve().relative_to(ROOT)) if ROOT in d.resolve().parents else str(d)
    m = re.search(r'(\d{4}-\d{2}-\d{2})', rel)
    data = [r for r in muat() if r.get('folder') != rel]
    topik = slides.get('topik', '') if isinstance(slides, dict) else ''
    data.append({'tanggal': m.group(1) if m else date.today().isoformat(), 'judul': judul, 'topik': topik, 'folder': rel, 'sumber': sumber})
    FILE.parent.mkdir(exist_ok=True)
    FILE.write_text(json.dumps(sorted(data, key=lambda r: r['tanggal']), ensure_ascii=False, indent=1))
    print(f'Tercatat: {judul} ({len(sumber)} sumber)')


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    t = sub.add_parser('tambah'); t.add_argument('folder')
    c = sub.add_parser('cek'); c.add_argument('judul'); c.add_argument('--sumber'); c.add_argument('--sumber-teks')
    sub.add_parser('daftar')
    a = ap.parse_args()
    if a.cmd == 'tambah':
        tambah(a.folder)
    elif a.cmd == 'cek':
        b = cek(a.judul, a.sumber, sumber_teks=a.sumber_teks)
        for r in b:
            print(f"BENTROK {r['tanggal']} {r['judul']} ({r['alasan']})")
        print('AMAN' if not b else f'{len(b)} bentrok dalam {MINGGU} minggu terakhir')
        sys.exit(1 if b else 0)
    else:
        for r in muat():
            print(r['tanggal'], r['judul'], '·', ', '.join(f"{s['penulis']} {s['tahun']}" for s in r.get('sumber', [])))
