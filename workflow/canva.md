# Impor dan QA Canva

Canva dipakai supaya tim bisa mengedit desain. JPEG final tetap berasal dari `tools/render.py`.

1. Gunakan konektor Canva untuk impor desain dengan teks yang bisa diedit. Titik awal: HTML per slide di `render/NN.html` (ukuran tetap 1080 × 1350).
2. Jika konversi PDF merusak layout, gunakan ZIP HTML dengan `section data-document-role="page"` berukuran tetap, gambar latar berisi ilustrasi dan lettering kompleks, serta judul cover dan teks penjelasan yang bisa diedit per baris. Sebutkan bagian yang statis saat review. Jangan memakai JPEG utuh sebagai pengganti desain editable.
3. Sesudah impor, periksa pratinjau Canva setiap halaman pada ukuran baca dan tampilan feed, berdampingan dengan JPEG final. Jumlah elemen teks saja tidak membuktikan layout aman.
4. Tolak jika posisi berubah sampai menabrak, terpotong, teks keluar dari sorotan, nomor menimpa checklist, header bertabrakan dengan CTA, baris bergeser, atau ada halaman selain 1080 × 1350. Perbaiki lalu cek ulang sebelum review Discord.
5. Cek akses tim. Jangan membuka akses publik atau memberi izin tambahan. Simpan tautan di `canva.txt`. Jangan buat tautan palsu.
6. Bila Canva diedit manual saat revisi, samakan perubahan di `slides.json` dan render ulang, supaya JPEG final dan Canva identik.
