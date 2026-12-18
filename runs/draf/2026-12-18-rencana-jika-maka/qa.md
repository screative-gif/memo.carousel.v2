# QA draf · Rencana jika–maka (revisi 18 Des)

Sari (Claude) · 18 Desember 2026 · draf, tidak dipublikasi

**Keputusan: LULUS sebagai draf** (siap review pemilik).

## Alur dua mesin
- Commit Codex `387571d` hanya menambah `aset/s6b-sandar-hp.png`, `aset/prompt.md`, dan penanda. `kunci.py cek`: UTUH. `cek_aset`: OK.
- Setelah itu Claude mengubah `jam_status` HP menjadi 15.00 (A-15) dan membuat kunci baru.
- Render final, lint: LULUS · 0 gagal · 1 peringatan (M-08 slide 5, diterima: maskot pendamping kecil di samping angka, daftar butuh ruang).

## Feedback pemilik yang dicek
| Feedback | Hasil |
|---|---|
| Tidak ada kata yatim di judul (V-25) | OK, semua judul tanpa kata yatim; sampul satu kalimat per baris |
| Deskripsi lebih besar (V-26) | OK, teks 40 px, daftar 38 px, chat 30 px |
| Slide 3 lebih wow (V-27) | OK, pengantar di atas, judul dekoratif besar lime di tengah |
| Kalimat natural (C-15) | OK, kalimat mengalir; tidak ada slogan patah-patah |
| Chat pengingat berbunyi (A-13) | OK, pesan Memoris 15.00 mengingatkan cek kontrak |
| Maskot CTA tidak melayang (A-14, M-15) | OK, berdiri di dasar dan bersandar ke bingkai HP, tidak menutup chat |

## Maskot (M-02, M-12)
s6b: topi biru M putih, pinggiran ungu, baling-baling biru, ulir perak, tangan/kaki ungu, sepatu putih-biru. Tidak ada teks, logo lain, tanda seru.

## Catatan minor
- Slide 1 (dari putaran sebelumnya): mata maskot melirik ke samping, bukan ke laptop. Tidak menahan.
