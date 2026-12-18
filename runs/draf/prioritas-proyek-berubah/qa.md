# QA draf · Revisi dadakan. Apa yang ditunda?

Sari · 18 Desember 2026 WIB · @memorisdotid · Topik 6

**Keputusan akhir — LULUS.** Keenam slide lolos pemeriksaan ulang setelah perbaikan kapsul di `cdb14f8`. Lint mencatat 0 gagal dan 0 peringatan. Keempat PNG lolos pemeriksaan aset.

**TERTAHAN — Tidak ada.** Kedua temuan V-19 sudah selesai. Keputusan ini hanya berlaku untuk draf.

## Hasil per slide

| Slide | Hasil | Aturan dan hasil pemeriksaan | Pemilik perbaikan tersisa |
|---|---|---|---|
| 1 · Sampul | OK | S-01–S-06, C-03, V-01, V-19. Judul dua baris dan tatapan ke map kuning langsung menunjukkan pilihan yang perlu dibuat. Wajah, tangan dan dua map terlihat utuh. | — |
| 2 · Dua tenggat | OK | P-01, P-02, P-05, C-01, C-02, C-05, V-10, V-24. Jam pukul empat di antara dua map memperjelas tenggat sore. Narasi dan pertanyaan terbaca di bawah ilustrasi. | — |
| 3 · Survei | OK | C-04, C-08, R-01–R-07, V-06, V-14, V-23. Puncak informasi di tengah dengan satu aksen Playfair. Batas temuan terjaga dan sumber utuh satu baris. | — |
| 4 · Tanya tim | OK | C-01–C-03, C-05, C-06, V-10, V-24. Tokoh mengetik di kiri. Enam baris pertanyaan di kanan terpisah jelas. Pembaca diminta menunggu persetujuan tim. | — |
| 5 · Jadwal baru | OK | C-02, C-03, V-08, V-13, V-14. Dua kartu 404 × 173 px, panah tepat di tengah. Laporan dilanjutkan pagi dan dikirim siang. Jadwal merupakan contoh. | — |
| 6 · Pengingat | OK | P-03, P-04, R-08, A-01–A-12, V-19. Dua pesan singkat untuk satu pengingat pukul 9 pagi besok. Waktu dan tugas sesuai jadwal. Kedua jam chat terbaca. | — |

## Warna, komposisi dan sampul

Saya memeriksa [kontak.jpg](kontak.jpg) pada lebar 360 px per slide, membuka enam JPEG ukuran penuh satu per satu, lalu menilai kembali keseluruhan set. Judul, ekspresi dan pesan terbaca di ukuran HP (V-20).

- **V-23, termasuk V-16.** Tiga slide kertas putih (1, 4, 5), dua lavender (2, 6). Hanya slide 3 memakai gradasi gelap dengan `puncak: true`.
- **V-12, V-24.** Empat komposisi isi berbeda, berurutan dari objek di atas, tipografi terpusat, tokoh di samping kutipan hingga dua kartu. Hanya slide 3 berisi teks saja. Ilustrasi muncul di 4 dari 6 slide (1, 2, 4, 6). Tidak ada dua slide bersebelahan dengan susunan sama.
- **S-01, S-02.** Format kertas putih bertekstur dengan ilustrasi terpisah. Usulan pemenggalan di naskah sesuai uji judul tanpa gambar dan pemetaan di [maskot.md](maskot.md). Aset dua map dibuat untuk versi awal draf ini dan tetap sesuai area yang diukur ulang.
- **S-03, S-04, V-04, V-21.** Judul dapat diedit, kontras hitam terhadap bagian tergelap tekstur setidaknya 12,1:1. Tidak ada sorotan kata. Kapsul header tetap membulat.
- **S-05, S-06.** Caveat Brush hitam 128 px, judul terlihat di x 111–968 dan y 191–442. Jarak ke baling-baling sekitar 39 px. Maskot utuh di x 128–952 dan y 481–1261. Header memakai margin samping 80 px, logo ungu asli dan label memoris.id.
- **V-01–V-03, V-05, V-06, V-10, V-13, V-17, L-01–L-03.** Varian logo ungu, abu dan putih sesuai tema. Rasio logo dan posisi garis konsisten. Poppins dan Inter terbaca, tanpa luberan atau nomor slide. Ruang di atas dan bawah slide 5 memusatkan kelompok judul dan kartu. Ruang di bawah pesan slide 6 memisahkan chat dari ilustrasi sesuai A-11.

## V-19 · Verifikasi kontras

Saya menghitung rasio luminans relatif sRGB dari warna hasil render dan latar template. Ambang 4,5:1 berlaku untuk semua teks.

| Elemen | Sebelumnya | Hasil akhir |
|---|---:|---:|
| Teks putih pada kapsul ungu, slide 1, 2, 4, 5 dan 6 | 4,32:1 pada `#AA42F9` | 4,62:1 pada `#A53BF5` |
| Kapsul slide 3, putih di atas lapisan putih 16% pada gradasi | Tetap | Sekitar 5,88:1 pada ujung gradasi paling terang |
| Jam pengguna pada hijau `#D9FDD3` | 3,87:1 | 5,76:1 |
| Jam Memoris pada putih `#FFFFFF` | 4,29:1 | 6,39:1 |

Kedua jam kini memakai `#5F5F5F` dari main, menggantikan `#7A7A7A`. Teks isi, aksen, sumber, label kartu dan percakapan juga melewati ambang.

## Akting dan identitas

Saya membandingkan empat PNG berdampingan dengan lima pose acuan, lalu memeriksa akting terhadap naskah, contoh Doorway dan versi awal draf. Ada tiga kemunculan maskot tanpa figuran. Slide 2, 3 dan 5 masing-masing memuat nol tokoh.

| Slide dan aset | Identitas M-02, M-12 | Akting M-05 |
|---|---|---|
| 1 · revisi-dua-map.png | 1. Bohlam biru berkilau, mata cokelat, alis terangkat, mulut terbuka tanpa hidung. Topi biru, M putih dalam oval, tepi dan poros ungu, dua bilah biru. Ulir perak, lengan, sarung tangan dan kaki ungu, sepatu putih-biru utuh. | Ragu, kaki merenggang, menahan map lavender terbuka sambil melirik map kuning. |
| 4 · tanya-tim.png | 1. Bohlam biru berkilau, mata cokelat, alis sedikit berkerut, mulut tertutup tanpa hidung. M putih dalam oval pada topi biru, tepi dan poros ungu, dua bilah biru. Ulir perak, lengan, sarung tangan dan kaki ungu, sepatu putih-biru utuh. | Fokus ke layar, satu kaki maju. Telunjuk mengetuk layar sementara tangan lain menopang ponsel. Arahan awal menyebut ibu jari. Tindakan mengetik tetap jelas. |
| 6 · laporan-lega.png | 1. Bohlam biru berkilau, mata cokelat, alis rileks, senyum tanpa hidung. M putih dalam oval, topi biru, tepi dan poros ungu, dua bilah biru. Ulir perak terlihat, lengan, sarung tangan dan kaki ungu serta sepatu putih-biru lengkap. | Lega, kaki merapat, memeluk map lavender tertutup. Pencerminan mengarahkan mata ke chat di kiri atas. |

M-01, M-03, M-04, M-06–M-11, V-07, V-11, V-18, V-22 sesuai. Aset baru slide 2 dan 4 melengkapi pembuka dan penutup. PNG transparan utuh, tanpa pose acuan yang disalin, duplikasi file, coretan seru, QR, watermark atau teks tambahan. Aset merek berasal dari repositori pemilik. Prompt dan acuan tercatat di [aset/prompt.md](aset/prompt.md).

## Sumber, naskah dan CTA

- **K1 · Slide 3.** Saya membuka [laporan DORA 2024](https://raw.githubusercontent.com/dora-team/dora.dev/main/hugo/content/research/2024/dora-report/2024-dora-accelerate-state-of-devops-report.pdf). Kutipan di klaim.json cocok kata demi kata dengan hlm. 65. Nama DeBellis, tahun dan arah temuan tepat. Survei potong lintang mengaitkan prioritas organisasi yang sering berubah dengan produktivitas sedikit lebih rendah dan burnout lebih tinggi. Slide tidak mengklaim sebab akibat atau memakai angka survei. Hasil pengiriman perangkat lunak di hlm. 66 mengukur hal berbeda. Materi pembanding DORA 2023 dan 2025 yang ditinjau belum menunjukkan replikasi langsung. Negosiasi tenggat adalah saran editorial.
- **K2 · Slide 6 dan caption.** Saya membuka [memoris.id](https://memoris.id/) dan mencocokkan pengingat via WhatsApp dengan F-01, F-03, F-12. Kutipan “Pengingat, sekali atau berulang.” sesuai F-03 di brand/produk.md. Pengguna memilih jam sendiri. Tidak ada janji hasil atau pengubahan jadwal otomatis.
- **K3.** Daftar tugas sesuai F-09 dan situs produk. Klaim ini tidak dipakai dalam slide atau caption.
- **R-09–R-11.** Topik 6 dipilih pemilik. Riwayat delapan minggu belum dapat diverifikasi karena `runs/riwayat-topik.json` belum tersedia. Tidak ada carousel lain di folder run untuk pembanding.
- **P-01–P-07, C-01–C-14.** Tiga pembuka, alasan pilihan dan enam teks alternatif tersedia. Teks sesuai naskah dan janji sampul terjawab pada slide 4–5. Bahasa percakapan dan ejaan sesuai konteks. Caption 437 karakter tanpa spasi tepi menambah opsi mengirim total penjualan yang sudah dicek. Tanpa pengulangan yang mengganggu, testimoni, data pribadi, hashtag atau isian tersisa.
- **A-01–A-12.** Dibandingkan dengan contoh A-benar-cta-proposal.png, iPhone parsial memperlihatkan bezel, Dynamic Island, avatar asli, nama dan ikon telepon. Bagian bawah sengaja keluar kanvas sesuai A-08. A-03 hanya untuk mode utuh. Pengguna di kanan dengan dua centang biru, balasan di kiri tanpa centang. Lebar gelembung sekitar 579 dan 532 px, jarak atas 46 px dan antarpesan 26 px. Balasan natural berakhir sekitar 15 px sebelum baling-baling.

## Pemeriksaan teknis

V-15. Saya menjalankan ulang tools/render.py melalui adaptor lokal Playwright karena navigasi langsung file dibatasi, lalu tools/lint.py dan tools/cek_aset.py. Enam JPEG RGB 1080 × 1350 berurutan, kontak.jpg, enam HTML, laporan render dan lint.json identik dengan hasil Nadia berdasarkan SHA-256.

Run berhenti pada QA draf. Tidak ada pengiriman ke Discord, unggahan ke Cloudinary, ekspor Canva, publikasi Instagram, post.json atau qa.sha256.
