# Sampul (slide pertama)

Tentukan dulu apa yang harus langsung dipahami pembaca dari gambar dan apa yang ditambahkan judul. Bandingkan dengan sampul carousel terakhir supaya posisi karakter dan judul tidak selalu sama. Referensi adalah inspirasi; latar, properti, warna, dan sudut pandang bebas dipilih sesuai topik.

## Pilihan komposisi
- **S-01 Arahan** Sampul punya dua format. Pilih sesuai hook dan variasikan dengan sampul terakhir:
  - **Format kertas**: latar kertas bertekstur (tema terang atau lavender; gelap hanya bila sampul memang slide puncak, V-23) + judul + maskot sebagai ilustrasi terpisah (blok `gambar`/`tumpuk`).
  - **Format ilustrasi penuh**: satu ilustrasi adegan menutup seluruh kanvas 1080 × 1350, termasuk di belakang header (`"latar"` di slides.json); header, logo, kapsul, dan garis tetap di atasnya. Letak judul **menyesuaikan ilustrasi**: di dinding atau bidang tenang di atas atau di samping aksi. Perspektif, arah cahaya, dan bayangan maskot sama dengan ruangnya. Contoh: `contoh/S-01-benar-adegan-penuh-*.jpg`.

  Variasi dalam format ilustrasi penuh:
  - **Interaksi**: arah pandang dan gestur antartokoh memperlihatkan situasi. Bila dialog menjadi hook, pakai balon dialog (`"balon"`) dekat pembicara, urutan baca jelas, dan dialog tidak diulang sebagai judul.
  - **Judul dalam adegan**: sisakan ruang di papan atau benda yang dipegang maskot untuk sebagian judul; teks tetap lapisan terpisah yang bisa diedit (`"balon"` dengan `"gaya": "papan"`). Ilustrasi papan dibuat kosong.
  - **Potret sederhana**: maskot terpisah dengan latar sederhana bila satu ekspresi sudah cukup; arahkan pandangan atau gerak ke bagian judul yang penting.

## Merancang judul dan gambar bersama
- **S-02 WAJIB** Urutan kerja: copywriter memberi hook dan usulan pemenggalan baris → designer merender judul asli di kanvas 1080 × 1350 *sebelum* gambar dibuat, lalu menandai area header, judul, wajah, gestur, dan objek kunci di `maskot.md` folder run → ilustrator memasukkan posisi subjek, area tenang untuk tiap baris judul, dan aksinya ke prompt. Latar adegan penuh dibuat utuh tanpa teks atau logo; transparansi hanya untuk aset yang ditumpuk terpisah. Bila latar putih, pakai tekstur kertas.
- **S-03 WAJIB [lint: kontras + peringatan latar ramai]** Judul, dialog, dan tulisan papan adalah lapisan teks yang bisa diedit (template), tidak menyatu permanen dengan gambar. Kontras minimal 4,5:1 terhadap latar sebenarnya; tidak ada detail ramai di belakang huruf; aksi tidak tertutup judul.
- **S-04 WAJIB** Sorotan judul sampul mengikuti V-21: persegi panjang siku-siku, tidak membulat. Kapsul memoris.id tetap membulat.
- **S-06 Arahan** Judul sampul boleh memakai font dekoratif tulisan tangan (V-06, `"dekoratif": true`, biru/ungu/hitam), cocok untuk format ilustrasi penuh. Header tetap logo + kapsul memoris.id tanpa www (V-03, L-03).
- **S-05 WAJIB [lint]** Zona aman 80 px berlaku untuk header, teks, dan fokus utama. Latar dan properti sekunder boleh melewati tepi dengan sengaja. Wajah, baling-baling, gestur, dan objek kunci tidak boleh terpotong.

## QA sampul
Periksa JPEG dan pratinjau Canva berdampingan pada lebar 360 px dan tampilan feed. Hook terbaca sesuai urutan, aksi terlihat, setiap maskot lengkap identitasnya (M-12). Terima latar yang memenuhi kanvas. Tolak detail ramai di belakang huruf, karakter terpotong tepi tanpa sengaja, atau teks yang menyatu permanen dengan gambar.
