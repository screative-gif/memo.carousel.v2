# CTA: slide terakhir

Acuan visual yang disetujui: `contoh/A-benar-cta-proposal.png`. Template `ponsel` di `templates/slide.css` dibuat mengikuti acuan ini.

## Isi
- **A-01 WAJIB [lint]** Slide terakhir berperan `"cta"`. Pilih satu tindakan yang menyelesaikan masalah di slide sebelumnya, tulis ajakan spesifik ke Memoris lewat WhatsApp, dan sebut memoris.id di teks (bukan hanya di header).
- **A-02 WAJIB [lint]** CTA menampilkan iPhone dengan percakapan WhatsApp Memoris.id yang terbaca dan sesuai topik: minimal satu pesan pengguna dan satu balasan Memoris, maksimal 4 gelembung. Persingkat bila sulit dibaca di pratinjau 360 px. Jangan menambah pesan pengisi.
- **A-05 WAJIB [lint]** Tanpa label "Contoh chat", "Simulasi", atau sejenisnya.
- **A-06 WAJIB** Pola fitur di bawah hanya acuan fungsi. Balasan Memoris singkat dan natural dalam teks biasa, sesuai konteks. Dilarang judul konfirmasi, daftar, kode, ikon status, cetak tebal, petunjuk edit otomatis, data pribadi, atau kesan tindakan sungguhan. Objek dan waktu konsisten dengan cerita. Fitur harus sesuai sumber produk (P-03). Simpan dialog dan adaptasinya di `naskah.md`.

## Tampilan HP (dijamin template, dicek QA)
- **A-03 WAJIB [lint]** Mode HP utuh: kolom tulis kosong dengan ikon tambah, stiker, kamera, dan mikrofon tetap di dasar layar HP, berapa pun jumlah pesan. Tidak boleh mengikuti gelembung terakhir, menutupi chat, atau keluar bingkai.
- **A-04 WAJIB [lint]** iPhone perak tampak depan dengan bezel hitam, Dynamic Island, status bar, header kontak putih dengan tombol kembali, avatar, nama **Memoris.id**, dan tombol telepon; wallpaper doodle krem. Jangan kembali ke header hijau generik. Mode utuh: ponsel minimal sekitar 560 px tinggi.
- **A-07 WAJIB [lint]** Avatar Memoris.id memakai file logo bohlam ungu asli dari pemilik, disimpan sebagai `aset/logo/avatar.png` atau `.svg`, ditempatkan apa adanya dengan skala proporsional. Dilarang menggambar ulang, memotong, memberi efek, mengganti warna, memakai ikon pengganti, atau membuat logo dengan AI. Avatar di gambar contoh hanya acuan tata letak. Bila file asli belum ada, tahan finalisasi dan minta asetnya.
- **A-08 WAJIB [lint]** Mode HP parsial (`"potong": true`), dianjurkan untuk chat pendek terutama dua pesan: hanya bagian atas iPhone di tengah bawah slide, bagian bawah HP melewati tepi bawah kanvas dengan sengaja. Kedua sisi bingkai, bagian atas, avatar, nama kontak, semua pesan, jam, dan centang harus utuh di dalam kanvas. Kolom tulis boleh di luar kanvas.
- **A-09 WAJIB [lint]** Satu gaya teks untuk kedua sisi: ukuran, jenis huruf, ketebalan, dan jarak baris sama. Jam lebih kecil. Teks panjang dibungkus atau diringkas bersama copywriter; jangan mengecilkan satu sisi.
- **A-10 WAJIB** Pesan pengguna hijau muda di kanan, selalu dengan dua centang biru di samping jam. Balasan Memoris putih di kiri tanpa centang. Teks hitam, sudut membulat, ekor gelembung. Lebar gelembung mengikuti isi; hindari dua kotak seragam selebar layar.
- **A-11 WAJIB** Pesan pertama mulai sekitar 1–1,5 tinggi baris di bawah header kontak, jarak antarpesan sekitar 0,75 tinggi baris, ruang kosong dibiarkan di bawah percakapan. Jangan memusatkan chat secara vertikal. Jangan menumpuk pesan, jam, ikon, atau maskot.
- **A-12 WAJIB [lint]** Maskot boleh bertumpu di atas HP atau di bagian layar yang kosong, tetapi tidak menutup kontak, avatar, atau percakapan (M-06). Akting maskot mengikuti `maskot.md`.
- **A-13 WAJIB** Simulasi fitur pengingat memperlihatkan alurnya utuh: pesan pengguna meminta pengingat, balasan Memoris mengonfirmasi, lalu **pesan pengingat dari Memoris pada jam yang diminta** (jam di gelembung sama dengan jam pengingat). Jadi minimal 3 gelembung.
- **A-15 WAJIB [lint]** Jam di status bar HP (`jam_status`) sama dengan atau setelah jam pesan terakhir.
- **A-14 WAJIB** Komposisi CTA padat dan rapi: HP dan maskot membentuk satu kelompok. Maskot berpijak di dasar area isi atau bersandar/menempel ke HP, bukan melayang di ruang kosong (M-15).

## Pola chat dari memoris.id
**Pengingat** · Pengguna: Ingatkan aku bayar listrik tanggal 5 · Memoris: Siap, aku akan mengingatkanmu tanggal 5. Jangan sampai terlewat ya ⚡

**Tugas** · Pengguna: Tambahin task: revisi proposal · Memoris: Sudah ditambahkan ke task kamu. Kamu bisa mulai kapan saja 👍

**Acara** · Pengguna: Buat dan invite meeting bersama Andi besok jam 10.00 WIB · Memoris: Event berhasil dibuat. Aku akan mengingatkanmu sebelum waktunya.

**Contoh adaptasi natural yang disetujui** · Pengguna: Ingetin aku jam 14.00 buat cek ongkir di baris 8 proposal. · Memoris.id: Siap, nanti jam 14.00 aku ingetin kamu cek ongkirnya, ya.

Referensi persona dari memoris.id ada di `referensi-ui/` (persona-pacar, persona-bos, persona-asisten).
