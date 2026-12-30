# Maskot dan layout · Sibuk dari pagi, yang penting belum kesentuh

## Tabel layout (V-23, V-24)
| Slide | Tema | Pola | Elemen visual | Maskot / objek |
|---|---|---|---|---|
| 1 sampul | terang + `latar` | Adegan penuh, varian **judul dalam adegan** (judul di dinding + `balon` gaya `papan`) | ilustrasi meja kerja sore, maskot memegang papan kosong | s1-papan-sibuk (latar 1080 × 1350); maskot berdiri kiri-tengah x ≈ 140–470, papan template x 422–986 × y 645–962 |
| 2 situasi | terang | Ilustrasi atas (gambar → teks → judul) | maskot + laptop + map proposal | s2-isi-form, slot x 80–1000 × y 176–696 (rata kanan) |
| 3 bukti | lavender, rata tengah | Dua kartu (teks → dua_kartu → judul → teks) | dua kartu + panah | – |
| 4 puncak | gelap, `puncak` | Puncak | teks saja (satu-satunya) | – |
| 5 cara | terang | Judul + teks → baris [gambar kiri \| daftar] | maskot kecil kiri, daftar 3 | s5-timbang-map, slot x 80–425 × y 582–1082, berpijak di dasar slot |
| 6 CTA | terang | CTA, HP parsial **kiri** | ponsel + maskot | s6-peluk-proposal, kanan bawah x 640–1000 × y 720–1270, berpijak di dasar area isi, satu tangan menempel ke bingkai kanan HP (tepi HP x ≈ 638) |

Ilustrasi di 4 dari 6 slide; satu slide teks saja (puncak). Slide berurutan selalu beda komposisi; slide isi memakai 4 komposisi (ilustrasi atas, dua kartu, puncak, judul + baris gambar|daftar).

**Peringatan lint yang diterima:** M-13 di 4 slot (memang slot untuk Codex). C-04 slide 3: persentase 13,9% dan 35,3% persis dari Eksp. 2A (K2, `riset.md`). Kontras judul sampul (S-03) baru bisa diukur setelah latar terisi; Claude mengeceknya lagi saat render final.

**Pembanding:** 18 Des kertas terang (maskot mengetik, CTA HP kanan), 21 Des adegan penuh sofa (HP kiri, maskot bersandar + jempol), 23 Des kertas lavender dua tokoh + balon dialog (HP kanan), 25 Des adegan penuh ruang rapat (HP kiri, maskot memegang sticky note menunjuk), 28 Des kertas terang ilustrasi atas (HP kanan, maskot memeluk kalender menunjuk). Di sini sampul **adegan penuh dengan papan yang dipegang maskot** (varian baru), slide 2 ilustrasi atas dengan maskot **di kanan**, maskot slide 5 di **kiri bawah**, CTA HP kiri dengan maskot **memeluk map proposal tebal, tangan menempel di bingkai HP, tanpa menunjuk dan tanpa jempol**. Properti tema: form tipis, map proposal tebal ungu, laptop, tumpukan kertas kecil yang sudah beres, cangkir. Jangan memakai sofa, pintu, kalender, sticky note kuning, awan pikiran, atau jam dinding (sudah dipakai).

## Aturan untuk semua gambar (Gilang)
- Satu tokoh maskot per gambar, identitas lengkap sesuai `brand/maskot.md` (M-02, M-12): bohlam kaca biru muda mengilap dengan pantulan putih kiri atas, mata cokelat besar berkilau, alis cokelat tua tipis, tanpa hidung, mulut kecil; topi baseball biru dengan lencana oval biru tua huruf **M** putih, pinggiran ungu, baling-baling biru dengan bola ungu; ulir perak; lengan/kaki ramping dan sarung tangan ungu (empat jari kartun); sneakers putih-biru beraksen ungu.
- Tanpa teks, huruf, angka, logo lain, tanda seru, garis gerak, coretan seru (V-11, M-10). Layar laptop, form, dan halaman proposal diisi bentuk abstrak (blok warna, garis tanpa huruf). Map proposal cukup tebal dan rapi dengan klip ungu, tanpa label tulisan.
- Aset terpisah (slide 2, 5, 6): PNG latar transparan asli (M-03), tanpa lantai atau pelat bayangan, badan utuh (tidak close-up). Sisakan ruang transparan 4–6 % di tepi, kecuali tepi bawah bila tokoh harus berpijak.
- Rasio mengikuti `aset/slot.json`; sisi terpanjang minimal 1536 px (latar: 1080 × 1350 atau kelipatannya, mis. 2160 × 2700).
- Palet properti: ungu, lavender, putih, aksen biru; untuk sampul sedikit cahaya sore oranye hangat. Gaya render 3D glossy sama dengan acuan di `brand/maskot/pose/`.
- Lampirkan 2–3 acuan per gambar (minimal satu badan utuh), lihat tiap entri.

## Slide 1 · `aset/s1-papan-sibuk.png` (latar adegan penuh 1080 × 1350, opaque)
- **Area yang sudah dirender:** header y 0–150. Judul dekoratif hitam "Sibuk dari pagi," di x 80–1000, y 176–340, satu baris. Papan template (putih, bingkai ungu, teks ungu, miring −3°) di x 422–986, y 645–962.
- **Bidang tenang:** y 0–560 seluruh lebar harus dinding terang polos (krem-lavender muda, boleh gradasi cahaya sore yang lembut), tanpa jendela, rak, poster, atau pola di belakang huruf, supaya kontras judul hitam ≥ 4,5:1 (S-03).
- **Kejadian:** sore hari di meja kerja kantor. Maskot sudah "sibuk dari pagi": di meja depan (y ≈ 1000–1350, melewati tepi bawah boleh) ada tumpukan kertas kecil yang sudah beres, dua cangkir kosong, ponsel telungkup. Di ujung kanan meja (x ≈ 820–1000, y ≈ 1020–1180) map proposal tebal ungu masih tertutup rapi dengan klip, jelas belum disentuh. Laptop setengah tertutup di tengah meja.
- **Akting:** maskot berdiri di belakang/samping kiri meja (badan x ≈ 140–470, kepala dan baling-baling di y ≈ 520–700, sepatu menapak lantai di balik meja atau terlihat di bawah meja). Kedua tangan terangkat ke kanan memegang tepi kiri dan sudut kiri bawah papan kosong (genggaman di sekitar x 400–460, y 760–940), seolah mengangkat papan untuk pembaca. Bahu sedikit turun karena capek, senyum meringis kikuk, alis naik di tengah (merasa bersalah), mata melirik ke kanan bawah ke arah map proposal yang terabaikan.
- **Papan di ilustrasi:** gambar papan putih kosong berbingkai ungu tipis tepat di x 430–980, y 650–955 dengan kemiringan −3° (sudut kanan naik sedikit), supaya papan template menutupinya. Papan kosong, tanpa tulisan.
- **Perspektif dan cahaya:** sudut pandang sedikit dari atas sejajar meja, cahaya sore dari kanan atas, bayangan maskot jatuh ke kiri di dinding bawah (di bawah y 560).
- **Fokus utama di zona aman 80 px (S-05):** wajah, baling-baling, tangan, map proposal. Meja dan kertas boleh melewati tepi bawah dan kanan.
- **Acuan:** `pose-clipboard.png` (tangan memegang benda datar, senyum), `pose-bingung-hp.png` (alis ragu), `pose-pintu-bingung.png` (proporsi badan, sepatu).

## Slide 2 · `aset/s2-isi-form.png` (slot 920 × 520, rasio 1,77, melebar; rata kanan)
- **Kejadian:** jam 9 pagi. Email "form reimburse ditutup jam 5 sore" baru masuk dan maskot langsung mengisinya, padahal niatnya mengerjakan proposal.
- **Akting:** maskot duduk di kursi kerja di kanan-tengah gambar, badan condong ke laptop, kedua tangan mengetik cepat, mata terbuka lebar menatap layar, mulut terkatup tegang, alis turun serius (terburu-buru, bukan fokus tenang). Kaki menapak di lantai/kaki kursi.
- **Properti:** laptop lavender dengan layar berisi formulir abstrak (kotak-kotak isian tanpa huruf); ponsel di samping laptop dengan layar menyala (gelembung abstrak); di kiri meja, map proposal tebal ungu tertutup dengan klip, sedikit didorong menjauh, maskot membelakanginya; cangkir putih penuh. Satu meja kerja sederhana sebagai pijakan (meja dan kursi boleh tampak penuh di dalam gambar).
- **Komposisi:** maskot dan laptop di sepertiga kanan, map proposal di sepertiga kiri dengan jarak jelas (rasa "ditinggal"). Teks di bawah gambar, jadi gambar tidak perlu area kosong.
- **Acuan:** `pose-vr.png` (badan condong, tegang), `pose-bingung-hp.png` (tangan, ponsel), `pose-pintu-bingung.png` (proporsi).

## Slide 5 · `aset/s5-timbang-map.png` (slot 345 × 500, rasio 0,65, tegak; rata kiri, rata bawah)
- **Kejadian:** maskot mempraktikkan "lihat hasilnya, bukan jamnya": membandingkan dua tugas sebelum memilih.
- **Akting:** berdiri tegak menapak di dasar gambar. Tangan kiri (sisi pembaca kanan) mengangkat map proposal tebal ungu setinggi bahu, tangan kanan memegang selembar form tipis putih lebih rendah, seperti timbangan dengan dua lengan. Mata melirik ke map proposal di tangan yang lebih tinggi, satu alis naik, senyum tipis yakin ("yang ini lebih berharga"). Badan sedikit menghadap kanan ke arah daftar.
- **Properti:** map proposal tebal ungu dengan klip; form tipis putih dengan garis abstrak. Tanpa jam.
- **Komposisi:** badan utuh dengan kedua properti di dalam bingkai; tampil kecil (± 345 × 500 px), jadi siluet dan kontras ukuran map vs form harus jelas. Sepatu tepat di dasar gambar.
- **Acuan:** `pose-clipboard.png` (utama, memegang benda), `pose-hp-lonceng-wink.png` (senyum yakin), `pose-pintu-bingung.png` (kaki, sepatu).

## Slide 6 · `aset/s6-peluk-proposal.png` (slot 360 × 550, rasio 0,65, tegak)
- **Kejadian:** jam 15.00 pengingat form masuk; pagi tadi maskot sudah bisa mengerjakan proposal. Ia lega dan bangga.
- **Akting:** berdiri santai menapak di dasar gambar (y 1270 di kanvas = dasar area isi), badan menghadap kiri ke arah HP. Tangan kiri (sisi pembaca kiri) terulur dan **menempel di tepi kiri gambar setinggi dada** seolah bersandar ringan pada bingkai HP; tangan kanan memeluk map proposal tebal ungu ke dada. Kepala sedikit miring ke kiri, mata melirik ke kiri atas ke arah gelembung chat, senyum lega dengan mata agak menyipit senang. Tanpa jempol, tanpa menunjuk.
- **Properti:** map proposal tebal ungu (sama dengan slide 2 dan 5, kini terbuka sedikit dengan beberapa halaman terisi garis abstrak, menandakan sudah dikerjakan). Jangan menggambar HP; HP sudah ada di template.
- **Komposisi:** badan utuh; tangan kiri boleh mendekati tepi kiri gambar tapi tidak terpotong; sepatu di dasar gambar tanpa ruang kosong di bawah. Ditempatkan di x 640–1000, y 720–1270; bingkai HP berakhir di x ≈ 638, gelembung chat berakhir di x ≈ 560, jadi maskot tidak menutup chat (A-12).
- **Acuan:** `pose-hp-lonceng-wink.png` (senyum, kepala miring), `pose-clipboard.png` (memeluk benda), `pose-pintu-bingung.png` (proporsi, sepatu).
