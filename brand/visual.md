# Visual: layout, tipografi, warna

Token angka ada di `templates/slide.css`. Blok layout yang tersedia ada di `templates/README.md`.

## Kanvas dan ekspor
- **V-15 WAJIB [lint]** JPEG RGB sRGB 1080 × 1350, bernama `01.jpg`, `02.jpg`, … berurutan. 2–10 slide. Selalu hasil `tools/render.py`, bukan ekspor manual.
- **V-01 WAJIB [lint]** Zona aman: semua konten (teks, ilustrasi terlihat, ponsel, sumber) minimal 80 px dari tepi kiri, kanan, bawah, dan di bawah garis header. Pengecualian: ilustrasi bertanda `close_up` (pose close-up/mengintip), latar dan properti sekunder sampul (S-05), dan bagian bawah HP parsial di CTA (A-08).
- **V-10 WAJIB [lint]** Tidak ada teks yang luber, terpotong, atau keluar dari kartu, sorotan, atau area isi.

## Latar dan header
- **V-02 WAJIB** Semua latar putih memakai tekstur kertas kusut putih yang halus (`aset/tekstur/kertas.png`). Tema yang tersedia: `terang` (kertas putih), `lavender` (kertas lavender), `gelap` (gradasi ungu gelap).
- **V-03 WAJIB** Header di setiap slide: logo resmi kiri atas, label `memoris.id` putih dalam kapsul ungu kanan atas, garis abu tipis di bawahnya. Template mengaturnya otomatis.
- **V-16** (digabung ke V-23)
- **V-27 Arahan** Slide puncak harus terasa "wow": pengantar singkat di atas, judul puncak sangat besar dan dekoratif di tengah, penjelasan di bawah, dengan ruang lega di antaranya (pola "Puncak" di templates/README.md).
- **V-23 WAJIB [lint]** Default semua slide memakai kertas putih (tema `terang`) atau `lavender`. Tema `gelap` (gradasi ungu) **maksimal 1 slide per carousel**, hanya untuk puncak informasi atau sorotan utama (misalnya nama fenomena, temuan kunci), dan slide itu ditandai `"puncak": true`. Sampul dan CTA tidak gelap kecuali memang slide puncaknya.
- **V-17 WAJIB** Tanpa footer nomor hari atau nomor slide.

## Tipografi dan warna
- **V-05 WAJIB [lint: font termuat]** Judul: Poppins Bold, hitam (putih di tema gelap), rapat. Deskripsi: Inter dengan spasi huruf 0,005em.
- **V-04 Arahan** Bila sesuai konteks, sorot frasa kunci dengan blok ungu #AA42F9 dan huruf putih (`==frasa==`).
- **V-21 WAJIB** Semua label sorotan kata, di slide mana pun, berbentuk persegi panjang bersudut siku-siku. **Tidak boleh membulat** (template: `border-radius: 0`). Yang membulat hanya kapsul memoris.id di header.
- **V-06 Arahan [lint]** Aksen Playfair Display Italic (`_frasa_`) seperlunya, maksimal satu frasa per slide. Font dekoratif (tulisan tangan Caveat Brush, `"dekoratif": true`, warna biru/ungu/hitam; lime/putih di latar gelap) boleh untuk judul **sampul** dan judul **slide puncak** (V-23), juga untuk sorotan khusus seperti MemoDeals. Slide isi lain tetap Poppins Bold.
- **V-25 WAJIB [lint]** Judul tidak boleh menyisakan satu kata pendek (≤ 7 huruf) sendirian di satu baris karena terpotong otomatis. Satu kalimat pendek ditulis dalam satu baris: pisahkan kalimat dengan `\n`, dan kecilkan ukuran judul bila perlu. Renderer otomatis mengecilkan judul sampai 20% untuk menghilangkan kata yatim; bila masih ada, lint gagal. Satu kata panjang di baris sendiri karena `\n` disengaja boleh.
- **V-26 WAJIB [lint]** Ukuran minimal: teks deskripsi 38 px (default 40), isi daftar 38 px, teks chat di mockup 28 px (default 30). Jangan mengecilkan teks agar muat; ringkas kalimatnya.
- **V-19 WAJIB** Kontras teks terhadap latar minimal 4,5:1 (QA cek mata; token warna template sudah memenuhi).

## Ilustrasi dan ruang
- **V-11 WAJIB** Dilarang coretan seru: tanda seru (termasuk "!!"), garis pendek menyebar, atau tiga guratan di dekat objek atau maskot, dalam warna apa pun. Berlaku untuk ilustrasi yang digenerate maupun dekorasi. QA wajib menolak.
- **V-22 Arahan** Aksen dekoratif selain coretan seru dan garis boleh dipakai bila mendukung cerita, misalnya not balok untuk musik, ikon kecil, atau objek bertema, selama tidak menutup teks atau wajah.
- **V-07 WAJIB [lint]** Satu file ilustrasi tidak boleh muncul dua kali dalam satu carousel.
- **V-12 Arahan** Variasikan posisi pesan utama (atas, tengah, akhir) dan maskot (kiri, kanan, atas, bawah) antar slide dan antar carousel, tanpa menutup teks. Variasikan gaya judul (sorotan, aksen, ukuran) sesuai konteks.
- **V-24 WAJIB [lint]** Variasi layout dalam satu carousel:
  - dua slide berurutan tidak boleh memakai komposisi yang sama (susunan blok, posisi ilustrasi, rata);
  - slide isi minimal 3 komposisi berbeda;
  - maksimal **1** slide isi yang hanya berisi teks; slide isi lain wajib punya elemen visual (ilustrasi, maskot, dua kartu, daftar, angka besar, atau chat);
  - ilustrasi (maskot atau objek 3D) muncul di minimal separuh slide.
  Rencanakan dulu di tabel layout (`workflow/produksi.md`) sebelum menulis slides.json. Pola yang bisa dipakai ada di `templates/README.md` bagian "Pola layout".
- **V-13 WAJIB [lint: peringatan]** Nilai ruang kosong dari konten yang terlihat. Jaga ritme margin, kelompokkan elemen terkait, besarkan ilustrasi bila ada celah. Celah vertikal kosong lebih dari 220 px harus disengaja dan dijelaskan di `qa.md`.
- **V-08 WAJIB** Diagram dua kartu: kartu sama besar, panah tepat di tengah kedua sumbu (blok `dua_kartu` menjamin ini).
- **V-14 WAJIB** Visualisasi data hanya dengan data bersumber, jenis grafik sesuai jenis data.
- **V-18 WAJIB** Jangan menggambar kode QR fiktif.
- **V-20 WAJIB** Periksa `kontak.jpg` (lebar 360 px = ukuran HP) sebagai satu set: teks terbaca, maskot dan chat jelas.
