# QA draf · Revisi dadakan. Apa yang ditunda?

Sari · 17 Desember 2026 WIB · @memorisdotid · Topik 6

**Keputusan akhir — TAHAN.** Lima slide lolos. Slide 6 gagal pada satu aturan wajib, V-19. Kedua jam pesan terlalu pucat. Isi, sumber dan ilustrasi lolos pemeriksaan.

## TERTAHAN

**Slide 6 · V-19 · Nadia, penanggung jawab tata letak.** Teks jam `16.10` memakai warna `#7a7a7a` berukuran 18 px di kedua gelembung. Hasil pengukuran dari warna di HTML render dan laporan tata letak, menggunakan luminans relatif sRGB, berada di bawah batas 4,5:1.

| Jam pada pesan | Latar | Kontras sekarang | Jika memakai #656565 |
|---|---|---:|---:|
| Pengguna | `#D9FDD3` | 3,87:1 | 5,26:1 |
| Memoris.id | `#FFFFFF` | 4,29:1 | 5,83:1 |

Warna diatur oleh `.gelembung .meta` di `templates/slide.css`. Pengaturan ini berlaku untuk semua carousel dan tidak tersedia di `slides.json`. Template tetap utuh. Nadia perlu mengajukan perubahan warna jam pada template bersama, lalu merender dan menjalankan lint kembali. Sari memeriksa ulang seluruh paket setelah perbaikan. Lint saat ini menguji kontras judul pada latar ilustrasi penuh dan belum mengukur jam chat.

## Hasil per slide

| Slide | Hasil | Aturan dan pemeriksaan | Pemilik perbaikan |
|---|---|---|---|
| 1 · Sampul | OK | S-01–S-05, C-03, V-01, V-19. Judul dua baris terpisah dari aksi dan terbaca berurutan di 360 px. Pengukuran awal judul tercatat di maskot.md. Baling-baling, kedua map dan wajah utuh. | — |
| 2 · Dua tenggat | OK | P-01, P-02, P-05, C-01, C-02, C-05, V-05, V-10. Permintaan revisi masuk saat pembaca mengecek laporan. “Sore ini” terbaca utuh. | — |
| 3 · Survei | OK | C-04, C-08, R-01–R-07, V-06, V-14, V-16. Satu temuan survei, satu aksen Playfair, footer satu baris utuh. Tidak menyatakan sebab akibat. | — |
| 4 · Tanya tim | OK | C-01–C-03, C-05, C-06, V-10. Pertanyaan menyebut prioritas dan usulan tenggat baru. Pembaca diminta menunggu persetujuan. | — |
| 5 · Jadwal baru | OK | C-02, V-08, V-13, V-14. Kartu sama besar dengan panah di tengah. Pagi untuk mengecek angka, siang untuk mengirim laporan. Ini ilustrasi jadwal. | — |
| 6 · Pengingat | **GAGAL** | **V-19** pada kedua jam. P-03, P-04, R-08 dan A-01–A-12 sesuai untuk mode parsial. Satu pengingat, dua pesan, waktu dan objek konsisten. | Nadia |

## Akting dan identitas

Kedua PNG baru dibandingkan berdampingan dengan lima pose acuan, lalu dengan naskah dan contoh Doorway. Tidak ada carousel terdahulu lain dalam direktori run. Dua tokoh dalam seluruh paket, masing-masing satu pada slide 1 dan 6. Slide 2–5 tanpa tokoh. Tidak ada figuran.

| Slide dan aset | Tokoh dan identitas M-02, M-12 | Akting M-05 dan penempatan |
|---|---|---|
| 1 · revisi-dua-map.png | 1. Bohlam biru berkilau, mata cokelat, alis terangkat, mulut terbuka tanpa hidung. Topi biru, M putih dalam oval, tepi dan poros ungu, dua bilah biru. Ulir perak, anggota tubuh dan sarung tangan ungu, sepatu putih-biru lengkap. | Ragu, kaki merenggang, memegang map lavender terbuka dan menoleh ke map kuning. Properti terpisah. Tangan dan sepatu utuh. |
| 6 · laporan-lega.png | 1. Bohlam biru berkilau, mata cokelat, alis rileks, senyum tanpa hidung. M putih pada topi biru bertepi ungu, poros ungu dan dua bilah biru utuh. Ulir perak terlihat, lengan, sarung tangan, kaki ungu dan sepatu putih-biru lengkap. | Lega, memeluk map lavender tertutup. Pencerminan aset baru mengarahkan mata ke kiri atas. Luas sekitar 8% kanvas. Tidak menutupi chat. |

M-01, M-03, M-04, M-06–M-11, V-07, V-11, V-18, V-22 sesuai. PNG transparan, resolusi cukup, tidak ada pose lama yang dipakai ulang, coretan seru, QR, watermark atau teks tambahan. Prompt dan acuan tercatat di aset/prompt.md. Aset merek berasal dari repositori pemilik.

## Sumber dan naskah

- **K1 · Slide 3.** Saya membuka [laporan DORA 2024](https://raw.githubusercontent.com/dora-team/dora.dev/main/hugo/content/research/2024/dora-report/2024-dora-accelerate-state-of-devops-report.pdf) dan mencocokkan kutipan di klaim.json kata demi kata dengan bagian prioritas organisasi, hlm. 65–66. DeBellis dan tahun sesuai. Arah dan besaran kualitatif temuan terjaga. Slide tidak memuat angka survei. Batas survei potong lintang, perbedaan dengan kinerja pengiriman perangkat lunak dan tidak ditemukannya replikasi langsung dalam sumber pembanding dicatat Laras. Negosiasi tenggat adalah saran editorial.
- **K2 · Slide 6 dan caption.** Saya membuka [memoris.id](https://memoris.id/) dan mencocokkan fitur pengingat lewat WhatsApp dengan F-01, F-03 dan F-12. Kutipan “Pengingat, sekali atau berulang.” cocok dengan F-03 di brand/produk.md. Jam 9 pagi merupakan pilihan dalam cerita. Tidak ada klaim efektivitas, pengubahan jadwal otomatis atau pengingat yang benar-benar dikirim.
- **K3.** F-09 sesuai dokumen produk. Klaim daftar tugas tidak dipakai dalam materi publik.
- **R-09–R-11.** Pilihan langsung topik nomor 6 sesuai brief. Sumber yang dipakai dapat dibuka. Riwayat delapan minggu tidak dapat dipastikan karena runs/riwayat-topik.json belum tersedia. Ini batas pemeriksaan riwayat, bukan temuan pengulangan. Tidak ada pencatatan publikasi untuk draf.
- **C-01–C-14, P-01–P-07.** Tiga pembuka, alasan pilihan dan enam alt text tersedia. Teks sesuai naskah dengan pemenggalan untuk tata letak. Percakapan fiktif, tanpa testimoni atau data pribadi. Bahasa akrab dan ejaan sesuai konteks. Caption 437 karakter setelah menghapus spasi tepi, menambah opsi mengirim total penjualan. Tanpa hashtag, pengulangan yang mengganggu, ajakan simpan atau isian tersisa. Hanya WhatsApp dan memoris.id.

## Pemeriksaan teknis dan visual

- Render mandiri melalui tools/render.py dengan pemuatan lokal Playwright karena navigasi file diblokir. Enam JPEG RGB 1080 × 1350 dan kontak.jpg identik menurut SHA-256 dengan hasil Nadia. **Lint LULUS, 0 gagal, 0 peringatan.** Kedua PNG lolos tools/cek_aset.py.
- Setiap JPEG diperiksa penuh dan pada kontak.jpg selebar 360 px per slide. V-01–V-06, V-10, V-12–V-17, V-20, V-21 dan L-01–L-03 diperiksa. Logo putih resmi, kapsul, garis dan margin konsisten. Tema gelap menjaga kontras header. Posisi, ukuran judul, kartu dan aksen bervariasi. Tidak ada sorotan membulat, nomor slide atau konten luber. Ruang di tepi kelompok teks slide 2–5 menjaga keseimbangan. Area kosong di bawah chat mengikuti A-11 dan memberi tempat bagi maskot.
- Dibandingkan dengan brand/contoh/A-benar-cta-proposal.png, iPhone parsial memperlihatkan bezel, Dynamic Island, avatar asli, nama dan ikon telepon. Bagian bawah keluar kanvas sesuai A-08. Pengguna di kanan dengan dua centang biru dan balasan di kiri tanpa centang. Lebar sekitar 579 dan 532 px. Jarak atas 46 px dan antarpesan 26 px. Teks pesan terbaca, jam kurang kontras.
- **Di luar lingkup draf** — Canva, Discord, Cloudinary, Instagram, post.json dan qa.sha256. Tidak ada pengiriman atau publikasi.
