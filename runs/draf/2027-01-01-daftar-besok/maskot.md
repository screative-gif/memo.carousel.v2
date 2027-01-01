# Maskot dan layout · Daftar tugas besok sebelum tidur

## Tabel layout (V-23, V-24)
| Slide | Tema | Pola | Elemen visual | Maskot / objek |
|---|---|---|---|---|
| 1 sampul | lavender | Teks atas, ilustrasi besar (format kertas, judul dekoratif ungu) | maskot besar di kasur | s1-melek-kasur, slot x 80–1000 × y 633–1270, judul y 176–424, teks y 464–593 |
| 2 situasi | terang | Ilustrasi atas (gambar → teks → judul) | maskot + bantal + jam meja | s2-peluk-bantal, slot x 80–1000 × y 176–676, gambar rata **kiri** |
| 3 eksperimen | lavender, rata tengah | Dua kartu (teks → dua_kartu → judul) | dua kartu + panah | – |
| 4 puncak | gelap, `puncak` | Puncak ("15,8 / menit" dekoratif lime) | teks saja (satu-satunya) | – |
| 5 cara | terang | Angka / daftar + baris [angka_judul \| gambar] | angka 3, daftar 3 butir, maskot kecil | s5-tulis-bersila, slot x 609–1000 × y 176–436, kanan atas |
| 6 CTA | terang | CTA, HP parsial **kanan** | ponsel + maskot | s6-kantuk-sandar, x 80–460 × y 760–1270, berpijak di dasar area isi, bersandar ke bingkai kiri HP (bingkai mulai x 441, gelembung mulai x 484) |

Ilustrasi di 4 dari 6 slide; satu slide teks saja (puncak). Slide berurutan selalu beda komposisi; slide isi memakai 4 komposisi (ilustrasi atas, dua kartu, puncak, angka/daftar).

**Peringatan lint yang diterima:** M-13 di 4 slot (memang slot untuk Codex). V-10 emoji 🌙 di chat CTA: sudah dicek di kontak.jpg, tampil sebagai bulan sabit kuning, bukan kotak. M-08: slot slide 5 (391 × 260 ≈ 7,0 % kanvas) tepat di batas, disengaja sebagai pendamping kecil di samping angka 3; maskot harus mengisi slot sampai hampir ke tepi.

**Pembanding:** 18 Des kertas terang (mengetik, CTA HP kanan), 21 Des adegan penuh sofa (HP kiri), 23 Des kertas lavender dua tokoh + balon (HP kanan), 25 Des adegan penuh ruang rapat (HP kiri), 28 Des kertas terang ilustrasi atas (HP kanan, memeluk kalender), 30 Des adegan penuh dengan papan (HP kiri, memeluk map). Di sini sampul **format kertas lavender dengan judul dekoratif** dan maskot **berbaring** (pose baru, bukan berdiri/duduk di meja), slide 2 ilustrasi atas dengan maskot **di kiri**, slide 5 maskot kecil **kanan atas duduk bersila**, CTA HP kanan dengan maskot **mengantuk memeluk bantal** (tanpa jempol, tanpa menunjuk). Tema adegan: **kamar tidur malam hari**, palet ungu tua-lavender dengan cahaya lampu tidur hangat. Jangan memakai laptop, sofa, pintu, kalender, sticky note kuning, awan pikiran, map, atau papan (sudah dipakai).

## Aturan untuk semua gambar (Gilang)
- Satu tokoh maskot per gambar, identitas lengkap sesuai `brand/maskot.md` (M-02, M-12): bohlam kaca biru muda mengilap dengan pantulan putih kiri atas, mata cokelat besar berkilau, alis cokelat tua tipis, tanpa hidung, mulut kecil; topi baseball biru dengan lencana oval biru tua huruf **M** putih, pinggiran ungu, baling-baling biru dengan bola ungu; ulir perak; lengan/kaki ramping dan sarung tangan ungu (empat jari kartun); sneakers putih-biru beraksen ungu. **Topi tetap dipakai walau di kasur** (jangan diganti topi tidur). Sepatu tetap sneakers; bila kaki tertutup selimut, topi, baling-baling, tangan, dan ulir harus tetap terlihat jelas.
- PNG latar transparan (M-03), badan utuh, tidak close-up, tanpa teks, angka, logo lain, tanda seru, garis gerak, tanda "Zzz" atau huruf apa pun (V-11, M-10). Buku catatan dan layar HP diisi garis abstrak, bukan tulisan. Jam meja tanpa angka.
- Rasio mengikuti `aset/slot.json`; sisi terpanjang minimal 1536 px. Sisakan ruang transparan 3–5 % di tepi, kecuali tepi yang disebut "menempel".
- Lampirkan 2–3 acuan dari `brand/maskot/pose/` (minimal satu badan utuh) seperti tertulis per gambar.
- Palet properti: selimut dan bantal lavender/ungu muda, seprai putih, lampu tidur cahaya hangat lembut. Gaya render 3D glossy sama dengan acuan.

## Slide 1 · `aset/s1-melek-kasur.png` (slot 920 × 637, rasio 1,44, melebar)
- **Kejadian:** jam 11 malam. Maskot sudah berbaring di kasur berselimut, lampu kamar mati, hanya lampu tidur kecil di nakas menyala. Ia tidak bisa tidur karena kepalanya masih menyusun kerjaan besok.
- **Akting:** berbaring telentang, kepala di bantal (topi dan baling-baling utuh di atas bantal). Mata terbuka lebar menatap ke atas (langit-langit), alis sedikit terangkat lelah, mulut datar kecil. Satu tangan keluar dari selimut dan menghitung dengan jari (tiga jari terangkat), tangan lain tergeletak di atas selimut. Kesannya: capek tapi melek.
- **Properti:** kasur single kecil dengan selimut lavender dan bantal putih, nakas kecil ungu dengan lampu tidur bercahaya hangat, ponsel telungkup di nakas. Tanpa jendela berpemandangan, tanpa jam dinding.
- **Komposisi:** kasur memanjang horizontal mengisi lebar slot, kepala maskot di sisi **kiri**, nakas dan lampu di kanan. Judul ada di atas gambar (y 176–593), jadi bagian atas gambar tidak perlu dikosongkan. Dasar kasur menempel dasar slot (tidak melayang, M-15).
- **Acuan:** `latar-kamar.png` (gaya kamar dan palet), `pose-pintu-bingung.png` (proporsi badan, tangan), `pose-bingung-hp.png` (ekspresi lelah/cemas).

## Slide 2 · `aset/s2-peluk-bantal.png` (slot 920 × 500, rasio 1,84, sangat melebar)
- **Kejadian:** masih malam yang sama, beberapa saat kemudian. Maskot menyerah berbaring, duduk di tepi kasur.
- **Akting:** duduk di tepi kasur, kedua kaki menggantung dan sneakers menyentuh lantai. Kedua lengan memeluk bantal erat di dada. Kepala menoleh ke jam meja di sampingnya, mata melirik jam, alis berkerut ke dalam (gelisah), mulut sedikit manyun. Bahu naik tegang. Berbeda dari slide 1: sekarang tegak dan gelisah, bukan telentang.
- **Properti:** tepi kasur dengan selimut lavender yang berantakan, bantal putih yang dipeluk, nakas dengan jam meja bundar tanpa angka (jarum saja), lampu tidur yang sama.
- **Komposisi:** maskot dan tepi kasur di **kiri-tengah** (x kira-kira 10–55 % lebar gambar), nakas dan jam di kanan maskot dengan jarak dekat supaya arah lirikan terbaca. Sisa kanan boleh diisi ujung kasur. Sepatu di dasar gambar (berpijak, M-15).
- **Acuan:** `pose-bingung-hp.png` (ekspresi cemas), `pose-pintu-bingung.png` (badan utuh, sepatu), `latar-kamar.png` (palet kamar).

## Slide 5 · `aset/s5-tulis-bersila.png` (slot 391 × 260, rasio 1,50, melebar, kecil)
- **Kejadian:** maskot mempraktikkan caranya: menulis daftar besok 5 menit sebelum tidur.
- **Akting:** duduk bersila di atas bantal/kasur pendek, buku catatan kecil di pangkuan, tangan kanan memegang pensil menulis, tangan kiri menahan buku. Mata melihat ke buku, senyum kecil tenang, kelopak sedikit turun (mulai mengantuk). Bahu rileks. Berbeda dari slide 1–2: tenang dan terkendali.
- **Properti:** buku catatan lavender terbuka berisi tiga garis abstrak dengan kotak centang kosong (tanpa huruf), pensil ungu, bantal lavender sebagai alas duduk.
- **Komposisi:** tokoh di tengah slot, mengisi tinggi slot hampir penuh (kecil di layar, siluet harus jelas). Bantal menempel dasar gambar (berpijak, M-15). Badan sedikit menghadap kiri, ke arah angka 3 dan judul.
- **Acuan:** `pose-clipboard.png` (tangan memegang alat tulis, senyum), `pose-pintu-bingung.png` (proporsi).

## Slide 6 · `aset/s6-kantuk-sandar.png` (slot 380 × 510, rasio 0,75, tegak)
- **Kejadian:** daftar besok sudah terkirim dan balasan Memoris masuk. Maskot siap tidur.
- **Akting:** berdiri di lantai (sneakers di dasar gambar), badan menghadap kanan dan **bersandar ke sisi HP** di kanannya: bahu dan tangan kanan menempel di tepi kanan gambar setinggi dada, seolah bertumpu pada bingkai HP. Lengan kiri memeluk bantal kecil lavender. Mata setengah terpejam, senyum lega, kepala sedikit miring ke kanan ke arah chat. Rileks dan mengantuk, tanpa menguap lebar dan tanpa "Zzz".
- **Properti:** bantal kecil lavender. Jangan menggambar HP; HP sudah ada di template.
- **Komposisi:** badan utuh, sepatu menempel dasar gambar, tangan kanan mendekati tepi kanan gambar tapi tidak terpotong. Ditempatkan di x 80–460, y 760–1270; bingkai HP mulai x 441, gelembung chat mulai x 484, jadi tidak ada bagian tubuh yang boleh melewati x 470.
- **Acuan:** `pose-hp-lonceng-wink.png` (senyum, proporsi), `pose-pintu-bingung.png` (kaki, sepatu).
