# Alur produksi satu carousel

Folder kerja: `runs/YYYY-MM-DD/<HARI>/` (tanggal Senin WIB; `HARI` = `MO`, `WE`, `FR`). Untuk draf di luar jadwal: `runs/draf/<slug>/`. Semua tahap menulis ke folder ini dan membaca hasil tahap sebelumnya dari file, bukan dari ingatan percakapan.

## Urutan dan kontrak antartahap

| # | Agen | Membaca | Menulis | Selesai bila |
|---|---|---|---|---|
| 0 | orkestrator (AGENTS.md) | permintaan, `rank.json` | `brief.md` | topik, situasi P-05, tujuan, batasan jelas |
| 1 | `riset` | `brief.md`, `brand/riset.md`, `brand/identitas.md`, `brand/produk.md`, `runs/riwayat-topik.json` | `riset.md`, `klaim.json` | satu sudut terpilih; setiap klaim ber-ID, sumber primer dibuka, replikasi dan batas terisi (R-01–R-07) |
| 2 | `copywriter` | `brief.md`, `riset.md`, `klaim.json`, `brand/copy.md`, `brand/cta.md` | `naskah.md`, `caption.txt` | 3 calon pembuka + pilihan, teks per slide bertanda [K-ID], alt text, chat CTA |
| 3 | `designer` (tata letak + akting) | `naskah.md`, `brand/visual.md`, `brand/sampul.md`, `brand/maskot.md`, `templates/README.md` | `maskot.md`, `slides.json` | judul sampul sudah dirender dulu; setiap kemunculan maskot punya arahan akting |
| 4 | `ilustrator` | `maskot.md`, `brand/maskot.md`, `brand/sampul.md`, `brand/maskot/pose/` | `aset/*.png`, `aset/prompt.md` | ilustrasi baru per kemunculan, lulus `tools/cek_aset.py`, setiap tokoh cocok character sheet |
| 5 | `designer` (render) | `slides.json`, `aset/` | `01.jpg…`, `kontak.jpg`, `render/`, `lint.json` | `tools/lint.py` LULUS dan `kontak.jpg` sudah dilihat |
| 6 | `qa` | semua file di atas + `brand/` | `qa.md` | semua ID aturan dicek; GAGAL dikembalikan ke pemilik |
| 7 | (jadwal) | lihat `workflow/mingguan.md` | `canva.txt`, review Discord, `post.json`, `qa.sha256` | – |
| 8 | `publisher` | `post.json`, `qa.sha256` | `media.id` | lihat `workflow/mingguan.md` |

Tahap 3–5 boleh berulang. Bila ilustrasi tidak bisa dibuat (alat tidak tersedia atau hasil terus melenceng), ilustrator menulis alasannya di `aset/prompt.md` dan orkestrator **menahan review**. Pose acuan tidak boleh dipakai sebagai pengganti (M-11).

## Pengembalian revisi
QA menulis temuan per slide dengan ID aturan dan **pemilik** perbaikan:
- teks, caption, chat → `copywriter`
- klaim, sumber, `klaim.json`, `brand/produk.md` → `riset`
- layout, ukuran, ruang, lint → `designer`
- maskot, ilustrasi → `ilustrator`

Pemilik memperbaiki, designer render + lint ulang, lalu QA memeriksa **seluruh paket** lagi (bukan hanya slide yang diubah). Batas 3 putaran; setelah itu tahan dan laporkan ke manusia.

## Format file

**brief.md**: topik, situasi kerja (P-05), tujuan pembaca, sumber dari `topics.json`/`rank.json`, larangan khusus, jenis run (`draf` | `jadwal`).

**riset.md**: masalah pembaca, tiga sudut dan pilihan, catatan per klaim, ringkasan K-ID dengan kalimat aman untuk slide, baris footer C-08. **klaim.json**: format di `brand/riset.md` dan contoh `examples/doorway/klaim.json`.

**naskah.md**: tiga calon pembuka dan alasan pilihan; lalu per slide: `peran`, teks persis seperti di slide (dengan markup `==…==`/`_…_`) dan tanda [K-ID] untuk setiap klaim, maksud visual dan ekspresi maskot, sumber (format C-08), alt text; chat CTA beserta pola memoris.id yang diadaptasi (A-06).

**maskot.md** (ditulis designer sebelum layout): diawali **tabel layout** (slide, tema, pola, elemen visual, posisi maskot/objek) yang memenuhi V-23 dan V-24; lalu per kemunculan: nama file target, slide, apa yang terjadi, emosi, arah pandang, gestur tubuh dan tangan, properti, jumlah dan peran tokoh, framing (utuh/close-up/latar adegan penuh), perkiraan ukuran dan posisi tampil, area yang harus tenang untuk judul (sampul), acuan yang dilampirkan. Juga catatan pembanding dengan carousel terakhir.

**aset/prompt.md**: per gambar: prompt final, referensi yang dilampirkan, jumlah percobaan, hasil `cek_aset.py`, jumlah tokoh, catatan kecocokan character sheet per tokoh.

**qa.md**: tabel per slide (OK / GAGAL + ID + pemilik), tabel per kemunculan maskot (jumlah tokoh, cek identitas tiap tokoh M-12, kecocokan akting dengan naskah M-05), ringkasan lint (peringatan yang diterima beserta alasannya), cek mata atas aturan non-lint, keputusan akhir `LULUS` / `GAGAL` / `TAHAN`.
