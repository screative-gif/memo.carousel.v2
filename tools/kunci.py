#!/usr/bin/env python3
"""Kunci isi draf sebelum diserahkan ke Codex untuk ilustrasi (M-14, workflow/dua-mesin.md).

    python3 tools/kunci.py buat runs/draf/<slug>   # Claude: setelah slides.json + naskah final
    python3 tools/kunci.py cek  runs/draf/<slug>   # siapa pun: pastikan hanya aset yang berubah

File yang dikunci: slides.json, naskah.md, caption.txt, klaim.json, riset.md, maskot.md, brief.md.
Codex hanya boleh menambah/mengubah aset/*.png dan aset/prompt.md.
"""
import hashlib, sys
from pathlib import Path

DIKUNCI = ['slides.json', 'naskah.md', 'caption.txt', 'klaim.json', 'riset.md', 'maskot.md', 'brief.md']


def sidik(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def buat(d):
    baris = [f'{sidik(d / f)}  {f}' for f in DIKUNCI if (d / f).exists()]
    (d / 'kunci.sha256').write_text('\n'.join(baris) + '\n')
    return baris


def cek(d):
    k = d / 'kunci.sha256'
    if not k.exists():
        return None
    berubah = []
    for baris in k.read_text().split('\n'):
        if not baris.strip():
            continue
        h, f = baris.split('  ', 1)
        if not (d / f).exists() or sidik(d / f) != h:
            berubah.append(f)
    return berubah


if __name__ == '__main__':
    if len(sys.argv) != 3 or sys.argv[1] not in ('buat', 'cek'):
        sys.exit(__doc__)
    d = Path(sys.argv[2])
    if sys.argv[1] == 'buat':
        for b in buat(d):
            print('dikunci', b.split('  ')[1])
    else:
        r = cek(d)
        if r is None:
            sys.exit('Belum ada kunci.sha256.')
        print('UTUH' if not r else 'BERUBAH: ' + ', '.join(r))
        sys.exit(1 if r else 0)
