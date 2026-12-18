# Akting maskot · Prioritas proyek berubah

Dua ilustrasi PNG transparan baru. Acuan identitas untuk keduanya di `brand/maskot/pose/` mengikuti M-02, M-05 dan M-12. Setiap gambar memuat satu tokoh utuh dengan dua mata terbuka. Jaga bentuk topi, huruf M putih dalam oval biru tua, pinggiran ungu, kedua bilah biru dan poros ungu. Jaga ulir perak, sarung tangan ungu dan kedua sepatu utuh. Sisakan sekitar 4–6% ruang transparan di semua tepi. Target sisi panjang gambar 1536 px, konten tampak minimal 900 px. Tanpa lantai, bayangan di lantai, huruf di map, logo tambahan, ikon, garis gerak atau tanda seru. Semua tulisan, header dan antarmuka ponsel berasal dari template.

Belum ada carousel terdahulu di `runs/`. Pembanding `examples/doorway/` memakai sampul terang dengan maskot menggaruk kepala dan penutup dengan ponsel serta acungan jempol. Di sini sampul gelap memakai dua map sebagai pusat aksi. Di penutup, satu map yang sama dipeluk dan ekspresi beralih dari ragu ke lega.

## Slide 1 · aset/revisi-dua-map.png

Satu pekerja sedang membaca laporan dalam map lavender terbuka saat proposal di map kuning tiba. Badannya masih condong ke kiri gambar, kakinya merenggang seolah baru berhenti. Di sisi kiri gambar satu tangan menahan map lavender terbuka dengan sedikit kertas putih polos. Di kanan, tangan lain menerima map kuning tertutup yang sedikit lebih tinggi. Pandangan melirik turun ke kanan ke arah map kuning. Satu alis naik, mulut kecil sedikit terbuka karena bimbang. Kedua map berbeda warna dan bentuk, terlihat terpisah di kedua sisi tanpa menutupi mulut atau ulir. Tidak ada tangan dari luar gambar.

Badan utuh, komposisi mendekati persegi, sedikit melebar. Acuan yang perlu dilampirkan adalah `pose-pintu-bingung.png` untuk proporsi tubuh, `pose-hp-lonceng-wink.png` untuk sarung tangan dan sepatu, serta `pose-bingung-hp.png` untuk ekspresi ragu.

**Pengukuran sampul S-02** dari render judul asli tanpa gambar di `/workspace/work/draf/preview/`, kanvas 1080 × 1350. Header x 80–1000, y 48–112, garis y 136. Judul Poppins Bold 96 px rata tengah x 80–1000, baris “Revisi dadakan.” y 176–276 dan “Apa yang ditunda?” y 276–376. Biarkan bidang hingga y 416 tenang tanpa gambar. Blok ilustrasi di x 80–1000, y 416–1270. Target wajah di tengah x 365–715, y 620–875, baling-baling di bawah y 430. Tangan dan map mengisi sisi kiri x 130–405 dan kanan x 680–950 pada y 745–1025. Kedua sepatu tetap di atas y 1270. Koordinat hanya untuk penempatan oleh template.

## Slide 6 · aset/laporan-lega.png

Satu pekerja sudah mengatur pengingat. Ia memeluk map lavender yang kini tertutup rapat. Map kecil sedikit miring di kiri tubuhnya, kedua tangan memegang sisi berbeda. Ulir perak tetap terlihat. Bahunya turun, kedua kaki lebih dekat, satu tumit sedikit terangkat. Badan berputar sedikit ke kiri gambar, kedua mata menoleh ke kiri atas menuju percakapan. Ekspresi lega dengan senyum lembut, berbeda dari kebimbangan di sampul. Hanya satu map, tanpa map kuning dan tanpa ponsel dalam gambar.

Badan utuh, proporsi potret sekitar 4:5. Acuan yang perlu dilampirkan adalah `pose-hp-lonceng-wink.png` untuk proporsi, `pose-clipboard.png` untuk senyum dan tangan memegang benda, serta `pose-pintu-bingung.png` untuk kaki dan sepatu. Jangan menambahkan kacamata. Tempatkan di sisi kanan bawah dengan blok tumpuk x 610–1000, y 850–1270. Percakapan berakhir di y 846. Baling-baling, map dan sepatu harus terlihat seluruhnya. Arahkan pandangan ke kiri atas, ke pusat balasan sekitar x 480, y 800.

## Penempatan akhir setelah render

Pengukuran berikut menggantikan perkiraan posisi di atas. Semua nilai dalam piksel pada kanvas 1080 × 1350.

- **Sampul** — area terlihat x 99–981, y 426–1260. Kedua map terpisah jelas, baling-baling tidak menyentuh judul. Ukuran dan posisi judul sama dengan pengukuran S-02.
- **CTA** — ponsel parsial berukuran 810 × 1710 di x 135, y 415. Blok maskot x 720, y 810, ukuran 280 × 460. `cermin: true` mengarahkan kedua mata ke kiri atas. Area terlihat x 731–989, y 814–1263, sekitar 8% kanvas. Gelembung hijau selebar 579 berakhir di y 727. Gelembung putih selebar 532 berakhir di x 710, y 810. Keduanya bebas dari ilustrasi. Ruang kosong di bawah chat mempertahankan letak percakapan sesuai A-11 dan memberi tempat untuk maskot.
- **Tipografi** — judul slide 2 dan 4 masing-masing memakai dua blok agar bagian bawah huruf pada baris atas tidak bersentuhan dengan baris berikutnya. Kata dan tanda baca mengikuti naskah. Jeda vertikal di tepi kelompok teks slide 2, 4 dan 5 menyeimbangkan komposisi tengah. Tema gelap mempertahankan kontras teks putih pada kapsul header.
- **Pemeriksaan untuk QA** — teks dan balasan terbaca pada pratinjau 360 px. Warna jam percakapan bawaan template `#7a7a7a` memiliki rasio 3,87:1 di atas hijau dan 4,29:1 di atas putih. Keduanya di bawah ambang V-19 dan tidak dapat disesuaikan lewat `slides.json`. Template tetap utuh.
