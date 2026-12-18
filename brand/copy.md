# Copy: slide dan caption

## Teks slide
- **C-01 WAJIB** Di semua slide, pakai bahasa santai seperti teman yang lagi cerita dan menjelaskan.
- **C-15 WAJIB** Hindari gaya "AI": rentetan kalimat pendek yang patah-patah, frasa slogan ("Momen itu jadi tanda buat mulai."), dan kalimat yang terdengar seperti poster motivasi. Tulis kalimat utuh yang mengalir dengan kata sambung (karena, jadi, soalnya, makanya), seolah menjelaskan langsung ke teman. Contoh salah: "Momen itu jadi tanda buat mulai. Kamu nggak perlu nginget-nginget lagi." Contoh benar: "Soalnya waktu meetingnya selesai, otakmu udah otomatis inget harus ngapain, jadi nggak perlu ngandelin ingatan lagi."
- **C-02 WAJIB** Satu ide per slide. Setiap slide harus punya fungsi baru (pembuka, masalah, penjelasan, bukti, cara, ajakan).
- **C-03 WAJIB** Tulis tiga calon pembuka di `naskah.md`, lalu pilih yang janjinya benar-benar dipenuhi isi carousel. QA mencocokkan janji pembuka dengan isi.
- **C-04 WAJIB [lint: peringatan angka]** Setiap klaim terhubung ke `riset.md`. Dilarang persentase atau angka rekaan. Data ditampilkan sebagai diagram atau grafik hanya bila datanya ada di sumber.
- **C-05 Arahan** Pakai contoh konkret dari situasi kerja (P-05), bukan nasihat umum.
- **C-06 WAJIB [lint: peringatan]** Tidak ada copy redundan. Baca seluruh slide dan caption berurutan; buang pembuka, penutup, dan gagasan yang tidak membawa fungsi baru.
- **C-07 WAJIB [lint: peringatan]** Kata pengisi seperti "lho", "sih", "nah" maksimal sekali di seluruh slide + caption. Daftar kata ada di `cek-otomatis.json`.
- **C-08 WAJIB [lint]** Slide yang memakai rujukan riset wajib punya footer sumber satu baris: `Nama peneliti (dkk.), tahun, judul singkat penelitian`. Tidak boleh terpotong atau lebih dari satu baris; singkat judulnya bila perlu.
- **C-09 WAJIB [lint]** Tanpa label MemoMind atau label/hashtag serupa di slide.
- **C-13 WAJIB** Tulis deskripsi visual aksesibel (alt text) per slide di `naskah.md`.

## Caption (`caption.txt`)
- **C-10 WAJIB** Bahasa super santai seperti chat milenial dan Gen Z: kalimat pendek, slang natural, emoji secukupnya. Caption menambah konteks, tidak menyalin isi slide. Pesan dan ajakan tetap jelas. Maksimal 2.200 karakter.
- **C-11 WAJIB [lint]** Tanpa hashtag.
- **C-12 WAJIB [lint]** Jangan menutup caption dengan ajakan menyimpan slide, dan jangan ada sisa isian template.
- **C-14 Arahan** Variasikan gaya caption antar carousel (pertanyaan ke pembaca, cerita mini, pengakuan lucu). Satu ajakan yang spesifik ke Memoris lewat WhatsApp di memoris.id.
