# Maskot Memoris

## Character sheet (M-02 WAJIB)
Bandingkan setiap ilustrasi baru dengan daftar ini dan dengan gambar di `maskot/pose/`. Satu poin yang meleset = generate ulang.

| Bagian | Ciri tetap |
|---|---|
| Tubuh | Bohlam lampu kaca biru muda mengilap, transparan lembut, pantulan cahaya putih di sisi kiri atas |
| Mata | Dua mata besar cokelat dengan kilau putih, alis cokelat tua tipis, tanpa hidung |
| Mulut | Kecil, ekspresif; lidah merah muda bila terbuka |
| Topi | Topi baseball biru dengan lencana oval biru tua berhuruf **M** putih di depan, pinggiran (lidah topi dan list bawah) ungu |
| Baling-baling | Di puncak topi: bola ungu kecil dan dua bilah baling-baling biru |
| Tangan dan kaki | Lengan dan kaki ungu ramping seperti tabung, sarung tangan ungu (empat jari kartun) |
| Leher | Ulir lampu perak/logam mengilap di antara tubuh dan kaki |
| Sepatu | Sneakers putih-biru dengan aksen ungu |
| Gaya render | Ilustrasi 3D kartun glossy, pencahayaan studio lembut, warna jenuh, tanpa outline hitam tebal |

Properti boleh berubah sesuai cerita (ponsel, clipboard, kacamata, VR), tapi ciri di tabel tidak. Kacamata dan aksesori boleh ditambahkan selama tidak menggantikan topi.

## Aturan pemakaian
- **M-01 WAJIB [lint]** Minimal satu slide per carousel menampilkan maskot (`"jenis": "maskot"`). Slide tanpa maskot boleh.
- **M-12 WAJIB** Setiap maskot di setiap slide memenuhi seluruh character sheet, termasuk presenter, rekan, figuran kecil, dan karakter latar: masing-masing memakai topi biru berhuruf M putih, pinggiran ungu, dan baling-baling biru yang terlihat utuh. Contoh gagal: adegan rapat, peserta bertopi lengkap tetapi presenter berkacamata tanpa topi. Logo resmi dan avatar tetap memakai file asli (L-02, A-07).
- **M-03 WAJIB [lint]** Maskot dan objek yang ditumpuk terpisah berupa PNG dengan latar benar-benar transparan (bukan kotak-kotak putih-abu palsu). Latar adegan penuh sampul boleh opaque (S-02).
- **M-04 WAJIB [lint]** Tidak terpotong tepi file maupun tepi kanvas: baling-baling, tangan, sepatu harus utuh. Pengecualian: pose close-up atau mengintip yang disengaja (`"close_up": true`), serta latar dan properti sekunder sampul (S-05). Pose mengintip boleh bertumpuk selama ekspresi jelas.
- **M-06 WAJIB [lint]** Maskot dan ilustrasi tidak menutup teks, kontak, atau chat, kecuali disengaja dengan `"boleh_tumpuk": true` dan teks tetap terbaca.
- **M-07** Lihat V-11: tanpa coretan seru atau garis gerak di sekitar maskot.
- **M-08 Arahan [lint: peringatan]** Maskot sebagai pendamping minimal sekitar 7% luas kanvas; lebih kecil harus disengaja. Variasikan skala dari close-up besar sampai pendamping kecil.
- **M-09 WAJIB [lint]** Resolusi konten minimal 900 px di sisi terpanjang (latar adegan minimal 1080 × 1350).
- **M-10 WAJIB** Tanpa teks, logo lain, watermark, atau QR di dalam ilustrasi. Huruf yang boleh hanya **M** di topi. Tanpa foto, nama, atau karya orang nyata (misalnya foto musisi atau sampul album).
- **M-13 WAJIB [lint]** Semua slot ilustrasi (`aset/...` yang belum ada) harus terisi sebelum render final. Draf boleh memakai slot dengan `--izinkan-slot` (workflow/dua-mesin.md).
- **M-14 WAJIB [lint]** Setelah `kunci.sha256` dibuat, ilustrator hanya boleh mengubah `aset/*.png` dan `aset/prompt.md`. Teks, layout, riset, dan caption tidak boleh berubah.
- **M-15 WAJIB [lint: peringatan]** Maskot tidak boleh tampak melayang. Ia harus berpijak pada dasar area isi, duduk/berdiri di objek (meja, HP, kartu), atau berinteraksi fisik dengan elemen lain. Arahan akting di `maskot.md` run menyebut ke mana maskot bertumpu.
- **M-11 WAJIB [lint]** Gambar di `maskot/pose/` hanya acuan identitas. Dilarang memakainya langsung sebagai maskot final.

## Akting maskot per adegan (M-05 WAJIB)
Setiap kemunculan maskot adalah ilustrasi baru yang berakting sesuai kejadian di naskah.

1. **Sebelum layout**, designer membaca naskah utuh dan menulis `maskot.md` di folder run. Untuk setiap kemunculan: apa yang sedang terjadi, apa yang dirasakan maskot, ke mana matanya melihat, bagaimana tubuh dan tangannya bergerak, properti yang diperlukan, dan berapa tokoh di adegan. Pilih slide yang terbantu oleh akting maskot, minimal satu per carousel. Untuk sampul, ikuti `sampul.md`.
2. **Ilustrator** membuat setiap kemunculan dengan image generation yang memakai referensi visual dari `maskot/pose/`. Ilustrasi dipisah dari teks, logo, dan UI WhatsApp yang ditata template. Aset, prompt, dan sumber acuan disimpan di folder run supaya revisi bisa mengulang adegan secara konsisten.
3. **Bandingkan** dengan gambar acuan, slide lain, dan carousel terakhir. Gestur, arah pandang, dan mimik berubah mengikuti emosi. Membalik, memutar, memotong, mengubah ukuran, mengganti latar, atau menambah properti saja **tidak cukup** sebagai pose baru. Untuk revisi yang tidak mengubah adegan, pertahankan ilustrasi baru yang sudah disetujui.
4. Jika hasil melenceng dari karakter atau aksinya sulit dipahami, perbaiki prompt dan buat ulang. Jika alat atau aset acuan tidak tersedia, catat kendalanya dan tahan review. Jangan diam-diam menempel pose lama.

Contoh (cerita proposal yang terpotong rapat): di sampul, badan maskot sudah menghadap laptop rapat, tetapi matanya melirik lembar biaya sambil menahan pensil di udara, satu alis terangkat ragu. Di penutup, bahunya rileks, tersenyum lega sambil menutup map proposal dan menoleh ke layar rapat. Mockup WhatsApp tetap terbaca. Cerita lain butuh adegan baru.

## Referensi identitas (`maskot/pose/`)
`index.json` mencatat gambar acuan: file, deskripsi, ekspresi, close-up atau tidak. Lampirkan 2–3 di antaranya (minimal satu badan utuh) setiap generate, untuk menjaga bentuk bohlam, proporsi, warna, mata, topi M, baling-baling, sarung tangan, ulir, dan gaya render. Jangan dipakai langsung sebagai maskot final (M-11). Ilustrasi baru yang bagus boleh ditambahkan sebagai acuan setelah disetujui manusia (`workflow/revisi.md`).

## Prompt dasar generate (dipakai agen ilustrator)
Model gambar lebih konsisten dengan prompt bahasa Inggris. Isi bagian `{…}`, jangan ubah kalimat lainnya tanpa mencatat di changelog.

```
3D cartoon mascot illustration, glossy toy-like render, soft studio lighting, saturated colors.
Every Memoris character in the scene ({jumlah tokoh}: {sebut tiap tokoh dan perannya}) must match the attached
reference images exactly, and EACH of them wears the full blue cap with the white "M" badge, purple brim
and blue propeller (glasses or accessories may be added but never replace the cap). Each character is a light-blue glossy glass light bulb
with big brown eyes with white highlights, thin dark-brown eyebrows, no nose, small expressive mouth;
blue baseball cap with a dark-blue oval badge showing a white letter "M", purple cap brim and trim,
a small purple ball and two blue propeller blades on top of the cap; slim purple tube arms and legs,
purple cartoon gloves; a shiny silver screw base between the bulb and the legs; white-and-blue sneakers
with purple accents.
Scene: {apa yang terjadi}. Acting: {emosi}, eyes looking at {arah pandang}, body and hands {gestur}. Props: {properti atau "none"}.
Framing: {full body, whole character visible with generous empty margin on all sides | close-up bust}.
Background: {transparent background, no floor, no shadow plate | full-bleed 4:5 scene 1080x1350 that continues to every edge, keep {area judul} calm and empty for the title}.
No text, no logo, no watermark, no QR code, no exclamation marks, no motion lines, no action/emphasis strokes around the characters. Thematic accents that support the story (e.g. music notes) are allowed: {aksen atau "none"}.
```

Untuk sampul adegan penuh, tambahkan posisi subjek dan area tenang tiap baris judul (dari `maskot.md` run). Untuk objek/latar non-maskot (misalnya kamar mini 3D), pakai gaya render yang sama, palet ungu-lavender Memoris, dan referensi `maskot/pose/latar-kamar.png`.
