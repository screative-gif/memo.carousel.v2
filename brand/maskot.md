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

Properti boleh berubah sesuai cerita (ponsel, clipboard, kacamata, VR), tapi ciri di tabel tidak.

## Aturan pemakaian
- **M-01 WAJIB [lint]** Minimal satu slide per carousel menampilkan maskot (`"jenis": "maskot"`). Slide tanpa maskot boleh.
- **M-03 WAJIB [lint]** Maskot dan objek ilustrasi berupa PNG dengan latar benar-benar transparan (bukan kotak-kotak putih-abu palsu).
- **M-04 WAJIB [lint]** Tidak terpotong tepi file maupun tepi kanvas: baling-baling, tangan, sepatu harus utuh. Pengecualian: pose close-up atau mengintip yang disengaja, ditandai `"close_up": true`; pose mengintip boleh bertumpuk selama ekspresi jelas.
- **M-05 Arahan** Pose dan ekspresi mengikuti isi slide (bingung di masalah, berpikir di penjelasan, yakin/ceria di solusi dan CTA). Variasikan skala dari close-up besar sampai pendamping kecil, dan jangan memakai pose yang sama dengan carousel sebelumnya (cek `runs/` minggu lalu).
- **M-06 WAJIB [lint]** Maskot dan ilustrasi tidak menutup teks, kecuali disengaja dengan `"boleh_tumpuk": true` dan teks tetap terbaca.
- **M-07** Lihat V-11: tanpa coretan seru atau garis gerak di sekitar maskot.
- **M-08 Arahan [lint: peringatan]** Maskot sebagai pendamping minimal sekitar 7% luas kanvas; lebih kecil harus disengaja.
- **M-09 WAJIB [lint]** Resolusi konten minimal 900 px di sisi terpanjang supaya tajam.
- **M-10 WAJIB** Tanpa teks, logo lain, watermark, atau QR di dalam ilustrasi. Huruf yang boleh hanya **M** di topi.

## Library pose (`maskot/pose/`)
`index.json` mencatat setiap pose yang sudah disetujui: file, deskripsi, ekspresi, apakah close-up, dan cocok untuk situasi apa. Pose di library boleh dipakai langsung (tidak perlu generate) dan wajib dilampirkan sebagai referensi saat generate pose baru. Pose baru hanya masuk library setelah disetujui manusia di review (lihat `workflow/revisi.md`).

## Prompt dasar generate (dipakai agen ilustrator)
Model gambar lebih konsisten dengan prompt bahasa Inggris. Isi bagian `{…}`, jangan ubah kalimat lainnya tanpa mencatat di changelog.

```
3D cartoon mascot illustration, glossy toy-like render, soft studio lighting, saturated colors.
Character (must match the attached reference images exactly): a light-blue glossy glass light bulb
with big brown eyes with white highlights, thin dark-brown eyebrows, no nose, small expressive mouth;
blue baseball cap with a dark-blue oval badge showing a white letter "M", purple cap brim and trim,
a small purple ball and two blue propeller blades on top of the cap; slim purple tube arms and legs,
purple cartoon gloves; a shiny silver screw base between the bulb and the legs; white-and-blue sneakers
with purple accents.
Pose: {pose dan aksi}. Expression: {ekspresi}. Props: {properti atau "none"}.
Framing: {full body, whole character visible with generous empty margin on all sides | close-up bust}.
Transparent background, no floor, no shadow plate, no text, no logo, no watermark, no QR code,
no motion lines, no action/emphasis strokes or sparkle marks around the character.
```

Untuk objek/latar non-maskot (misalnya kamar mini 3D), pakai gaya render yang sama, palet ungu-lavender Memoris, dan referensi `maskot/pose/latar-kamar.png`.
