#!/usr/bin/env python3
"""Unggah JPEG final ke Cloudinary dan tulis post.json (jalankan dari akar repo).

    python3 ops/siapkan_post.py runs/draf/<tanggal>-<slug>

Syarat: qa.md berisi keputusan LULUS. Hasil: post.json (account, caption, images).
Setelah itu QA (Sari) memeriksa post.json lalu: sha256sum post.json > qa.sha256
"""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from hosting import upload_slide

d = Path(sys.argv[1]) if len(sys.argv) == 2 else sys.exit(__doc__)
qa = (d / 'qa.md').read_text() if (d / 'qa.md').exists() else ''
if not re.search(r'Keputusan:\s*\**\s*LULUS', qa):
    sys.exit('qa.md belum LULUS. Publikasi ditahan.')
files = sorted(d.glob('[0-9][0-9].jpg'))
if not 2 <= len(files) <= 10:
    sys.exit('Jumlah JPEG tidak valid')
urls = [upload_slide(f) for f in files]
post = {'account': 'memorisdotid', 'caption': (d / 'caption.txt').read_text().strip(), 'images': urls}
(d / 'post.json').write_text(json.dumps(post, ensure_ascii=False, indent=1))
print(f'post.json siap dengan {len(urls)} gambar')
