# Maskot dan layout · Efek awal baru

## Tabel layout (V-23, V-24)
| Slide | Tema | Pola | Elemen visual | Maskot / objek |
|---|---|---|---|---|
| 1 sampul | terang | Ilustrasi atas (format kertas, judul di bawah) | maskot besar + kalender meja | s1-balik-kalender, slot x 80–1000 × y 176–816 |
| 2 situasi | lavender | Maskot mengintip (judul → teks + `tumpuk` close-up) | maskot mengintip | s2-intip-catatan, kanan bawah x 470–1080 × y 680–1350, `close_up` (melewati tepi kanan dan bawah dengan sengaja) |
| 3 bukti lapangan | terang | Teks atas, ilustrasi besar | maskot + tiga properti | s3-tiga-data, slot x 80–1000 × y 638–1200 |
| 4 puncak | gelap, `puncak` | Puncak | teks saja (satu-satunya) | – |
| 5 eksperimen | terang, rata tengah | Dua kartu (teks → dua_kartu → judul → teks) | dua kartu + panah | – |
| 6 cara | lavender | Angka / daftar (baris gambar \| angka_judul → daftar) | maskot kecil kiri, angka 3, daftar | s6-pegang-kalender, kiri atas x 80–463 × y 176–476 |
| 7 CTA | terang | CTA, HP parsial **kanan** | ponsel + maskot | s7-tunjuk-hp, kiri bawah x 80–460 × y 730–1270; bingkai HP mulai x 441 |

Ilustrasi di 5 dari 7 slide; satu slide teks saja (puncak). Slide berurutan selalu beda komposisi; slide isi memakai 5 komposisi berbeda.

**Peringatan lint yang diterima:** V-13 slide 4, dua celah 228 px di atas dan di bawah judul puncak. Disengaja: pola Puncak (V-27) memakai `dorong` untuk memberi ruang lega di sekitar judul dekoratif; selisihnya hanya 8 px dari batas 220 px. M-13 di 5 slot: memang slot untuk Codex.

**Pembanding:** 18 Des `rencana-jika-maka` (sampul kertas terang judul atas, maskot mengetik di bawah; CTA HP kanan, maskot bersandar kiri dengan jempol), 21 Des sofa rumah, 23 Des kertas lavender dua tokoh, 25 Des adegan penuh ruang rapat (CTA HP kiri). Di sini sampul **kertas terang, ilustrasi besar di atas, judul di bawah**. CTA HP kanan seperti 18 Des, jadi akting dibedakan: maskot berdiri tegak memeluk kalender kecil dan menunjuk gelembung pengingat, **tidak bersandar dan tanpa jempol**. Tema properti: kalender meja/dinding dengan kotak kosong, catatan rapat, sepatu lari. Jangan memakai sofa, pintu, map, awan pikiran, laptop rapat, atau sticky note kuning sebagai properti utama.

## Aturan untuk semua gambar (Gilang)
- Satu tokoh maskot per gambar, identitas lengkap sesuai `brand/maskot.md` (M-02, M-12): bohlam kaca biru muda mengilap, mata cokelat besar berkilau, alis cokelat tua tipis, tanpa hidung, topi baseball biru dengan lencana oval biru tua huruf **M** putih, pinggiran ungu, baling-baling biru dengan bola ungu, ulir perak, lengan/kaki/sarung tangan ungu, sneakers putih-biru beraksen ungu.
- PNG latar transparan asli (M-03), tanpa lantai atau bayangan pelat. Badan utuh kecuali slide 2 (close-up mengintip). Sisakan ruang transparan 4–6 % di tepi, kecuali tepi bawah bila tokoh harus berpijak.
- Tanpa teks, angka, huruf, logo lain, tanda seru, garis gerak, coretan seru (V-11, M-10). **Kalender tanpa angka atau nama bulan**: kotak-kotak kosong saja, kotak pertama boleh dilingkari ungu. Layar laptop berisi bentuk abstrak.
- Rasio mengikuti `aset/slot.json`; sisi terpanjang minimal 1536 px.
- Palet properti: ungu, lavender, putih, aksen biru, sedikit hijau muda. Gaya render 3D glossy sama dengan acuan.

## Slide 1 · `aset/s1-balik-kalender.png` (slot 920 × 640, rasio 1,44, melebar) · sampul
- **Area tetap (S-02):** header y 48–112; gambar y 176–816; judul "Niat baru kok / nunggu 1 Januari?" y 856–1056; teks y 1096–1225. Gambar berdiri sendiri di atas judul, jadi tidak perlu area kosong untuk teks di dalam gambar. Wajah dan tangan pada kalender adalah fokus; letakkan di tengah gambar.
- **Kejadian:** maskot berdiri di atas meja kerja kecil berwarna lavender, membalik lembar kalender meja besar (model kalender lipat) ke halaman baru yang masih bersih.
- **Akting:** bersemangat dan penuh harap, seperti siap mulai dari nol. Mata berbinar menatap halaman baru, senyum lebar dengan mulut sedikit terbuka (lidah merah muda terlihat). Satu tangan memegang lembar lama yang sedang dibalik ke atas, tangan lain terkepal kecil di depan dada ("oke, mulai"). Badan condong ke kalender, satu kaki sedikit berjinjit.
- **Properti:** kalender meja lipat besar (setinggi maskot) dengan kotak-kotak kosong tanpa angka; lembar lama sedikit kusut, lembar baru bersih dengan kotak pertama dilingkari ungu. Di meja: buku catatan tertutup dan pena ungu. Tanpa tulisan di mana pun.
- **Komposisi:** maskot kiri-tengah, kalender kanan-tengah, meja melintang di bawah (maskot berpijak di meja, M-15). Badan utuh.
- **Acuan:** `pose-clipboard.png` (senyum yakin, tangan), `pose-vr.png` (takjub), `pose-pintu-bingung.png` (proporsi badan, sepatu).

## Slide 2 · `aset/s2-intip-catatan.png` (slot 610 × 670, rasio 0,91) · close-up mengintip
- **Tempat tampil:** kanan bawah x 470–1080 × y 680–1350; gambar melewati tepi kanan dan bawah kanvas dengan sengaja (`close_up`). Teks slide ada di atas (y 176–651), jadi bagian atas gambar sebaiknya kepala + baling-baling, dengan ruang transparan di atasnya.
- **Kejadian:** maskot baru saja menulis niat di catatan rapat, lalu menunda dalam hati.
- **Akting:** mengintip dari pojok kanan bawah, kepala dan bahu masuk dari kanan bawah, badan sedikit miring. Kedua tangan memeluk buku catatan rapat yang terbuka (halaman bergaris tanpa tulisan, satu baris ditandai stabilo lavender) ke dada. Mata melirik ke atas-kiri (ke arah teks slide), senyum canggung dengan satu sudut mulut naik dan alis sedikit terangkat, ekspresi "nanti aja deh". Pena terselip di balik lengan.
- **Properti:** buku catatan spiral putih-lavender, pena ungu.
- **Framing:** close-up bust; topi, lencana M, dan baling-baling harus utuh dan terlihat jelas (tidak terpotong); yang boleh terpotong hanya badan bawah di tepi kanan/bawah gambar.
- **Acuan:** `pose-bingung-hp.png` (close-up setengah badan), `pose-clipboard.png` (tangan memegang buku), `pose-hp-lonceng-wink.png` (topi, baling-baling).

## Slide 3 · `aset/s3-tiga-data.png` (slot 920 × 562, rasio 1,64, melebar)
- **Tempat tampil:** x 80–1000 × y 638–1200, di bawah teks tentang tiga data (pencarian "diet", gym kampus, kontrak target online).
- **Kejadian:** maskot seperti detektif kecil menemukan pola: tiga benda mewakili tiga data, semuanya mengarah ke "awal".
- **Akting:** penasaran lalu paham. Berdiri di tengah, satu tangan menunjuk kotak pertama kalender dinding kecil yang dilingkari, tangan lain memegang kaca pembesar. Mata melebar, alis naik, mulut "oh" kecil. Badan menghadap pembaca sedikit menoleh ke kalender.
- **Properti (kiri ke kanan):** laptop kecil terbuka dengan kolom pencarian kosong (bentuk abstrak, tanpa huruf); maskot; kalender berdiri dengan kotak kosong, kotak pertama dilingkari ungu; sepasang sepatu lari lavender di atas kotak kecil. Semua di atas permukaan meja/lantai lavender tipis supaya maskot berpijak (M-15).
- **Komposisi:** badan utuh, maskot di tengah, properti seimbang kiri-kanan, ruang transparan di atas.
- **Acuan:** `pose-clipboard.png` (menunjuk), `pose-vr.png` (takjub), `pose-pintu-bingung.png` (proporsi).

## Slide 6 · `aset/s6-pegang-kalender.png` (slot 383 × 300, rasio 1,28, sedikit melebar)
- **Tempat tampil:** kiri atas x 80–463 × y 176–476, di kiri angka "3 cara bikin awal barumu". Kecil di layar, siluet harus jelas.
- **Kejadian:** maskot siap mengajak pembaca membuat awal baru sendiri.
- **Akting:** duduk santai di atas kalender meja kecil yang tertutup (berpijak di objek, M-15), satu tangan memeluk lembar kalender kecil, tangan lain menunjuk ke kanan (ke arah angka dan daftar). Mata menatap pembaca, senyum yakin, satu alis sedikit naik. Kaki menggantung rileks.
- **Properti:** kalender meja kecil lavender tanpa angka (kotak kosong, satu kotak bercentang hijau muda).
- **Komposisi:** badan utuh, condong ke kanan.
- **Acuan:** `pose-clipboard.png` (utama), `pose-hp-lonceng-wink.png` (proporsi).

## Slide 7 · `aset/s7-tunjuk-hp.png` (slot 380 × 540, rasio 0,70, tegak) · CTA
- **Tempat tampil:** x 80–460 × y 730–1270; bingkai HP mulai x 441, gelembung chat mulai sekitar x 484. Sepatu di dasar gambar (y 1270 = dasar area isi), jadi maskot berpijak (M-15, A-14).
- **Kejadian:** pengingat jam 4 sore baru masuk; maskot bangga menunjukkan bahwa awal barunya jalan.
- **Akting:** berdiri tegak menghadap kanan, lengan kanan terentang ke kanan menunjuk ke arah gelembung pengingat terakhir (setinggi dada, ujung jari mendekati tepi kanan gambar tanpa terpotong). Lengan kiri memeluk kalender kecil ke badan. Kepala menoleh ke kanan atas, mata ke chat, senyum lebar puas. **Tidak bersandar dan tanpa jempol** (beda dari 18 Des).
- **Properti:** kalender kecil lavender tanpa angka, satu kotak bercentang hijau muda. Jangan menggambar HP; HP sudah ada di template.
- **Komposisi:** badan utuh, sepatu di dasar gambar tanpa ruang kosong di bawah kaki.
- **Acuan:** `pose-hp-lonceng-wink.png` (senyum, proporsi), `pose-clipboard.png` (menunjuk), `pose-pintu-bingung.png` (kaki, sepatu).
