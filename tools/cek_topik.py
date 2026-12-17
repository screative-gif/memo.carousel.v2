#!/usr/bin/env python3
"""Cek topics.json mingguan sebelum ballot Discord (R-09, R-10).

    python3 tools/cek_topik.py runs/2026-12-14/topics.json

Wajib: 10 topik unik; title, weight 0-100, source, source_url https, rationale;
tidak bentrok dengan runs/riwayat-topik.json dalam 8 minggu terakhir; tidak saling mirip.
"""
import json, re, sys
from datetime import date
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from riwayat import cek, mirip


def periksa(path):
    p = Path(path)
    topik = json.loads(p.read_text())
    gagal = []
    if not isinstance(topik, list) or len(topik) != 10:
        return ['R-09 topics.json harus berisi tepat 10 objek.']
    m = re.search(r'(\d{4}-\d{2}-\d{2})', str(p.resolve()))
    hari = date.fromisoformat(m.group(1)) if m else date.today()
    for i, t in enumerate(topik, 1):
        for f in ('title', 'weight', 'source', 'source_url', 'rationale'):
            if not t.get(f) and t.get(f) != 0:
                gagal.append(f'R-09 topik {i}: field "{f}" kosong.')
        if not isinstance(t.get('weight'), (int, float)) or not 0 <= t['weight'] <= 100:
            gagal.append(f'R-09 topik {i}: weight harus angka 0-100.')
        if not str(t.get('source_url', '')).startswith('https://'):
            gagal.append(f'R-09 topik {i}: source_url harus tautan https ke sumber primer yang sudah dibuka.')
        if not re.search(r'(19|20)\d\d', str(t.get('source', ''))):
            gagal.append(f'R-09 topik {i}: source harus memuat penulis dan tahun.')
        for r in cek(t.get('title', ''), t.get('source_url'), hari_ini=hari, sumber_teks=str(t.get('source', ''))):
            gagal.append(f'R-10 topik {i} "{t.get("title")}" bentrok dengan {r["tanggal"]} "{r["judul"]}" ({r["alasan"]}). '
                         'Ganti topik, atau tulis sudut baru di rationale dan minta persetujuan manusia.')
    judul = [t.get('title', '') for t in topik]
    if len({j.strip().casefold() for j in judul}) != 10:
        gagal.append('R-09 ada judul topik yang sama persis.')
    for i in range(10):
        for j in range(i + 1, 10):
            if mirip(judul[i], judul[j]) >= 0.5:
                gagal.append(f'R-10 topik {i + 1} dan {j + 1} terlalu mirip satu sama lain.')
    return gagal


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    g = periksa(sys.argv[1])
    for x in g:
        print('GAGAL', x)
    print('LULUS' if not g else f'GAGAL · {len(g)} temuan')
    sys.exit(1 if g else 0)
