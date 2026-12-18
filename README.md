# Memoris carousel v2 · @memorisdotid

Pipeline agen Codex untuk carousel Instagram Memoris dengan ilustrasi maskot. Codex membaca `AGENTS.md` (orkestrator) dan memanggil enam agen di `.codex/agents/`: **riset → copywriter → designer → ilustrator → designer (render) → qa → publisher**.

## Kenapa v2
| v1 | v2 |
|---|---|
| Satu aturan disalin di 4–6 file | Aturan hanya di `brand/`, masing-masing punya ID (`V-01`, `M-04`, …) |
| Aturan baru ditambal di akhir paragraf | Aturan diubah di tempat + dicatat di `brand/changelog.md` |
| Layout dibuat ulang tiap run | Template terkunci: `slides.json` → `tools/render.py` → JPEG |
| QA menilai semua dengan mata | `tools/lint.py` mengecek margin, luber, logo, CTA, larangan teks, duplikat, maskot terpotong |
| Designer juga menggambar maskot | Agen `ilustrator`: ilustrasi baru per adegan dari arahan akting `maskot.md`, character sheet, prompt dasar |

## Menjalankan di Codex
1. Paling lengkap di **Codex app (desktop), CLI, atau IDE**: buka folder repo ini, Codex membaca `AGENTS.md` dan custom agent di `.codex/agents/`. Di **Codex cloud/web**, custom agent tidak dimuat; Rama menjalankan peran-peran itu sendiri berurutan sesuai `AGENTS.md`.
2. Setup: `bash scripts/setup.sh` (di Codex cloud isi sebagai **Install script**). Environment perlu akses internet untuk riset (Laras) dan untuk mengunduh browser Playwright.
3. Contoh perintah pertama: *"Rama, buat carousel draf tentang kenapa kita lupa follow-up setelah rapat. Simpan di runs/draf/. Jangan publikasi."*
4. Cek hasilnya di `runs/draf/<slug>/kontak.jpg` dan `qa.md`.

Tim: **Rama** (orkestrator), **Laras** (riset), **Bayu** (copywriter), **Nadia** (designer), **Gilang** (ilustrator), **Sari** (QA), **Dodi** (publisher).

## Alur dua mesin (Claude + Codex)
Claude menyusun riset, naskah, dan layout; Codex hanya menggambar ilustrasi. Lihat `workflow/dua-mesin.md`.

Jadwal otomatis (topik Jumat, draf dan review Senin/Rabu/Jumat): `workflow/jadwal.md`.

## Mau mengubah sesuatu? Edit di sini
| Yang ingin diubah | File |
|---|---|
| Gaya bahasa slide atau caption | `brand/copy.md` |
| Aturan riset, standar sumber, topik mingguan | `brand/riset.md` |
| Fitur dan paket Memoris yang boleh diklaim | `brand/produk.md` |
| Kata/frasa terlarang, kata pengisi, batas angka lint | `brand/cek-otomatis.json` |
| Warna, ukuran huruf, margin, tampilan ponsel | `templates/slide.css` |
| Aturan layout, ruang kosong, coretan | `brand/visual.md` |
| Ciri maskot, prompt generate, aturan pemakaian | `brand/maskot.md` |
| Gambar acuan identitas maskot | `brand/maskot/pose/` + `index.json` |
| Sampul | `brand/sampul.md` |
| CTA, mockup iPhone, isi chat WhatsApp | `brand/cta.md` |
| Urutan agen dan file antartahap | `workflow/produksi.md` |
| Jadwal, Discord, publikasi | `workflow/mingguan.md` |

Atau cukup bilang ke Codex: *"jadikan aturan permanen: …"*. Codex akan mengikuti `workflow/revisi.md`: mengubah satu baris di `brand/`, menambah cek lint bila bisa, mencatat changelog, lalu commit dan push. Saat menyampaikan feedback, sebut ID aturan dan nomor slide bila bisa (misalnya *"M-08 slide 5: maskot terlalu kecil"*).

## Setup
```bash
pip install -r requirements.txt
python3 -m playwright install chromium     # atau pakai Chrome yang sudah ada di mesin
```
Avatar asli Memoris.id untuk mockup WhatsApp disimpan di `brand/aset/logo/avatar.png` (atau `.svg`); tanpa file ini lint CTA gagal (A-07).

Untuk emoji di chat CTA, mesin perlu font emoji (mis. `fonts-noto-color-emoji` di Linux).

Coba render contoh:
```bash
python3 tools/render.py examples/doorway/slides.json
python3 tools/lint.py   examples/doorway/slides.json
```

## Variabel lingkungan (jangan di-commit)
`DISCORD_BOT_TOKEN`, `CLOUDINARY_CLOUD_NAME`, `CLOUDINARY_API_KEY`, `CLOUDINARY_API_SECRET`, `IG_TOKEN`, `IG_VERSION=v27.0`.

Jadwal Senin, Rabu, Jumat memakai Asia/Jakarta. Penjadwal eksternal harus memakai environment repo ini dan direktori akar repo. Pastikan `runs/` (hasil kerja dan bukti kirim) bertahan antarsesi. Detail di `workflow/mingguan.md`.

## Struktur
```
AGENTS.md              orkestrator untuk Codex
.agents/skills/        memoris-cover, memoris-cta (pembagian tugas per peran, menunjuk ke brand/)
.codex/agents/         riset, copywriter, designer, ilustrator, qa, publisher
brand/                 aturan ber-ID, aset (logo, font, tekstur), maskot, contoh benar/salah, changelog
templates/             slide.css + dokumentasi format slides.json
tools/                 render.py, lint.py, cek_aset.py
workflow/              produksi, mingguan, revisi, canva
ops/                   discord_flow, hosting, publish, check_instagram, simulasi, send_preview
examples/              doorway (template v2) dan doorway-v8-asli (hasil v1)
runs/                  folder kerja (tidak di-commit)
```
