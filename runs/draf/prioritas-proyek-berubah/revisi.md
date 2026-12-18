# Revisi draf · Prioritas proyek berubah

## 18 Desember 2026 · Revisi tampilan enam slide

> Revisi draf `runs/draf/prioritas-proyek-berubah/` sesuai aturan terbaru, terutama V-23 (tema gelap maks 1 slide puncak), V-24 (layout variatif), dan aturan sampul S-01 sampai S-06.

Rama menggabungkan `origin/main` pada revisi `130bfe4` ke branch draf. Lint baru menemukan sembilan pelanggaran pada versi awal. Enam slide memakai tema gelap, tiga slide isi hanya berisi teks, dan dua dari enam slide memiliki ilustrasi.

| Slide | Aturan | Pemilik | Perubahan |
|---|---|---|---|
| 1 | S-01–S-06, V-23 | Bayu dan Nadia | Judul hitam dua baris di atas kertas putih. Nadia mengukur judul tanpa gambar dan mempertahankan ilustrasi dua map. |
| 2 | V-23, V-24 | Bayu, Nadia dan Gilang | Ilustrasi baru berupa jam meja dan dua map di atas narasi, dengan kertas lavender. |
| 3 | V-23, V-24 | Nadia | Satu-satunya slide gelap, ditandai `puncak: true`. Tipografi menekankan temuan DORA. |
| 4 | V-23, V-24 | Bayu, Nadia dan Gilang | Maskot baru mengetik di ponsel, berdampingan dengan pertanyaan yang bisa dikirim ke tim. |
| 5 | V-08, V-23, V-24 | Nadia | Dua kartu jadwal pada kertas terang membedakan waktu mulai dan waktu kirim. |
| 6 | V-19, V-23, A-08 | Bayu dan Nadia | Kertas lavender, judul hitam, percakapan dan ilustrasi tetap. Warna jam mengikuti pembaruan template dari main. |

Bayu menyelaraskan arahan visual dan teks alternatif. Klaim, sumber, isi percakapan dan caption tetap sama. Perencanaan komposisi tercatat di [maskot.md](maskot.md). Hasil audit terbaru ada di [qa.md](qa.md).

### Tindak lanjut jam chat

Template dari `main` memakai `#5f5f5f`. Kontras jam menjadi 5,76:1 pada gelembung hijau dan 6,39:1 pada putih. Keduanya melewati ambang V-19 sebesar 4,5:1. Warna jam dari main dipertahankan.

### V-19 · Label memoris.id di slide 1, 2, 4, 5 dan 6

> Ya, perbaiki label dan uji ulang

Pemilik menyetujui perubahan bersama setelah Nadia dan Sari menemukan kontras 4,32:1 pada tema terang dan lavender. Rama mengubah latar kapsul dari #AA42F9 menjadi #A53BF5 melalui commit terpisah `cdb14f8`. Huruf putih kini berkontras 4,62:1. Warna sorotan, logo dan kapsul di atas gradasi tidak berubah. Lint mengukur kontras label pada kedua tema kertas dari hasil render.

Uji ulang Doorway lulus. Dengan warna lama pada salinan laporan, lint menolak kelima label yang bermasalah. Nadia merender ulang draf, lalu Sari memeriksa paket lengkap.

---

## Riwayat 17 Desember 2026 · Temuan sebelum pembaruan template

### Slide 6 · V-19 · Nadia (designer)

**Masukan Sari (QA)**

> Konfirmasi V-19 slide 6 gagal, warna jam terkunci #7a7a7a pada dua latar hanya 3,87:1 dan 4,29:1.

**Klasifikasi A · Draf ini saja.** Nadia mengonfirmasi temuan pada kedua penanda waktu di percakapan WhatsApp. Pada versi awal, status V-19 **GAGAL**. Pemeriksaan otomatis tidak melaporkan masalah ini.

### Pemeriksaan opsi template

Di `templates/README.md`, blok `ponsel` mendukung `chat` dengan kolom `dari`, `teks` dan `jam`, mode `potong`, `tinggi_ponsel`, `tinggi`, `rata`, `jam_status` dan `belum_dibaca`. Pengaturan posisi, ukuran ponsel, mode utuh atau parsial dan tema slide tidak mengubah warna jam maupun kedua latar pesan. `jam_status` mengatur jam di bagian atas ponsel. `tools/render.py` menempatkan nilai `jam` sebagai teks biasa di elemen `.meta` setiap pesan. Warna elemen itu dikunci dalam `templates/slide.css` baris 137, sedangkan latar kedua pesan ditetapkan di baris 132–133.

### Uji kontras dan keputusan

Rasio dihitung dari luminans relatif sRGB dengan rumus (L terang + 0,05) / (L gelap + 0,05). Ambang V-19 sebesar 4,5:1.

| Latar pesan | Saat ini `#7a7a7a` | Usulan `#656565` |
|---|---:|---:|
| Pengguna `#D9FDD3` | 3,87:1 · gagal | 5,26:1 · lulus |
| Memoris `#FFFFFF` | 4,29:1 · gagal | 5,83:1 · lulus |

**Perubahan dalam draf** hanya berupa catatan revisi ini. Tidak tersedia pengaturan warna jam melalui `slides.json`. Kedua jam dipertahankan utuh sesuai A-08 dan A-10. Template dan keluaran render tidak diubah.

**Tindakan terpisah yang disarankan** bila perubahan template disetujui adalah mengganti warna `.gelembung .meta` menjadi `#656565`, lalu merender ulang contoh Doorway dan draf, menjalankan lint dan meminta QA memeriksa ulang seluruh paket. Angka usulan di atas merupakan hasil perhitungan warna. Usulan belum diterapkan.
