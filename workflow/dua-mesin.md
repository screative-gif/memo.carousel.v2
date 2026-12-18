# Alur dua mesin: Claude menyusun, Codex menggambar

Claude mengerjakan riset, naskah, layout, render, dan QA. Codex hanya membuat ilustrasi. Serah terima lewat satu branch GitHub per carousel. Tidak memakai API OpenAI.

## Ringkas
| Tahap | Siapa | Hasil |
|---|---|---|
| 1. Draf | Claude (Laras, Bayu, Nadia) | branch `draf/<tanggal>-<slug>` berisi folder run lengkap tanpa gambar, slot ilustrasi, `aset/slot.json`, `kunci.sha256`, penanda `SIAP-ILUSTRASI` |
| 2. Ilustrasi | Codex (Gilang saja) | `aset/*.png` + `aset/prompt.md`, penanda diganti `ILUSTRASI-SELESAI` |
| 3. Final | Claude (Nadia render, Sari QA) | JPEG final, `lint.json`, `qa.md` |
| 4. Review dan publikasi | alur lama | `workflow/mingguan.md` |

## 1 · Claude menyusun draf
1. Jalankan alur `workflow/produksi.md` sampai slides.json, tanpa tahap ilustrator.
2. Setiap ilustrasi baru ditulis di slides.json dengan `src: "aset/<nama>.png"` yang belum ada, dan arahan aktingnya di `maskot.md`.
3. `python3 tools/render.py --izinkan-slot <folder>/slides.json` → slot tampil sebagai kotak ungu putus-putus, dan `aset/slot.json` mencatat ukuran tampil tiap slot.
4. `python3 tools/lint.py --izinkan-slot <folder>/slides.json` harus LULUS (slot hanya PERINGATAN M-13).
5. `python3 tools/kunci.py buat <folder>`, buat file kosong `<folder>/SIAP-ILUSTRASI`, commit dengan `git add -f` ke branch `draf/<tanggal>-<slug>`, push.
6. Panggil Codex: komentar `@codex` di PR draf, atau biarkan jadwal Codex menemukannya (lihat bawah).

## 2 · Codex mengisi ilustrasi
Instruksi lengkap ada di `AGENTS.md` bagian "Mode ilustrasi". Ringkasnya: hanya peran Gilang, hanya boleh mengubah `aset/*.png` dan `aset/prompt.md`, ukuran gambar mengikuti `aset/slot.json`, cek dengan `tools/cek_aset.py` dan `tools/kunci.py cek`, lalu ganti `SIAP-ILUSTRASI` dengan `ILUSTRASI-SELESAI` dan push ke branch yang sama.

## 3 · Claude menyelesaikan
1. Tarik branch. `python3 tools/kunci.py cek <folder>` harus UTUH.
2. Render tanpa `--izinkan-slot`, lint harus LULUS tanpa M-13.
3. Sari menjalankan QA penuh. Ilustrasi yang melenceng: tulis revisi di `aset/revisi-ilustrasi.md`, buat lagi `SIAP-ILUSTRASI`, panggil Codex lagi. Maksimal 2 putaran, lalu tahan.

## Jadwal
Jadwal yang berlaku ada di `workflow/jadwal.md`. Bagian di bawah adalah rancangan awal.

## Jadwal (rancangan awal)
- 09.00 Claude menyusun draf (tahap 1).
- Codex dijadwalkan tiap 30 menit 09.30–10.30: cari branch `draf/*` yang punya `SIAP-ILUSTRASI`. Tidak ada → berhenti tanpa mengubah apa pun.
- 11.00 Claude menyelesaikan (tahap 3). `ILUSTRASI-SELESAI` belum ada → tahan dan lapor.
- 13.00 review Discord (alur lama).
