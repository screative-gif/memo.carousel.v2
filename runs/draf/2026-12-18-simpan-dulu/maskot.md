# Maskot dan layout · Simpan dulu, kepala lega

## Tabel layout (V-23, V-24)
| Slide | Tema | Pola | Elemen visual | Maskot / objek |
|---|---|---|---|---|
| 1 sampul | terang | Teks atas, ilustrasi besar | maskot besar | s1-kepala-penuh, tengah bawah |
| 2 situasi | terang | Ilustrasi atas | maskot di meja meeting | s2-meeting-melamun, atas |
| 3 puncak | gelap, `puncak` | Puncak | teks saja (satu-satunya) | – |
| 4 kenapa | terang | Dua kartu | dua kartu + panah | – |
| 5 cara | lavender | Angka / daftar + baris | angka 3, daftar, maskot | s5-titip-catatan, kanan atas |
| 6 CTA | terang | CTA, HP parsial kanan | ponsel + maskot | s6-sandar-hp, kiri bawah, bersandar ke HP |

Ilustrasi di 4 dari 6 slide. Pembanding: draf `rencana-jika-maka` (meja kerja, laptop, sticky note) dan `examples/doorway` (pintu, kamar). Adegan di sini: **sticky note yang menumpuk di sekitar kepala** dan **ruang meeting**. Jangan mengulang adegan laptop-di-meja yang sama persis dengan draf sebelumnya.

## Aturan untuk semua gambar (Gilang)
- Satu tokoh maskot per gambar, identitas lengkap sesuai `brand/maskot.md` (M-02, M-12): topi biru dengan lencana M putih, pinggiran ungu, baling-baling biru dengan bola ungu, ulir perak, lengan/kaki/sarung tangan ungu, sepatu putih-biru.
- PNG latar transparan, badan utuh (tidak close-up), tanpa teks, angka, logo lain, tanda seru, garis gerak (V-11, M-10). Sticky note, kertas, dan layar diisi coretan abstrak, bukan tulisan.
- Tidak ada manusia sungguhan atau tokoh lain (M-10). Peserta meeting lain cukup diwakili kursi kosong atau tidak digambar.
- Rasio mengikuti `aset/slot.json`; sisi terpanjang minimal 1536 px. Sisakan ruang transparan 4–6 % di semua tepi.
- Lampirkan acuan dari `brand/maskot/pose/` seperti tertulis per gambar (hanya acuan identitas, M-11).
- Palet properti: ungu, lavender, putih, kuning lembut untuk sticky note, aksen biru. Gaya render 3D glossy sama dengan acuan.

## Slide 1 · `aset/s1-kepala-penuh.png` (slot 920 × 750, rasio 1,23, sedikit melebar)
- **Kejadian:** kepala maskot penuh hal yang takut dilupa.
- **Akting:** berdiri, kedua tangan memeluk setumpuk sticky note dan kertas yang hampir jatuh. Sekitar enam sticky note kuning dan lavender menempel di bola kaca kepalanya dan beberapa melayang di sekitar topi. Mata melirik ke atas ke tumpukan itu, alis terangkat cemas, senyum kaku menahan beban. Satu kaki sedikit menekuk menjaga keseimbangan.
- **Properti:** sticky note polos (coretan abstrak), dua lembar kertas putih, satu pulpen ungu terselip.
- **Komposisi:** maskot di tengah, badan utuh dari topi sampai sepatu. Judul sudah di atas; gambar mengisi bagian bawah slide.
- **Acuan:** `pose-pintu-bingung.png` (ekspresi bingung, proporsi badan), `pose-clipboard.png` (tangan memegang benda).

## Slide 2 · `aset/s2-meeting-melamun.png` (slot 920 × 470, rasio 1,96, sangat melebar)
- **Kejadian:** maskot sedang meeting, tapi pikirannya ke tempat lain.
- **Akting:** duduk di kursi menghadap meja meeting, dagu bertumpu di satu tangan, mata menerawang ke samping atas (tidak melihat layar presentasi). Tiga gelembung pikiran kecil berisi ikon sederhana tanpa teks melayang di atas kepala: telepon, kertas invoice, slide. Mulut datar, lesu.
- **Properti:** meja meeting lavender panjang, satu kursi kosong di seberang, layar presentasi di kanan berisi diagram batang abstrak, cangkir putih.
- **Komposisi:** maskot di kiri-tengah, layar presentasi di kanan jauh. Gambar rata kiri pada slot.
- **Acuan:** `pose-vr.png` (duduk, badan condong), `pose-pintu-bingung.png` (proporsi, ekspresi).

## Slide 5 · `aset/s5-titip-catatan.png` (slot 391 × 320, rasio 1,22, sedikit melebar)
- **Kejadian:** maskot sudah lega karena catatannya disimpan.
- **Akting:** berdiri, satu tangan memasukkan sticky note ke kotak arsip lavender kecil di sampingnya, tangan lain mengacungkan jempol ke pembaca. Mata menatap pembaca, senyum lega, kepala bersih tanpa sticky note (kontras dengan slide 1).
- **Properti:** kotak arsip lavender setinggi pinggang maskot, satu sticky note kuning.
- **Komposisi:** badan utuh, sedikit menghadap kiri. Kecil di layar (± 390 px), jadi siluet harus jelas.
- **Acuan:** `pose-clipboard.png` (utama), `pose-hp-lonceng-wink.png` (jempol).

## Slide 6 · `aset/s6-sandar-hp.png` (slot 400 × 550, rasio 0,73, tegak)
- **Kejadian:** pengingat jam 4 baru saja masuk; maskot menyambutnya dengan santai.
- **Akting:** berdiri di lantai (kaki di dasar gambar), badan menghadap kanan dan **bersandar ke sisi HP** di kanannya: tangan kanan menempel di bingkai HP setinggi bahu, tangan kiri memegang cangkir. Kepala sedikit miring ke kanan, mata melirik ke kanan atas ke arah chat, senyum lega, satu kaki menyilang santai.
- **Properti:** cangkir putih. Jangan menggambar HP; HP sudah ada di template. Tangan kanan cukup menyentuh tepi kanan gambar setinggi bahu.
- **Komposisi:** badan utuh, sepatu di dasar gambar (tanpa ruang kosong di bawah kaki, M-15), tangan kanan mendekati tepi kanan tapi tidak terpotong. Ditempatkan di x 80–480, y 720–1270; bingkai HP mulai x 441.
- **Acuan:** `pose-hp-lonceng-wink.png` (senyum), `pose-pintu-bingung.png` (kaki, sepatu, proporsi).
