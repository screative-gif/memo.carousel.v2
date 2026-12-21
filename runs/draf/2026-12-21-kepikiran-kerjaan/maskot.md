# Maskot dan layout · Weekend masih kepikiran kerjaan

## Tabel layout (V-23, V-24)
| Slide | Tema | Pola | Elemen visual | Maskot / objek |
|---|---|---|---|---|
| 1 sampul | terang + `latar` | Adegan penuh | ilustrasi ruang tengah akhir pekan, judul di dinding atas | s1-sofa-kepikiran (latar 1080 × 1350), maskot di sofa bawah-tengah |
| 2 situasi | lavender, rata tengah | Berdampingan (judul → baris teks \| gambar) | maskot + laptop | s2-tutup-laptop, kanan bawah kolom |
| 3 bukti | terang | Ilustrasi atas → angka | adegan kasur + angka 59 | s3-melek-kasur, atas penuh lebar |
| 4 puncak | gelap, `puncak` | Puncak | teks saja (satu-satunya) | – |
| 5 cara | terang | Dua kartu (judul → dua_kartu → baris teks \| gambar) | dua kartu + maskot | s5-tunjuk-kartu, kanan bawah |
| 6 CTA | terang | CTA, HP parsial **kiri** | ponsel + maskot | s6-sandar-hp, kanan bawah, bersandar ke bingkai HP |

Ilustrasi di 5 dari 6 slide, satu slide teks saja (puncak). Pembanding: draf 18 Des `rencana-jika-maka` dan `simpan-dulu` sama-sama memakai sampul kertas + maskot di meja kerja dan CTA dengan HP di kanan. Di sini sampul **adegan penuh** di rumah (sofa), HP CTA di **kiri**, maskot berganti kanan. Adegan: ruang tengah, meja kantor sore, kamar tidur malam. Jangan memakai pintu, map, atau sticky note kuning di meja seperti draf sebelumnya.

## Aturan untuk semua gambar (Gilang)
- Setiap tokoh maskot identitas lengkap sesuai `brand/maskot.md` (M-02, M-12): bohlam kaca biru muda, mata cokelat besar, topi biru dengan lencana oval biru tua huruf M putih, pinggiran ungu, baling-baling biru dengan bola ungu, ulir perak, lengan/kaki/sarung tangan ungu, sneakers putih-biru beraksen ungu. Satu tokoh per gambar.
- Tanpa teks, angka, logo lain, tanda seru, garis gerak, coretan seru (V-11, M-10). Layar laptop/ponsel dan kertas laporan diisi bentuk abstrak (blok warna, garis tanpa huruf).
- Rasio mengikuti `aset/slot.json`; sisi terpanjang minimal 1536 px (latar: 1080 × 1350 atau kelipatannya). Aset terpisah: PNG transparan asli, sisakan ruang transparan 4–6 % di tepi, badan utuh (tidak close-up).
- Palet properti: ungu, lavender, putih, aksen biru, sedikit kuning hangat untuk lampu. Gaya render 3D glossy sama dengan acuan di `brand/maskot/pose/`.
- Lampirkan 2–3 acuan per gambar (minimal satu badan utuh), lihat tiap entri.

## Slide 1 · `aset/s1-sofa-kepikiran.png` (latar adegan penuh 1080 × 1350, opaque)
- **Area judul (sudah dirender):** teks judul di x 80–1000, y 176–475 (tiga baris, rata kiri). Header di y 0–150. Bidang y 0–520 harus **tenang dan terang** (dinding krem-lavender polos, boleh sedikit bayangan lembut), tanpa jendela, rak, atau pola di belakang huruf, supaya kontras teks hitam ≥ 4,5:1 (S-03).
- **Kejadian:** Sabtu siang di ruang tengah rumah. Maskot duduk bersandar di sofa lavender dengan selimut tipis di pangkuan, semangkuk camilan di meja kecil, remote TV di tangan. Seharusnya santai, tapi pikirannya masih di kantor: di atas kepalanya (y 560–760, kanan-tengah) melayang awan pikiran putih berisi tumpukan kertas laporan dan laptop kecil (tanpa tulisan).
- **Akting:** badan rileks bersandar, tapi mata melirik ke atas ke awan pikiran, alis menyatu cemas, mulut sedikit manyun. Tangan kanan memegang remote yang terlupa (tidak menekan), tangan kiri menggaruk sisi topi.
- **Komposisi:** maskot dan sofa di bawah-tengah (wajah sekitar y 820–1000, kaki dan sepatu utuh di atas y 1270). Awan pikiran kanan atas maskot, tidak masuk area judul (mulai di bawah y 540). Sofa dan meja boleh melewati tepi kiri/kanan (S-05), tapi wajah, baling-baling, tangan, sepatu, dan awan pikiran utuh di dalam zona 80 px. Lantai kayu terang, cahaya siang hangat dari kiri.
- **Acuan:** `pose-bingung-hp.png` (ekspresi cemas, garuk kepala), `pose-pintu-bingung.png` (badan utuh, proporsi), `latar-kamar.png` (gaya ruang 3D ungu).

## Slide 2 · `aset/s2-tutup-laptop.png` (slot 409 × 560, rasio 0,73, tegak)
- **Kejadian:** Jumat sore di kantor. Maskot berdiri di samping meja, siap pulang, tas selempang ungu di bahu, menutup laptop dengan satu tangan.
- **Akting:** tangan kiri menekan layar laptop setengah tertutup, tapi kepala dan mata masih menoleh ke layar yang tinggal celah, alis naik di tengah (berat hati), bibir digigit. Badan sudah condong ke arah pulang (kanan), kepala tertinggal ke kiri ke laptop. Beda dari slide 1 (duduk santai): di sini berdiri, setengah melangkah.
- **Properti:** meja kantor pendek (cukup tepi meja), laptop lavender, dua lembar kertas laporan polos menyembul dari map tipis putih di samping laptop, tas selempang ungu, jendela tidak perlu.
- **Komposisi:** badan utuh dari baling-baling sampai sepatu, kaki berpijak di dasar gambar (M-15), meja di kiri bawah. Ditempatkan x 591–1000, y 542–1102, di kanan teks.
- **Acuan:** `pose-pintu-bingung.png` (berdiri, badan utuh), `pose-bingung-hp.png` (ragu), `pose-clipboard.png` (tangan).

## Slide 3 · `aset/s3-melek-kasur.png` (slot 920 × 440, rasio 2,09, sangat melebar)
- **Kejadian:** Minggu malam. Maskot berbaring telentang di kasur, selimut ungu sampai dada, tapi tidak bisa tidur.
- **Akting:** mata terbuka lebar menatap langit-langit, kantung mata samar, mulut garis datar, kedua tangan di atas selimut memegang ujung selimut erat. Tidak ada awan pikiran di sini (beda dari sampul): kegelisahan cukup dari mata.
- **Properti:** kasur dan bantal putih, selimut ungu, nakas kecil dengan lampu tidur kuning hangat dan ponsel tertelungkup, jam weker bundar tanpa angka. Latar transparan (tanpa dinding), boleh bayangan lembut di bawah kasur.
- **Komposisi:** kasur memanjang horizontal di tengah, kepala maskot di kiri di atas bantal (topi tetap dipakai, baling-baling utuh terlihat, M-12), nakas di kanan. Kasur berpijak di dasar gambar. Ditempatkan x 80–1000, y 176–616, di atas angka 59.
- **Acuan:** `pose-bingung-hp.png` (wajah cemas), `pose-pintu-bingung.png` (proporsi), `latar-kamar.png` (kasur, gaya kamar).

## Slide 5 · `aset/s5-tunjuk-kartu.png` (slot 367 × 509, rasio 0,72, tegak)
- **Kejadian:** maskot sudah paham, menunjukkan rencana yang benar.
- **Akting:** berdiri tegak, tangan kanan memegang satu catatan tempel lavender kosong di depan dada, tangan kiri menunjuk ke kiri atas (ke arah kartu "Rencana spesifik" di atasnya). Mata melirik ke arah tunjuknya, senyum yakin, satu alis naik. Badan sedikit menghadap kiri.
- **Properti:** catatan tempel lavender kosong (tanpa tulisan), pensil terselip di balik telinga/topi tanpa menutup lencana M.
- **Komposisi:** badan utuh, sepatu di dasar gambar (berpijak di dasar area isi, M-15). Kecil di layar, siluet jelas. Ditempatkan x 633–1000, y 691–1200; kartu kanan di atasnya (y ±330–560).
- **Acuan:** `pose-clipboard.png` (utama, menunjuk), `pose-hp-lonceng-wink.png` (proporsi, senyum).

## Slide 6 · `aset/s6-sandar-hp.png` (slot 360 × 550, rasio 0,65, tegak)
- **Kejadian:** jam 16.30 pengingat masuk; maskot ikut menyambutnya, siap menulis rencana lalu pulang dengan tenang.
- **Akting:** berdiri di lantai, badan menghadap kiri dan **bersandar ke bingkai HP** di sebelah kirinya: bahu/tangan kiri menempel di tepi kiri gambar setinggi bahu (seolah memegang bingkai HP), tangan kanan menunjuk ke kiri ke arah gelembung pengingat. Kepala sedikit miring ke kiri, mata ke kiri atas ke chat, senyum lega, satu kaki menyilang santai.
- **Properti:** tidak ada. Jangan menggambar HP; HP sudah ada di template (bingkai berakhir di x 639, gambar mulai x 640).
- **Komposisi:** badan utuh, sepatu di dasar gambar tanpa ruang kosong di bawah kaki (A-14, M-15). Tangan kiri boleh mendekati tepi kiri gambar tapi tidak terpotong. Ditempatkan x 640–1000, y 720–1270.
- **Acuan:** `pose-hp-lonceng-wink.png` (senyum, gestur), `pose-pintu-bingung.png` (kaki, sepatu, proporsi).

## Catatan lint draf
Lint `--izinkan-slot` LULUS; yang tersisa hanya PERINGATAN M-13 (5 slot belum terisi), sesuai alur dua mesin.
