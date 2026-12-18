# QA draf · Rencana jika–maka (uji alur dua mesin)

Sari (Claude) · 18 Desember 2026 · draf, tidak dipublikasi

**Keputusan: LULUS sebagai draf** (siap review manusia). Dua catatan minor di bawah, tidak menahan.

## Pemeriksaan alur dua mesin
- `tools/kunci.py cek`: **UTUH**. Commit Codex `99424df` hanya mengubah `aset/*.png`, `aset/prompt.md`, dan penanda `SIAP-ILUSTRASI` → `ILUSTRASI-SELESAI` (M-14).
- `tools/cek_aset.py`: keempat PNG OK (transparan, tidak terpotong, resolusi cukup).
- Render final tanpa slot, lint: **LULUS · 0 gagal · 0 peringatan** (M-13 terisi semua).

## Per slide
| Slide | Hasil | Catatan |
|---|---|---|
| 1 sampul | OK | Format kertas terang (S-01). Judul tidak tertutup. Jempol ke ponsel terbaca. |
| 2 situasi | OK | Akting fokus serius, ponsel terabaikan di kanan, beda jelas dari slide 1 (M-05). |
| 3 puncak | OK | Satu-satunya slide gelap, `puncak` (V-23); satu-satunya slide teks saja (V-24). K1 dan footer cocok. |
| 4 bedanya | OK | Dua kartu sama besar, panah di tengah (V-08). K2 dan footer cocok. |
| 5 cara | OK | Angka + daftar + maskot menunjuk daftar. K2. |
| 6 CTA | OK | HP parsial, avatar asli, centang biru, maskot tidak menutup chat (A-01–A-12). K3 sesuai F-01, F-03, F-12. |

## Maskot (M-02, M-12)
Empat gambar, masing-masing satu tokoh. Semua memakai topi biru berlencana M putih, pinggiran ungu, baling-baling biru dengan bola ungu, ulir perak, tangan/kaki ungu, sepatu putih-biru. Tidak ada coretan seru, teks, atau logo lain (V-11, M-10). Pensil di topi slide 5 tidak menutup lencana.

## Catatan minor (tidak menahan)
1. **Slide 1:** arahan meminta mata tetap ke laptop; hasilnya melirik ke samping. Pesan "nanti" masih terbaca dari jempol, tapi kurang tajam.
2. **Slide 6:** arahan meminta mata ke kiri atas (ke chat); hasilnya melihat ke kanan atas, walau telunjuk sudah ke kiri.
Bila pemilik ingin diperbaiki: tulis di `aset/revisi-ilustrasi.md`, buat lagi `SIAP-ILUSTRASI`, panggil Codex mode ilustrasi.

## Riset dan copy
K1 (Gollwitzer & Sheeran 2006, 94 uji) dan K2 (Sheeran, Listrom & Gollwitzer 2025, 642 uji) dibuka dari DOI/repositori; kalimat slide tidak menyebut angka efek dan tidak melebihi batas (R-04). Kata pengisi dan pengulangan bersih (lint). Caption tanpa hashtag, tanpa ajakan simpan, hanya WhatsApp.
