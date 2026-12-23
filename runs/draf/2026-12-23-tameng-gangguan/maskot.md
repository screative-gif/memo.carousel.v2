# Maskot dan layout · Rencana jika–maka buat gangguan

## Tabel layout (V-23, V-24)
| Slide | Tema | Pola | Elemen visual | Maskot / objek |
|---|---|---|---|---|
| 1 sampul | lavender | Teks atas, ilustrasi besar + `balon` dialog (format kertas, variasi Interaksi) | dua tokoh + balon | s1-minta-tolong, gambar x 80–1000 × y 507–1270; balon x 600–980 × y 640–769 |
| 2 situasi | terang, rata tengah | Berdampingan (judul → baris teks \| gambar) | maskot + jam dinding | s2-lirik-jam, kolom kanan x 581–1000 × y 506–1146 |
| 3 puncak | gelap, `puncak` | Puncak | teks saja (satu-satunya) | – |
| 4 cara | terang, rata tengah | Dua kartu (judul → dua_kartu → teks) | dua kartu + panah | – |
| 5 langkah | lavender | Angka / daftar + baris | angka 3, daftar, maskot | s5-pegang-tameng, kanan atas x 680–1000 × y 176–490 |
| 6 CTA | terang | CTA, HP parsial **kanan** | ponsel + maskot | s6-tunjuk-hp, kiri bawah x 80–460 × y 760–1270, berpijak di dasar, menempel ke bingkai HP (x 441) |

Ilustrasi di 4 dari 6 slide; satu slide teks saja (puncak). Komposisi berurutan selalu beda.

**Pembanding:** 18 Des `rencana-jika-maka` (sampul kertas terang satu tokoh mengetik, HP CTA kanan, maskot bersandar kiri) dan 21 Des `kepikiran-kerjaan` (sampul adegan penuh di sofa, HP CTA kiri). Di sini sampul **kertas lavender dengan dua tokoh berinteraksi dan balon dialog**, judul tiga baris. HP CTA di kanan seperti 18 Des, jadi akting maskot CTA dibedakan: berdiri tegak menunjuk layar sambil memegang cangkir, bukan bersandar dengan jempol. Adegan: meja kantor siang–sore, jam dinding, partisi meja. Jangan memakai sofa, pintu, map, atau sticky note kuning.

## Aturan untuk semua gambar (Gilang)
- Setiap tokoh maskot identitas lengkap sesuai `brand/maskot.md` (M-02, M-12): bohlam kaca biru muda mengilap, mata cokelat besar berkilau, alis cokelat tua tipis, tanpa hidung, topi baseball biru dengan lencana oval biru tua huruf **M** putih, pinggiran ungu, baling-baling biru dengan bola ungu, ulir perak, lengan/kaki/sarung tangan ungu, sneakers putih-biru beraksen ungu. **Sampul berisi dua tokoh; keduanya wajib lengkap**, termasuk topi dan baling-baling.
- PNG latar transparan asli (M-03), badan utuh (tidak close-up), tanpa teks, angka, logo lain, tanda seru, garis gerak, coretan seru (V-11, M-10). Layar laptop/ponsel dan kertas diisi bentuk abstrak. Jam dinding tanpa angka (cukup titik penanda).
- Rasio mengikuti `aset/slot.json`; sisi terpanjang minimal 1536 px. Sisakan ruang transparan 4–6 % di tepi, kecuali tepi bawah bila tokoh harus berpijak (lihat per gambar).
- Palet properti: ungu, lavender, putih, aksen biru. Gaya render 3D glossy sama dengan acuan di `brand/maskot/pose/`.
- Lampirkan 2–3 acuan per gambar (minimal satu badan utuh).

## Slide 1 · `aset/s1-minta-tolong.png` (slot 920 × 763, rasio 1,21, melebar)
- **Area judul (sudah dirender):** judul di y 176–467, di atas gambar; gambar mulai y 507, jadi bagian atas gambar tidak perlu dikosongkan untuk judul.
- **Area balon (lapisan template):** balon dialog putih "Bisa bantuin bentar, nggak?" di kanan atas gambar (dalam koordinat gambar: x 520–900, y 133–262 dari 920 × 763), ekor ke kanan bawah. **Biarkan area itu kosong/transparan**; kepala tokoh 2 tepat di bawah-kiri ekor balon (sekitar x 640–820, y 300–460 dalam gambar).
- **Kejadian:** siang di kantor. Tokoh 1 (kita) duduk di meja kerja di kiri-tengah, laptop terbuka (layar berisi blok slide abstrak), sedang serius merevisi deck. Tokoh 2 (rekan) berdiri di kanan, muncul dari samping, membawa setumpuk kertas, minta tolong.
- **Akting tokoh 1:** tangan masih di keyboard, kepala setengah menoleh ke tokoh 2, senyum sungkan yang dipaksakan, satu alis naik, mata melirik cepat ke jam dinding kecil di belakang (tanpa angka). Bahu sedikit tegang.
- **Akting tokoh 2:** badan condong ramah ke arah tokoh 1, satu tangan memeluk tumpukan kertas, tangan lain terangkat setengah melambai/memohon, senyum lebar, mata menatap tokoh 1. Ia berdiri di lantai (sepatu di dasar gambar).
- **Properti:** meja putih, kursi lavender, laptop lavender, cangkir putih, jam dinding bulat ungu tanpa angka di kiri atas gambar (x 60–200, y 40–180), tumpukan kertas putih polos di tangan tokoh 2.
- **Komposisi:** dua tokoh utuh, tidak terpotong (M-04); tokoh 1 + meja di x 40–520, tokoh 2 di x 560–900. Dasar meja dan sepatu tokoh 2 di dasar gambar.
- **Acuan:** `pose-clipboard.png` (tangan, senyum), `pose-pintu-bingung.png` (proporsi badan, alis ragu), `pose-hp-lonceng-wink.png` (gestur tangan terangkat).

## Slide 2 · `aset/s2-lirik-jam.png` (slot 419 × 640, rasio 0,65, tegak)
- **Kejadian:** jam 6 sore. Revisi belum terkirim. Maskot berdiri di samping meja kerja kecil, memeluk laptop yang tertutup setengah, menatap jam dinding.
- **Akting:** kepala menengadah ke kiri atas (ke jam dinding di sudut kiri atas gambar), mata melebar kaget, mulut terbuka kecil "o", alis naik tinggi. Satu tangan menepuk sisi topi (tanpa menutup lencana M). Badan sedikit merosot, lutut agak menekuk. Beda dari slide 1 (di sana sungkan, di sini kaget menyadari waktu habis).
- **Properti:** jam dinding bulat ungu tanpa angka (jarum menunjuk ke bawah, ke arah angka 6 tanpa angka), laptop lavender, cahaya senja oranye lembut dari kanan.
- **Komposisi:** badan utuh, sepatu di dasar gambar (berpijak, M-15), jam di kiri atas gambar. Gambar rata kanan bawah di kolom.
- **Acuan:** `pose-pintu-bingung.png` (kaget, proporsi), `pose-vr.png` (kepala menengadah).

## Slide 5 · `aset/s5-pegang-tameng.png` (slot 320 × 314, rasio 1,02, hampir persegi)
- **Kejadian:** maskot sudah siap dengan "rencana tameng".
- **Akting:** berdiri kokoh dengan kaki sedikit terbuka, satu tangan memegang tameng bundar lavender di depan dada (di tameng hanya simbol centang putih besar, tanpa huruf), tangan lain mengacungkan jempol. Mata menatap pembaca, senyum yakin, dagu sedikit terangkat.
- **Properti:** tameng bundar lavender dengan pinggiran ungu dan centang putih. Tameng tidak boleh menutupi lencana M di topi atau wajah.
- **Komposisi:** badan utuh, siluet jelas karena tampil kecil (± 320 px, pendamping kecil yang disengaja, sekitar 7 % kanvas, M-08). Sepatu di dasar gambar.
- **Acuan:** `pose-clipboard.png` (tangan memegang objek), `pose-hp-lonceng-wink.png` (jempol).

## Slide 6 · `aset/s6-tunjuk-hp.png` (slot 380 × 510, rasio 0,75, tegak)
- **Kejadian:** pengingat jam 15.30 baru masuk, revisi akhirnya terkirim tepat waktu.
- **Akting:** berdiri santai di lantai (sepatu di dasar gambar, tanpa ruang kosong di bawah kaki), badan menghadap kanan ke arah HP. Tangan kanan (yang dekat HP) menunjuk ke layar HP di kanan, ujung jari mendekati tepi kanan gambar setinggi dada. Tangan kiri memegang cangkir kopi putih. Mata melirik ke kanan atas ke arah chat, senyum lega, bahu rileks. Beda dari CTA 18 Des (bersandar + jempol).
- **Properti:** cangkir putih. **Jangan menggambar HP**; HP sudah ada di template (bingkai mulai x 441, gambar berakhir x 460, jadi ujung tangan kanan tampak menyentuh bingkai).
- **Komposisi:** badan utuh, tidak terpotong. Ditempatkan x 80–460, y 760–1270.
- **Acuan:** `pose-hp-lonceng-wink.png` (senyum, tangan), `pose-pintu-bingung.png` (kaki, sepatu, proporsi).

## Catatan lint draf
Satu-satunya peringatan adalah M-13 (empat slot belum terisi), sesuai alur dua mesin.
