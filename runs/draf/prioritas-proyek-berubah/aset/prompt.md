# Ilustrasi draf · Prioritas proyek berubah

Gilang · 17 Desember 2026 WIB. Dua generasi terpisah dengan OpenAI Image Generation, masing-masing memakai tiga acuan visual dari repositori dan opsi `transparent_background=true`. Masing-masing aset menampilkan satu tokoh baru. Tidak ada potongan dari ilustrasi acuan yang dipakai di slide. Kedua berkas PNG telah melalui `tools/cek_aset.py --rapikan` dan diperiksa ulang dengan `tools/cek_aset.py`.

## Slide 1 · revisi-dua-map.png

- **Acuan terlampir** — `brand/maskot/pose/pose-pintu-bingung.png`, `brand/maskot/pose/pose-hp-lonceng-wink.png`, `brand/maskot/pose/pose-bingung-hp.png`.
- **Percobaan** — 1. Pemeriksaan M-03, M-04 dan M-09 OK pada kedua tahap. PNG RGBA 1278 × 1191 px, area terlihat 1230 × 1163 px pada ambang alfa di atas 24.
- **Tokoh tunggal** — Bohlam biru muda berkilau dengan pantulan putih, mata cokelat terbuka dan alis gelap, mulut sedikit terbuka dengan lidah merah muda. Tanpa hidung. Topi biru dengan M putih dalam oval biru, pinggiran ungu, poros bulat ungu dan dua bilah biru utuh. Kedua lengan dan kaki ungu, sarung tangan ungu, ulir perak dan sepatu putih-biru beraksen ungu terlihat lengkap (M-02, M-12).
- **Akting** — Pekerja berhenti dengan kaki merenggang. Ia menahan map lavender terbuka di kiri gambar sambil menerima map kuning di kanan. Tatapannya beralih ke map baru, alisnya terangkat ragu. Mulut dan ulir tidak tertutup. Kedua properti polos, tanpa tangan tambahan, teks, QR, garis gerak atau tanda seru (M-05, M-10, V-11). Area judul dan header terpisah sesuai pengukuran Nadia (S-02).

### Prompt final

```text
3D cartoon mascot illustration, glossy toy-like render, soft studio lighting, saturated colors.
Every Memoris character in the scene (1: the office worker) must match the attached
reference images exactly, and EACH of them wears the full blue cap with the white "M" badge, purple brim
and blue propeller (glasses or accessories may be added but never replace the cap). Each character is a light-blue glossy glass light bulb
with big brown eyes with white highlights, thin dark-brown eyebrows, no nose, small expressive mouth;
blue baseball cap with a dark-blue oval badge showing a white letter "M", purple cap brim and trim,
a small purple ball and two blue propeller blades on top of the cap; slim purple tube arms and legs,
purple cartoon gloves; a shiny silver screw base between the bulb and the legs; white-and-blue sneakers
with purple accents.
Scene: a single office worker weighing two competing deadlines, reading a sales report when a new urgent proposal arrives. Acting: uncertain, one eyebrow raised, both eyes wide open, small worried open mouth and visible pink tongue, eyes looking at the yellow incoming folder, both brown irises directed down and to the viewer’s RIGHT, body and hands leaning slightly towards image left with feet braced apart. The hand on the LEFT of the image holds an OPEN pale lavender tabbed file folder with blank white papers peeking out. The other hand on the RIGHT of the image accepts a CLOSED sunny-yellow tabbed file folder a little higher. Keep both gloved hands visible. Arms spread apart, folders out to each side, mouth and metal screw visible. Only two hands total, no person handing it over. Props: exactly two blank office folders, one open light lavender #C1A1FF at left and one closed golden yellow at right. No phone, no doorway.
Framing: full body, whole character visible with generous empty margin on all sides.
Background: transparent background, no floor, no shadow plate.
No text, no logo, no watermark, no QR code, no exclamation marks, no motion lines, no action/emphasis strokes around the characters. Thematic accents that support the story (e.g. music notes) are allowed: none.
Square or slightly wide transparent isolated cutout. Final slide placement guide ONLY (do not generate a slide or text): art will fit x80–1000 y416–1270 on 1080×1350. The template reserves y48–136 for header, y176–276 for title line one and y276–376 for title line two. These zones are OUTSIDE your cutout, keep them completely free by supplying ONLY the mascot and two folders. Face near center, props at the sides. Maximum resolution, 1536px long side or larger. Fill 92% of long side with the subject, leave about 4% clear transparent margin all around. Preserve the character geometry and material from the examples. Exactly two slim arms with one four-fingered cartoon glove each, two legs, no other limbs, no torso, one bulb. Only permitted lettering is the single white M in the dark blue oval. True RGBA PNG. No checkerboard or border.
```

## Slide 6 · laporan-lega.png

- **Acuan terlampir** — `brand/maskot/pose/pose-hp-lonceng-wink.png`, `brand/maskot/pose/pose-clipboard.png`, `brand/maskot/pose/pose-pintu-bingung.png`.
- **Percobaan** — 1. Pemeriksaan M-03, M-04 dan M-09 OK pada kedua tahap. PNG RGBA 843 × 1402 px, area terlihat 789 × 1368 px pada ambang alfa di atas 24.
- **Tokoh tunggal** — Bohlam biru muda mengilap dengan pantulan putih, dua mata cokelat dengan kilau putih, alis gelap dan senyum lega. Tanpa hidung. Topi biru, M putih di oval biru, tepi ungu, bola ungu dan dua bilah biru utuh. Lengan dan kaki ungu, dua sarung tangan ungu, ulir perak di balik pelukan, kedua sepatu biru-putih beraksen ungu terlihat lengkap (M-02, M-12).
- **Akting** — Pekerja memeluk satu map lavender tertutup dengan dua tangan dan merapatkan kaki. Senyumnya berganti dari bimbang menjadi lega. Tanpa kacamata, ponsel, map kuning, tulisan tambahan, QR, garis atau tanda seru (M-05, M-10, V-11).
- **Penempatan** — Orientasi hasil generasi menghadap kanan atas. Gunakan `"cermin": true` di blok `tumpuk` agar mata mengarah ke percakapan di kiri atas dan map berada di kiri gambar. Huruf M simetris. Gerak memeluk map dibuat khusus untuk adegan ini dan berbeda dari seluruh acuan maupun pose pembuka. Posisi akhir di kanan bawah harus menjaga kedua pesan tetap utuh (A-12).

### Prompt final

```text
3D cartoon mascot illustration, glossy toy-like render, soft studio lighting, saturated colors.
Every Memoris character in the scene (1: the office worker) must match the attached
reference images exactly, and EACH of them wears the full blue cap with the white "M" badge, purple brim
and blue propeller (glasses or accessories may be added but never replace the cap). Each character is a light-blue glossy glass light bulb
with big brown eyes with white highlights, thin dark-brown eyebrows, no nose, small expressive mouth;
blue baseball cap with a dark-blue oval badge showing a white letter "M", purple cap brim and trim,
a small purple ball and two blue propeller blades on top of the cap; slim purple tube arms and legs,
purple cartoon gloves; a shiny silver screw base between the bulb and the legs; white-and-blue sneakers
with purple accents.
Scene: a single office worker, relieved after setting a reminder to resume work tomorrow, cuddling a closed lavender report folder. Acting: gentle relief, soft contented smile with relaxed thin eyebrows, both eyes open, eyes looking at up and towards the viewer’s LEFT beyond the frame, both irises visibly directed up-left at an off-screen message, body and hands slightly turned towards image left, relaxed shoulders. Hold a single small closed light lavender file folder affectionately against the lower LEFT side of the body, tilted slightly. Both purple gloves hug it around different edges. Leave the shiny silver metal screw base clearly visible. Feet close together and one heel raised slightly, the two sneakers distinctly separate. Props: exactly one closed plain pale lavender #C1A1FF tabbed office file folder, no markings. No yellow folder, no glasses, no phone, no doorway, no clipboard.
Framing: full body, whole character visible with generous empty margin on all sides.
Background: transparent background, no floor, no shadow plate.
No text, no logo, no watermark, no QR code, no exclamation marks, no motion lines, no action/emphasis strokes around the characters. Thematic accents that support the story (e.g. music notes) are allowed: none.
Portrait composition about 4:5, full-body transparent isolated cutout. For a later placement on the lower right of a slide, look up to the viewer’s left. Do not draw the slide or any UI. Maximum resolution, 1536px long side or larger. Fill 92% of long side with the subject, leave about 4% clear transparent margin all around. Preserve the character geometry and material from the examples. Exactly two slim arms with one four-fingered cartoon glove each, two legs, no other limbs, no torso, one bulb. Only permitted lettering is the single white M in the dark blue oval. True RGBA PNG. No checkerboard or border.
```

## Revisi visual · 18 Desember 2026 WIB

Gilang mempertahankan kedua PNG asli di sampul dan penutup. Dua ilustrasi tambahan berikut dibuat terpisah dengan OpenAI Image Generation dan `transparent_background=true`. Keduanya lolos `tools/cek_aset.py --rapikan` lalu `tools/cek_aset.py` (M-03, M-04, M-09). Referensi dari folder pose hanya dipakai untuk identitas, palet dan material.

### Slide 2 · jam-dua-map.png

- **Acuan terlampir** — `brand/maskot/pose/latar-kamar.png`, `brand/maskot/pose/pose-pintu-bingung.png`, dan `aset/revisi-dua-map.png` dari draf ini untuk warna dan bentuk map.
- **Percobaan** — 1. PNG RGBA 1682 × 832 px, area terlihat 1629 × 768 px pada ambang alfa di atas 24.
- **Tokoh** — 0. Jam meja ungu menunjukkan pukul empat. Di kiri tampak map lavender terbuka, di kanan map kuning tertutup. Kedua jarum dan dua belas titik di muka jam terlihat jelas. Seluruh objek utuh, tanpa angka, huruf, wajah, logo, QR atau guratan penekanan (M-10, V-11).

#### Prompt final

```text
3D cartoon object illustration, glossy toy-like render, soft studio lighting, saturated colors. Object-only still life using the style and materials of the references. ZERO characters. Only three objects in the final art. Use the attached room and doorway ONLY as material and lighting references and the folders from the third image as a shape and color guide. No mascot, no light bulb, no person, no hands, no furniture, no room, no portal.
Scene: A glossy rounded purple analog desk clock upright in the center in front of two flanking office file folders. The left folder is pale lavender, slightly open with a little blank white paper showing. The right folder is sunny yellow and closed. Each has an offset raised tab like the third reference. Their heights differ slightly, inclined towards the clock, both are easily recognizable. The clock is the hero object, with a smooth wide royal purple rim, simple tiny feet, a white dial with twelve evenly spaced embossed dots instead of numbers. Exactly two dark violet hands from the center showing 4 o'clock: LONG hand straight up, SHORT hand pointing diagonally to the LOWER RIGHT at 4. No second hand, no bells, no face or human features.
Framing: horizontal landscape 16:9 with compact width-to-height silhouette 1.8:1. Neatly isolated group. Give the three objects depth and soft occlusion where they meet. All three objects fully visible, crisp edges, centered as a unit, 5% transparent margin on each side, subject at least 1350px wide.
Background: transparent background, no floor, no shadow plate. True alpha PNG. No text, numerals, letters, logo, watermark, QR code, exclamation marks, motion lines, action/emphasis strokes, ringing symbols or decorative accents.
```

### Slide 4 · tanya-tim.png

- **Acuan terlampir** — `brand/maskot/pose/pose-hp-lonceng-wink.png`, `brand/maskot/pose/pose-bingung-hp.png` dan `brand/maskot/pose/pose-pintu-bingung.png`.
- **Percobaan** — 1. PNG RGBA 844 × 1536 px, area terlihat 786 × 1499 px pada ambang alfa di atas 24.
- **Tokoh tunggal** — Bohlam kaca biru muda mengilap dengan kilau putih kiri atas, dua mata cokelat terbuka, alis gelap sedikit terangkat, tanpa hidung, mulut kecil tertutup. Topi biru berlencana oval M putih dengan lidah dan tepi ungu, poros bola ungu serta dua bilah biru utuh. Lengan dan kaki ungu, dua sarung tangan ungu, ulir perak, kedua sepatu putih-biru beraksen ungu lengkap (M-02, M-12).
- **Akting** — Tokoh menghadap kanan, menunduk dan fokus mengetik. Tangan pertama menopang ponsel, telunjuk tangan kedua mengetuk layar. Prompt meminta ibu jari, tetapi gerakan telunjuk juga memperlihatkan tindakan mengetik dengan jelas. Satu kaki melangkah. Pose berbeda dari tokoh yang ragu memegang map di sampul dan yang lega memeluk map di penutup. Tidak ada tulisan lain, ikon, QR, garis gerak atau tanda seru (M-05, M-10, V-11).

#### Prompt final

```text
3D cartoon mascot illustration, glossy toy-like render, soft studio lighting, saturated colors.
Every Memoris character in the scene (1: one office worker) must match the attached
reference images exactly, and EACH of them wears the full blue cap with the white "M" badge, purple brim
and blue propeller (glasses or accessories may be added but never replace the cap). Each character is a light-blue glossy glass light bulb
with big brown eyes with white highlights, thin dark-brown eyebrows, no nose, small expressive mouth;
blue baseball cap with a dark-blue oval badge showing a white letter "M", purple cap brim and trim,
a small purple ball and two blue propeller blades on top of the cap; slim purple tube arms and legs,
purple cartoon gloves; a shiny silver screw base between the bulb and the legs; white-and-blue sneakers
with purple accents.
Scene: a single worker typing a question for the team on a smartphone. Acting: quietly focused and thoughtful, slightly furrowed brows, small closed mouth, eyes looking at the phone down to the viewer's RIGHT, body and hands facing three-quarters towards image right, head leaning down a little, one foot slightly stepped forward, knees relaxed. Both gloved hands are engaged in writing a text. One hand supports the phone upright at image right, to the right of and slightly below the mouth, the opposite hand reaches forward to tap the screen with the thumb. Show a clear silhouette of the typing gesture while keeping both eyes, mouth and silver screw base visible. Props: a single vertical smartphone with a plain deep violet back facing the viewer, subtle rear camera, no logo, no screen visible.
Framing: full body, whole character visible with generous empty margin on all sides.
Background: transparent background, no floor, no shadow plate.
No text, no logo, no watermark, no QR code, no exclamation marks, no motion lines, no action/emphasis strokes around the characters. Thematic accents that support the story (e.g. music notes) are allowed: none.
Portrait canvas 2:3, highest resolution 1536 px long side or larger. Entire character from both propeller tips through both shoes visible with about 5% clear border. Exactly two eyes, two slim arms, two purple gloves with four cartoon digits each, two legs, two sneakers. One light bulb body with no added torso. Both eyes open with the pupils looking down at the phone. No wink, thumbs up, hand on hat, doorway, furniture, folders, glasses, chat bubbles or symbols. White M on cap is the only lettering. Provide this completely new pose as a clean RGBA transparent PNG cutout.
```
