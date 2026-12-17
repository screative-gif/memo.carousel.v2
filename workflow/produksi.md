# Alur produksi satu carousel

Folder kerja: `runs/YYYY-MM-DD/<HARI>/` (tanggal Senin WIB; `HARI` = `MO`, `WE`, `FR`). Untuk draf di luar jadwal: `runs/draf/<slug>/`. Semua tahap menulis ke folder ini dan membaca hasil tahap sebelumnya dari file, bukan dari ingatan percakapan.

## Urutan dan kontrak antartahap

| # | Agen | Membaca | Menulis | Selesai bila |
|---|---|---|---|---|
| 0 | orkestrator (AGENTS.md) | permintaan, `rank.json` | `brief.md` | topik, situasi P-05, tujuan, batasan jelas |
| 1 | `riset` | `brief.md`, `brand/identitas.md` | `riset.md` | satu sudut terpilih, setiap klaim punya URL + tanggal + kutipan pendukung |
| 2 | `copywriter` | `brief.md`, `riset.md`, `brand/copy.md`, `brand/cta.md` | `naskah.md`, `caption.txt` | 3 calon pembuka + pilihan, teks per slide, alt text, chat CTA |
| 3 | `designer` (tata letak) | `naskah.md`, `brand/visual.md`, `templates/README.md`, `brand/maskot/pose/index.json` | `slides.json`, `aset/brief-ilustrasi.md` | semua slide punya blok; gambar baru dipesan di brief ilustrasi |
| 4 | `ilustrator` | `aset/brief-ilustrasi.md`, `brand/maskot.md`, `brand/maskot/pose/` | `aset/*.png`, `aset/prompt.md` | setiap PNG lulus `tools/cek_aset.py` dan cocok character sheet |
| 5 | `designer` (render) | `slides.json`, `aset/` | `01.jpg…`, `kontak.jpg`, `render/`, `lint.json` | `tools/lint.py` LULUS dan `kontak.jpg` sudah dilihat |
| 6 | `qa` | semua file di atas + `brand/` | `qa.md` | semua ID aturan dicek; GAGAL dikembalikan ke pemilik |
| 7 | (jadwal) | lihat `workflow/mingguan.md` | `canva.txt`, review Discord, `post.json`, `qa.sha256` | – |
| 8 | `publisher` | `post.json`, `qa.sha256` | `media.id` | lihat `workflow/mingguan.md` |

Tahap 3–5 boleh berulang: bila ilustrasi tidak bisa dibuat sesuai brief, ilustrator menulis alasannya di `aset/prompt.md` dan designer mengganti blok (misalnya memakai pose library).

## Pengembalian revisi
QA menulis temuan per slide dengan ID aturan dan **pemilik** perbaikan:
- teks, caption, chat → `copywriter`
- klaim, sumber → `riset`
- layout, ukuran, ruang, lint → `designer`
- maskot, ilustrasi → `ilustrator`

Pemilik memperbaiki, designer render + lint ulang, lalu QA memeriksa **seluruh paket** lagi (bukan hanya slide yang diubah). Batas 3 putaran; setelah itu tahan dan laporkan ke manusia.

## Format file

**brief.md**: topik, situasi kerja (P-05), tujuan pembaca, sumber dari `topics.json`/`rank.json`, larangan khusus, jenis run (`draf` | `jadwal`).

**naskah.md**: tiga calon pembuka dan alasan pilihan; lalu per slide: `peran`, teks persis seperti di slide (dengan markup `==…==`/`_…_`), maksud visual dan ekspresi maskot, sumber (format C-08), alt text; chat CTA beserta pola memoris.id yang diadaptasi (A-06).

**aset/brief-ilustrasi.md**: per gambar: nama file target, slide, jenis, pose, ekspresi, properti, framing (utuh/close-up), arah hadap, perkiraan ukuran tampil, pose library yang dilampirkan sebagai referensi.

**aset/prompt.md**: per gambar: prompt final, referensi yang dilampirkan, jumlah percobaan, hasil `cek_aset.py`, catatan kecocokan character sheet.

**qa.md**: tabel per slide (OK / GAGAL + ID + pemilik), ringkasan lint (peringatan yang diterima beserta alasannya), cek mata atas aturan non-lint, keputusan akhir `LULUS` / `GAGAL` / `TAHAN`.
