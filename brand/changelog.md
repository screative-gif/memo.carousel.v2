# Changelog aturan

Catat setiap perubahan aturan permanen di sini, terbaru di atas. Format:

```
## YYYY-MM-DD · ID aturan · ringkas
- Sebelumnya: …
- Sekarang: …
- Alasan / feedback: (tautan Discord atau kutipan singkat)
- Contoh: brand/contoh/<file> (bila visual)
- Dicek otomatis: ya (cek-otomatis.json / lint.py / slide.css) | tidak
```

## 2026-12-18 · A-15 · Jam status bar HP
- Jam status bar tidak boleh lebih awal dari pesan terakhir (temuan QA draf rencana jika–maka: 12.43 vs 15.00). Dicek lint.

## 2026-12-18 · V-25, V-26, V-27, V-06, C-01, C-15, A-13, A-14, M-15, R-01, R-12 · Feedback draf rencana jika–maka
- V-25: tidak ada kata pendek yatim di judul; renderer mengecilkan judul otomatis sampai 20%, lint gagal bila masih ada.
- V-26: teks deskripsi naik ke 40 px (min 38), daftar 38 px, chat 30 px (min 28).
- V-27 + V-06: slide puncak lebih "wow" (pengantar di atas, judul dekoratif besar). Font dekoratif kini boleh di slide puncak, warna lime/putih untuk latar gelap.
- C-01 + C-15: bukan lagi "kalimat pendek satu napas"; hindari kalimat patah-patah ala AI, tulis mengalir seperti menjelaskan.
- A-13: simulasi pengingat wajib menampilkan pesan pengingat dari Memoris pada jamnya. A-14 + M-15: komposisi CTA padat, maskot tidak melayang.
- R-01 + R-12: konten boleh berbasis trivia/fakta unik dari media terkurasi (`media_kurasi` di cek-otomatis.json).
- Alasan / feedback: pemilik, 18 Des 2026.
- Dicek otomatis: V-25, V-26, V-06, M-15 (peringatan), R-01 ya; C-15, A-13, A-14, V-27 lewat QA.

## 2026-12-18 · M-13, M-14 · Alur dua mesin
- Claude menyusun draf dengan slot ilustrasi, Codex hanya mengisi gambar. Render `--izinkan-slot`, `aset/slot.json`, `tools/kunci.py`, mode ilustrasi di AGENTS.md, `workflow/dua-mesin.md`.
- Alasan: pemilik tidak puas dengan layout buatan Codex, tetapi butuh Codex untuk menggambar tanpa biaya API.
- Dicek otomatis: ya.

## 2026-12-18 · S-01, S-06 · Rapikan aturan sampul
- S-01 format kertas tidak lagi menyebut tema gelap (ikut V-23). S-06 baru merangkum font dekoratif judul sampul (V-06) dan header tetap kapsul. Dokumen template diperbaiki: garis header tetap tampil di sampul ilustrasi penuh.

## 2026-12-18 · V-23, V-24, V-19 · Tema gelap dibatasi, layout wajib variatif
- Sebelumnya: V-16 dan V-12 hanya arahan; draf pertama (prioritas-proyek-berubah) keluar 6 slide gelap dan 4 slide teks saja, tetap lulus lint dan QA.
- Sekarang: V-23 tema gelap maksimal 1 slide puncak (`"puncak": true`), sisanya terang/lavender. V-24 slide berurutan beda komposisi, minimal 3 komposisi di slide isi, maksimal 1 slide teks saja, ilustrasi di minimal separuh slide. Tabel pola layout di templates/README.md. Designer wajib menulis tabel layout dulu. Warna jam chat jadi #5f5f5f (temuan Sari, V-19).
- Alasan / feedback: pemilik, 18 Des 2026: "tiap slide harus lebih variatif layoutnya, warna gelap cuma kalau ada highlight atau puncak informasi".
- Contoh: brand/contoh/V-23-salah-semua-gelap.jpg
- Dicek otomatis: ya.

## 2026-12-17 · tim · Nama agen
- Rama (orkestrator), Laras (riset), Bayu (copywriter), Nadia (designer), Gilang (ilustrator), Sari (qa), Dodi (publisher). ID agen tidak berubah; nama dipasang lewat `nickname_candidates`.

## 2026-12-17 · P-04, F-12 · Telegram tetap tidak disebut
- Beranda memoris.id menyebut Telegram; pemilik memutuskan materi publik tetap hanya menyebut WhatsApp.
- Dicek otomatis: ya (pola "telegram" di cek-otomatis.json).

## 2026-12-17 · R-01–R-11, F-01–F-11 · Aturan riset dan fakta produk
- Baru: `brand/riset.md` (hierarki sumber, wajib paper asli, cek replikasi, batas kesimpulan, klaim ber-ID di `klaim.json`, topik mingguan oleh agen riset, riwayat topik 8 minggu, aturan tanpa akses web) dan `brand/produk.md` (fakta memoris.id per 2026-12-17).
- Lint: klaim per slide, status terverifikasi, footer cocok dengan penulis+tahun, replikasi/batas/kutipan terisi, fakta produk, angka tanpa klaim jadi GAGAL. Alat baru: `tools/cek_topik.py`, `tools/riwayat.py`.
- Temuan: beranda memoris.id menyebut Telegram; P-04 tetap berlaku sampai pemilik memutuskan.
- Alasan / feedback: pemilik menyetujui usulan perbaikan riset, 17 Des 2026.
- Dicek otomatis: ya.

## 2026-12-17 · V-06, V-11, V-22, M-10 · Keputusan dari contoh sampul
- V-06: font dekoratif (Caveat Brush, OFL) boleh untuk judul sampul; lint menolak di slide selain sampul.
- V-11: tanda seru ("!!") termasuk coretan seru yang dilarang.
- V-22 (baru): aksen dekoratif lain seperti not balok boleh bila mendukung cerita.
- M-10: tanpa foto, nama, atau karya orang nyata di ilustrasi.
- Header tetap kapsul memoris.id tanpa www; sorotan lavender berhuruf hitam tidak ditambahkan.
- Alasan / feedback: pemilik, 17 Des 2026.
- Dicek otomatis: V-06 ya (lint); lainnya QA.

## 2026-12-17 · V-21, S-01, S-04 · Sorotan tidak membulat; sampul format ilustrasi penuh
- Sebelumnya: sorotan siku-siku hanya disebut untuk sampul (S-04) dan sebagai arahan di V-04.
- Sekarang: V-21 WAJIB, semua sorotan kata siku-siku, tidak membulat (CSS `border-radius: 0`). S-01 menyebut dua format sampul: kertas + judul + maskot, atau ilustrasi penuh dengan judul menyesuaikan ilustrasi. Template: garis header tetap tampil di atas ilustrasi; `balon` punya gaya `papan`.
- Alasan / feedback: pemilik, 17 Des 2026, dengan tiga contoh sampul ilustrasi penuh.
- Contoh: brand/contoh/S-01-benar-adegan-penuh-*.jpg
- Dicek otomatis: sorotan dijamin template; kontras judul di atas ilustrasi dicek lint (S-03).

## 2026-12-17 · A-07 · Avatar asli ditambahkan
- File logo bohlam ungu dari pemilik disimpan sebagai `aset/logo/avatar.png` (160 × 160 PNG transparan), dipakai apa adanya di header kontak WhatsApp.

## 2026-12-17 · A-02–A-12, S-01–S-05, M-05, M-11, M-12, hosting · Port 10 commit terakhir dari memo.carousel (sampai 6ba35b4)
- CTA: mockup iPhone perak + WhatsApp iOS sesuai `contoh/A-benar-cta-proposal.png`, mode HP parsial (A-08), avatar asli wajib (A-07), gaya teks dua sisi sama (A-09), centang biru, jarak chat, balasan natural (A-06, A-10, A-11). Template `ponsel` ditulis ulang.
- Sampul: file baru `sampul.md` (komposisi adegan penuh/interaksi/judul dalam adegan/potret, judul dirancang bersama gambar, sorotan siku-siku, latar boleh melewati tepi). Template mendukung `latar` penuh dan `balon` dialog.
- Maskot: setiap kemunculan adalah ilustrasi baru yang berakting sesuai naskah (M-05); designer menulis `maskot.md` di folder run; gambar acuan tidak boleh dipakai langsung (M-11); setiap tokoh termasuk figuran wajib identitas lengkap (M-12).
- Hosting: Cloudinary tipe `raw` `.jpg`, unduhan harus identik byte, dukungan proxy dengan CA sistem.
- Skill `.agents/skills/memoris-cta` dan `memoris-cover` dibuat sebagai pembagian tugas per peran yang menunjuk ke `brand/`.
- Dicek otomatis: ya (lint A-03, A-07, A-08, A-09, A-12, M-11, S-03 kontras, S-05; cek_aset --latar).

## 2026-12-17 · semua · Migrasi ke v2
- Sebelumnya: aturan tersebar dan disalin di profil.md, AGENTS.md, FLOW.md, dan kelima file agen.
- Sekarang: aturan hanya di `brand/`, masing-masing ber-ID. Layout memakai template `templates/` + `tools/render.py`, dicek `tools/lint.py`. Agen ilustrator ditambahkan. Library pose maskot di `brand/maskot/pose/`.
- Catatan isi: semua ketentuan v1 dipindahkan tanpa mengubah maknanya, kecuali:
  - `senin-v3/` (tidak ada di repo v1) diganti library pose.
  - "CTA wajib memuat contoh chat" diganti "CTA wajib menampilkan ponsel dengan percakapan WhatsApp Memoris" supaya tidak bentrok dengan larangan label "Contoh chat".
  - Panduan konversi Canva dipindah ke `workflow/canva.md`.
