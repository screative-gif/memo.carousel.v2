# Riset: sumber, klaim, dan topik

Agen `riset` memegang semua aturan ini. Copywriter dan QA memakainya untuk mengecek.

## Sumber
- **R-01 WAJIB [lint]** Hierarki sumber untuk klaim. Isi `jenis_sumber` di `klaim.json` dengan salah satu nilai ini:
  1. `meta-analisis` (meta-analisis atau tinjauan sistematis)
  2. `paper` (paper peer-review)
  3. `lembaga` (laporan lembaga riset, pemerintah, organisasi resmi)
  4. `media` (media berita atau sains terkurasi di `cek-otomatis.json` → `media_kurasi`): boleh menjadi sumber utama untuk klaim **trivia** (`"jenis": "trivia"`: fakta unik, sejarah, kebiasaan, fenomena, hal yang jarang orang tahu). Untuk klaim ilmiah (`"jenis": "fakta"`), media hanya pendukung.
  5. `produk` (memoris.id atau `brand/produk.md`), hanya untuk klaim fitur Memoris

  Blog, konten AI, forum, dan media sosial tidak boleh jadi sumber klaim.
- **R-02 WAJIB [lint]** Klaim penelitian harus dicek ke paper aslinya: buka abstrak atau teks lengkap, lalu catat `url` (DOI bila ada), `diakses` (tanggal), dan `kutipan` singkat dari paper. Artikel media yang meringkas paper boleh dicatat sebagai `pendukung`, tapi tidak boleh menggantikan paper. `dibuka: true` hanya diisi bila halamannya benar-benar dibuka di sesi ini.
- **R-12 Arahan** Konten tidak harus berbasis penelitian. Fakta unik, trivia, atau hal yang jarang diketahui orang boleh menjadi inti carousel, asal sumbernya penelitian, berita, atau artikel dari media terkurasi, dan sudah dicek ke sumber kedua bila memungkinkan.
- **R-03 WAJIB [lint]** Cek replikasi dan kritik: cari studi lanjutan, replikasi gagal, atau meta-analisis tentang temuan yang sama, lalu tulis hasilnya di `replikasi` (tidak boleh kosong). Bila ada replikasi gagal, kalimat di slide wajib memakai bahasa hati-hati ("bisa", "dalam satu studi", "pada kondisi tertentu").
- **R-04 WAJIB** Jangan melebih-lebihkan hasil studi. Isi `batas`: siapa pesertanya (misalnya mahasiswa, jumlah peserta), di mana dilakukan (lab, VR, lapangan), dan apa yang *tidak* dibuktikan. Kalimat di slide tidak boleh lebih kuat dari `batas` (korelasi bukan sebab-akibat, satu studi bukan "terbukti", hasil lab bukan "semua orang").
- **R-05 WAJIB** Angka, persentase, dan kutipan di slide harus sama persis dengan sumbernya. Tidak boleh dibulatkan sampai maknanya berubah, dan tidak boleh mengarang angka (C-04).

## Klaim yang bisa dilacak
- **R-06 WAJIB [lint]** Setiap klaim punya ID (`K1`, `K2`, …) di `klaim.json` folder run, dengan `status`: `terverifikasi` atau `belum`. Hanya klaim `terverifikasi` yang boleh dipakai di slide.
- **R-07 WAJIB [lint]** Slide yang memuat fakta, angka, atau temuan riset mencantumkan ID klaimnya di field `"klaim"` pada slides.json, dan footer sumbernya (C-08) memuat nama penulis dan tahun dari klaim itu. Slide bersumber tanpa klaim, atau slide berklaim tanpa footer sumber (kecuali klaim `produk`), akan gagal lint.

## Fakta produk
- **R-08 WAJIB [lint: peringatan]** Klaim fitur Memoris hanya boleh diambil dari `brand/produk.md`. Bila `terakhir_dicek` di file itu lebih dari 30 hari lalu, atau fitur yang dibutuhkan belum tercatat, agen riset mengecek memoris.id lalu memperbarui `produk.md` dalam commit terpisah. Bila isi situs bertentangan dengan aturan brand (misalnya P-04), jangan ubah aturannya: catat di `produk.md` dan tanyakan ke manusia.

## Topik
- **R-09 WAJIB [lint: tools/cek_topik.py]** `topics.json` mingguan dibuat oleh agen riset. Setiap topik wajib punya `title`, `weight`, `source` (penulis, tahun, judul singkat), `source_url` sumber primer yang sudah dibuka, dan `rationale` yang menjelaskan skor sesuai rumus di `workflow/mingguan.md`.
- **R-10 WAJIB [lint]** Topik dan sumber utama tidak boleh mengulang isi `runs/riwayat-topik.json` dalam 8 minggu terakhir, kecuali dengan sudut bahasan baru yang jelas ditulis di `rationale`. Setelah carousel terbit atau disetujui, jalankan `python3 tools/riwayat.py tambah <folder-run>`.

## Bila tidak bisa memverifikasi
- **R-11 WAJIB** Bila sesi tidak punya akses web, atau sumber tidak bisa dibuka (paywall, link mati), jangan mengandalkan ingatan. Tandai klaimnya `belum`, isi `catatan`, tulis `TERTAHAN` di `riset.md`, dan laporkan ke orkestrator. Topik boleh diganti dengan topik yang sumbernya bisa dibuka.
