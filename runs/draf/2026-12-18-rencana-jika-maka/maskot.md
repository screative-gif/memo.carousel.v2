# Maskot dan layout · Rencana jika–maka

## Tabel layout (V-23, V-24)
| Slide | Tema | Pola | Elemen visual | Maskot / objek |
|---|---|---|---|---|
| 1 sampul | terang | Teks atas, ilustrasi besar | maskot besar | s1-janji-nanti, tengah bawah |
| 2 situasi | terang | Ilustrasi atas | maskot + ponsel | s2-fokus-notif, atas |
| 3 puncak | gelap, `puncak` | Puncak | teks saja (satu-satunya) | – |
| 4 bedanya | terang | Dua kartu | dua kartu + panah | – |
| 5 cara | lavender | Angka / daftar + baris | angka 3, daftar, maskot | s5-tunjuk-daftar, kanan atas |
| 6 CTA | terang | CTA, HP parsial kanan | ponsel + maskot | s6b-sandar-hp, kiri bawah, bersandar ke HP |

Ilustrasi di 4 dari 6 slide. Pembanding: draf `prioritas-proyek-berubah` (map lavender/kuning, sampul gelap) dan `examples/doorway` (pintu, kamar). Adegan di sini: meja kerja, laptop, sticky note, ponsel notifikasi. Jangan memakai map atau pintu.

## Aturan untuk semua gambar (Gilang)
- Satu tokoh maskot per gambar, identitas lengkap sesuai `brand/maskot.md` (M-02, M-12): topi biru dengan lencana M putih, pinggiran ungu, baling-baling biru dengan bola ungu, ulir perak, lengan/kaki/sarung tangan ungu, sepatu putih-biru.
- PNG latar transparan, badan utuh (tidak close-up), tanpa teks, angka, logo lain, tanda seru, garis gerak (V-11, M-10). Layar laptop dan ponsel diisi bentuk abstrak, bukan tulisan.
- Rasio mengikuti `aset/slot.json`; sisi terpanjang minimal 1536 px. Sisakan ruang transparan 4–6 % di semua tepi.
- Lampirkan acuan dari `brand/maskot/pose/` seperti tertulis per gambar.
- Palet properti: ungu, lavender, putih, aksen biru. Gaya render 3D glossy sama dengan acuan.

## Slide 1 · `aset/s1-janji-nanti.png` (slot 920 × 666, rasio 1,38, melebar)
- **Kejadian:** maskot duduk di meja kerja kecil, sedang mengetik di laptop. Notifikasi chat masuk di ponsel di meja.
- **Akting:** mata tetap ke layar laptop, tidak menoleh ke ponsel. Satu tangan masih di keyboard, tangan lain mengacungkan jempol santai ke arah ponsel tanpa melihat. Senyum kecil percaya diri ("siap, nanti"). Bahu rileks.
- **Properti:** laptop lavender, ponsel ungu di meja dengan layar menyala (gelembung abstrak tanpa teks), satu sticky note kuning kosong di tepi laptop, cangkir putih.
- **Komposisi:** maskot dan meja di tengah, sedikit ke kanan; ponsel di kiri depan supaya arah jempol terbaca. Judul sudah ada di atas (y 176–564), gambar berada di y 604–1270, jadi bagian atas gambar tidak perlu dikosongkan.
- **Acuan:** `pose-clipboard.png` (senyum yakin, tangan), `pose-hp-lonceng-wink.png` (jempol), `pose-pintu-bingung.png` (proporsi badan).

## Slide 2 · `aset/s2-fokus-notif.png` (slot 920 × 560, rasio 1,64, melebar)
- **Kejadian:** beberapa jam kemudian. Maskot tenggelam dalam kerjaan: laptop, tumpukan kertas, dua sticky note sudah menumpuk. Ponsel di ujung meja menyala lagi, tidak dilirik.
- **Akting:** badan condong ke laptop, kedua tangan mengetik cepat, mata menyipit fokus, alis turun serius, mulut terkatup rapat. Berbeda dari slide 1 (sekarang sibuk, bukan santai).
- **Properti:** laptop yang sama, tumpukan kertas putih polos, ponsel di sisi kanan jauh dengan layar menyala, jam meja bundar tanpa angka.
- **Komposisi:** maskot di kiri-tengah, ponsel di kanan jauh dengan jarak jelas (perasaan "terabaikan"). Gambar ditempel rata kiri pada slot.
- **Acuan:** `pose-vr.png` (badan condong, fokus), `pose-clipboard.png` (tangan), `pose-pintu-bingung.png` (proporsi).

## Slide 5 · `aset/s5-tunjuk-daftar.png` (slot 360 × 380, rasio 0,95, hampir persegi)
- **Kejadian:** maskot sudah paham caranya dan mengajak pembaca.
- **Akting:** berdiri tegak, satu tangan menunjuk ke kiri (ke arah daftar di slide), tangan lain memegang clipboard kecil dengan tiga kotak centang kosong. Mata melihat pembaca, senyum yakin, satu alis sedikit naik.
- **Properti:** clipboard lavender, tiga kotak kosong (tanpa teks), pensil terselip di topi tidak boleh menutup lencana M.
- **Komposisi:** badan utuh, sedikit menghadap kiri. Kecil di layar (± 360 px), jadi siluet harus jelas.
- **Acuan:** `pose-clipboard.png` (utama), `pose-hp-lonceng-wink.png` (proporsi).

## Slide 6 · `aset/s6b-sandar-hp.png` (slot 400 × 550, rasio 0,73, tegak) · revisi 18 Des
- **Kenapa diganti:** versi sebelumnya tampak melayang di ruang kosong (feedback pemilik, A-14, M-15).
- **Kejadian:** pengingat jam 3 baru saja masuk; maskot ikut menyambutnya.
- **Akting:** berdiri di lantai (kaki di dasar gambar), badan menghadap kanan dan **bersandar ke sisi HP** di kanannya: tangan kanan menempel di bingkai HP (setinggi bahu), tangan kiri mengacungkan jempol. Kepala sedikit miring ke kanan, mata melirik ke kanan atas ke arah chat. Senyum lega, satu kaki menyilang santai.
- **Properti:** tidak ada. Jangan menggambar HP di dalam gambar; HP sudah ada di template. Tangan kanan cukup menyentuh tepi kanan gambar setinggi bahu, seolah memegang bingkai HP.
- **Komposisi:** badan utuh, sepatu di dasar gambar (tanpa ruang kosong di bawah kaki), tangan kanan boleh mendekati tepi kanan gambar tapi tidak terpotong. Ditempatkan di x 80–480, y 720–1270; bingkai HP mulai x 441, gelembung chat mulai x 484.
- **Acuan:** `pose-hp-lonceng-wink.png` (jempol, senyum), `pose-pintu-bingung.png` (kaki, sepatu, proporsi).
