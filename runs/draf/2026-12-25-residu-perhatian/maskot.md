# Maskot dan layout · Fokus yang ketinggalan (residu perhatian)

## Tabel layout (V-23, V-24)
| Slide | Tema | Pola | Elemen visual | Maskot / objek |
|---|---|---|---|---|
| 1 sampul | terang + `latar` | Adegan penuh | ruang rapat kantor, judul di dinding kiri atas | s1-rapat-ketinggalan (latar 1080 × 1350), maskot duduk di meja rapat bawah-tengah |
| 2 situasi | lavender | Berdampingan (judul → baris teks \| gambar) | maskot di kursi rapat | s2-ditanya-blank, kolom kanan x 581–1000 × y 374–1214 |
| 3 puncak | gelap, `puncak` | Puncak | teks saja (satu-satunya) | – |
| 4 cara | terang, rata tengah | Dua kartu (judul → dua_kartu → teks) | dua kartu + panah | – |
| 5 langkah | lavender | Angka / daftar (angka_judul → baris daftar \| gambar) | angka 3, daftar, maskot | s5-tulis-catatan, kanan bawah x 600–1000 × y 456–1156 |
| 6 CTA | terang | CTA, HP parsial **kiri** | ponsel + maskot | s6-tunjuk-hp, kanan bawah x 640–1000 × y 720–1270, berpijak di dasar, menempel ke bingkai HP (tepi kanan HP x 639) |

Ilustrasi di 4 dari 6 slide; satu slide teks saja (puncak). Slide berurutan selalu beda komposisi; slide isi memakai 4 komposisi (berdampingan, puncak, dua kartu, angka/daftar).

**Pembanding:** 18 Des `rencana-jika-maka` (sampul kertas terang, maskot mengetik; HP CTA kanan, maskot bersandar kiri), 21 Des `kepikiran-kerjaan` (sampul adegan penuh di sofa rumah, awan pikiran; HP kiri, maskot bersandar kanan), 23 Des `tameng-gangguan` (sampul kertas lavender dua tokoh + balon; HP kanan, maskot menunjuk). Di sini sampul **adegan penuh di ruang rapat kantor**, tanpa awan pikiran (residu digambarkan lewat arah pandang ke laptop sendiri). HP CTA di kiri seperti 21 Des, jadi akting maskot CTA dibedakan: berdiri tegak memegang sticky note lavender dan menunjuk pesan pengingat, bukan bersandar dengan jempol. Adegan: ruang rapat, layar presentasi, laptop dengan tabel, sticky note lavender. Jangan memakai sofa, pintu, map, awan pikiran, jam dinding, atau sticky note kuning.

## Aturan untuk semua gambar (Gilang)
- Setiap tokoh maskot identitas lengkap sesuai `brand/maskot.md` (M-02, M-12): bohlam kaca biru muda mengilap, mata cokelat besar berkilau, alis cokelat tua tipis, tanpa hidung, topi baseball biru dengan lencana oval biru tua huruf **M** putih, pinggiran ungu, baling-baling biru dengan bola ungu, ulir perak, lengan/kaki/sarung tangan ungu, sneakers putih-biru beraksen ungu. **Satu tokoh per gambar** (rekan rapat tidak digambar; kursi kosong boleh).
- Aset terpisah (slide 2, 5, 6): PNG latar transparan asli (M-03), badan utuh (tidak close-up), sisakan ruang transparan 4–6 % di tepi kecuali tepi bawah bila tokoh harus berpijak.
- Tanpa teks, angka, logo lain, tanda seru, garis gerak, coretan seru (V-11, M-10). Layar laptop, layar presentasi, dan sticky note diisi bentuk abstrak (blok warna, garis, kotak tabel tanpa huruf/angka).
- Rasio mengikuti `aset/slot.json`; sisi terpanjang minimal 1536 px (latar: 1080 × 1350 atau kelipatannya).
- Palet properti: ungu, lavender, putih, aksen biru. Gaya render 3D glossy sama dengan acuan di `brand/maskot/pose/`.
- Lampirkan 2–3 acuan per gambar (minimal satu badan utuh), lihat tiap entri.

## Slide 1 · `aset/s1-rapat-ketinggalan.png` (latar adegan penuh 1080 × 1350, opaque)
- **Area judul (sudah dirender, S-02):** judul tiga baris rata kiri di x 80–1000, y 176–467 (baris 3 "ketinggalan." bersorot ungu di x 80–~640). Header y 0–150. Bidang **y 0–520 di seluruh lebar harus tenang dan terang**: dinding ruang rapat putih-lavender polos, tanpa jendela, poster, rak, atau pola di belakang huruf, supaya kontras teks hitam ≥ 4,5:1 (S-03).
- **Kejadian:** ruang rapat kantor yang terang. Meja rapat putih memanjang dari kiri-bawah ke kanan. Di dinding kanan (x 640–1000, y 560–860) layar presentasi menyala menampilkan grafik batang abstrak lavender-ungu (tanpa angka/huruf). Maskot duduk di kursi rapat ungu di tengah-bawah (wajah sekitar x 400–620, y 820–1020), badannya menghadap layar presentasi di kanan, tapi kepala dan matanya menunduk ke laptop kecilnya sendiri di meja yang layarnya menampilkan tabel setengah terisi (kotak-kotak, sebagian kosong). Buku catatan rapat di sampingnya masih kosong. Kursi kosong lain boleh tampak di tepi kiri.
- **Akting:** badan "hadir" (bahu dan lutut mengarah ke layar presentasi), kepala "belum pindah": mata menatap laptop sendiri, alis berkerut, bibir sedikit mengerucut sedang menghitung. Tangan kanan menahan pensil di udara di atas buku catatan (belum menulis), tangan kiri masih menyentuh tepi laptop seolah enggan melepas.
- **Properti:** laptop lavender kecil (tabel abstrak), buku catatan putih kosong, pensil, cangkir putih, layar presentasi dengan grafik abstrak.
- **Komposisi:** perspektif setinggi mata duduk, cahaya lembut dari kiri atas, bayangan maskot jatuh ke meja sesuai ruang. Wajah, baling-baling, tangan, dan laptop berada di y ≥ 600 dan di dalam zona aman 80 px (S-05). Meja dan kursi boleh melewati tepi bawah/kiri.
- **Acuan:** `pose-bingung-hp.png` (alis berkerut, menunduk ke layar), `pose-clipboard.png` (tangan memegang alat tulis), `latar-kamar.png` (gaya ruang 3D dan palet).

## Slide 2 · `aset/s2-ditanya-blank.png` (slot 419 × 840, rasio 0,50, tegak)
- **Kejadian:** di tengah rapat, namanya dipanggil untuk memberi pendapat. Penanya berada di luar gambar, di sebelah kiri (arah teks).
- **Akting:** duduk di kursi rapat ungu berkaki satu, badan tersentak tegak, kepala menoleh cepat ke kiri. Mata membulat kaget, senyum kaku memamerkan gigi (canggung), satu alis naik. Tangan kanan masih memegang pensil di atas buku catatan kosong di pangkuan, tangan kiri setengah terangkat seperti mau bicara tapi ragu. Berbeda dari sampul (sampul menunduk berkonsentrasi, di sini kaget menoleh).
- **Properti:** kursi rapat ungu dengan sandaran tinggi (ikut mengisi tinggi slot), buku catatan putih kosong, pensil.
- **Komposisi:** badan utuh beserta kursi; roda/kaki kursi di dasar gambar (berpijak, M-15). Tokoh mengisi 75–85 % tinggi slot. Gambar ditempel rata kanan-bawah kolom.
- **Acuan:** `pose-pintu-bingung.png` (kaget, proporsi badan), `pose-clipboard.png` (tangan memegang alat tulis).

## Slide 5 · `aset/s5-tulis-catatan.png` (slot 400 × 700, rasio 0,57, tegak)
- **Kejadian:** satu menit sebelum masuk rapat, maskot menulis catatan siap-lanjut lalu menempelkannya di laptop yang setengah ditutup.
- **Akting:** berdiri di samping laptop yang diletakkan tegak di atas tumpukan dua buku (supaya objek mengisi tinggi slot), tangan kiri menempelkan sticky note lavender ke tepi layar laptop, tangan kanan memegang pena. Kepala sedikit miring, mata ke sticky note, senyum tenang dan puas (lega, bukan cemas).
- **Properti:** laptop lavender setengah tertutup (layar condong), dua buku putih-ungu sebagai alas, sticky note lavender dengan garis-garis abstrak (tanpa huruf), pena ungu.
- **Komposisi:** badan utuh, sepatu di dasar gambar (berpijak). Laptop di kiri tokoh, sehingga tokoh agak menghadap kiri ke arah daftar.
- **Acuan:** `pose-clipboard.png` (utama, tangan dan senyum yakin), `pose-pintu-bingung.png` (proporsi, sepatu).

## Slide 6 · `aset/s6-tunjuk-hp.png` (slot 360 × 550, rasio 0,65, tegak)
- **Kejadian:** jam 13.00, pengingat masuk berisi catatan "lanjut baris 14". Maskot ikut menunjukkannya ke pembaca.
- **Akting:** berdiri di lantai (sepatu di dasar gambar), badan menghadap kiri ke arah HP. Tangan kiri menempel di bingkai HP setinggi bahu (cukup menyentuh tepi **kiri** gambar), tangan kanan mengangkat sticky note lavender kecil di dekat dada. Mata melirik ke kiri bawah ke gelembung pengingat terakhir, senyum lebar lega, alis rileks.
- **Properti:** sticky note lavender kecil (garis abstrak). Jangan menggambar HP; HP sudah ada di template (tepi kanan bingkai HP di x 639, gambar mulai x 640).
- **Komposisi:** badan utuh, tanpa ruang kosong di bawah kaki, tangan kiri mendekati tepi kiri gambar tanpa terpotong. Tidak menutup gelembung chat (gelembung berakhir di x ~600).
- **Acuan:** `pose-hp-lonceng-wink.png` (senyum, interaksi dengan HP), `pose-clipboard.png` (memegang kertas), `pose-pintu-bingung.png` (kaki, sepatu, proporsi).

## Catatan lint
- Hanya peringatan M-13 (4 slot ilustrasi belum terisi), sesuai alur dua mesin.
