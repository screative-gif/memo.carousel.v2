# Revisi draf · Prioritas proyek berubah

## Slide 6 · V-19 · Nadia (designer)

**Masukan Sari (QA)**

> Konfirmasi V-19 slide 6 gagal, warna jam terkunci #7a7a7a pada dua latar hanya 3,87:1 dan 4,29:1.

**Klasifikasi A · Draf ini saja.** Nadia mengonfirmasi temuan pada kedua penanda waktu di percakapan WhatsApp. Status V-19 tetap **GAGAL**. Pemeriksaan otomatis tidak melaporkan masalah ini.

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
