#!/usr/bin/env python3
"""Cek dan rapikan ilustrasi hasil generate sebelum dipakai designer.

    python3 tools/cek_aset.py runs/2026-12-14/MO/aset/*.png            # cek saja
    python3 tools/cek_aset.py --rapikan runs/2026-12-14/MO/aset/*.png  # buang padding transparan

Cek per file (ID aturan di brand/maskot.md):
  M-03  PNG dengan kanal alpha, latar benar-benar transparan (bukan kotak-kotak palsu)
  M-04  tidak terpotong di tepi file (tambahkan --close-up untuk pose close-up/mengintip yang disengaja)
  M-09  sisi terpanjang konten minimal 900 px supaya tajam di slide
"""
import argparse, sys
from pathlib import Path
from PIL import Image


def cek(p, close_up=False, latar=False):
    masalah = []
    im = Image.open(p)
    if latar:   # ilustrasi adegan penuh untuk sampul (S-02): boleh opaque dan menyentuh tepi
        if im.width < 1080 or im.height < 1350:
            masalah.append(f'M-09 latar adegan {im.width}x{im.height}, minimal 1080x1350.')
        return masalah
    if im.format != 'PNG' or im.mode not in ('RGBA', 'LA'):
        return [f'M-03 bukan PNG transparan ({im.format} {im.mode}). Minta latar transparan atau hapus latar.']
    a = im.getchannel('A')
    w, h = im.size
    lo, hi = a.getextrema()
    if lo > 10:
        masalah.append('M-03 tidak ada piksel transparan. Latar belum dihapus.')
    # Latar kotak-kotak palsu: sudut opaque dan berwarna abu/putih berselang
    sudut = [im.convert('RGBA').getpixel(xy) for xy in ((2, 2), (w - 3, 2), (2, h - 3), (w - 3, h - 3))]
    if all(px[3] > 200 for px in sudut):
        masalah.append('M-03 keempat sudut opaque. Kemungkinan latar putih/kotak-kotak palsu.')
    if not close_up:
        for nama, kotak in (('atas', (0, 0, w, 1)), ('bawah', (0, h - 1, w, h)), ('kiri', (0, 0, 1, h)), ('kanan', (w - 1, 0, w, h))):
            if a.crop(kotak).getextrema()[1] > 128:
                masalah.append(f'M-04 konten menyentuh tepi {nama}. Maskot/objek kemungkinan terpotong (baling-baling, tangan, sepatu).')
    bb = a.point(lambda v: 255 if v > 24 else 0).getbbox()
    if bb and max(bb[2] - bb[0], bb[3] - bb[1]) < 900:
        masalah.append(f'M-09 konten hanya {bb[2] - bb[0]}x{bb[3] - bb[1]} px. Generate di resolusi lebih besar.')
    return masalah


def rapikan(p):
    im = Image.open(p).convert('RGBA')
    bb = im.getchannel('A').point(lambda v: 255 if v > 24 else 0).getbbox()
    if not bb:
        return
    pad = int(0.02 * max(bb[2] - bb[0], bb[3] - bb[1]))
    bb = (max(0, bb[0] - pad), max(0, bb[1] - pad), min(im.width, bb[2] + pad), min(im.height, bb[3] + pad))
    im.crop(bb).save(p)


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('file', nargs='+')
    ap.add_argument('--rapikan', action='store_true', help='potong padding transparan, sisakan 2%%')
    ap.add_argument('--close-up', action='store_true', help='izinkan konten menyentuh tepi (pose close-up/mengintip)')
    ap.add_argument('--latar', action='store_true', help='ilustrasi adegan penuh sampul: boleh opaque, cek resolusi saja')
    a = ap.parse_args()
    gagal = 0
    for f in a.file:
        m = cek(f, a.close_up, a.latar)
        if a.rapikan and not a.latar and not any(x.startswith('M-03') for x in m):
            rapikan(f)
        print(('OK    ' if not m else 'GAGAL ') + f)
        for x in m:
            print('      ' + x)
        gagal += bool(m)
    sys.exit(1 if gagal else 0)
