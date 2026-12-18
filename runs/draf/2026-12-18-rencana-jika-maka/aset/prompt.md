# Ilustrasi rencana jika–maka

Gilang · Empat ilustrasi baru dengan OpenAI Image Generation. Semua acuan terlampir saat pembuatan gambar dan berasal dari `brand/maskot/pose/`. Setiap prompt di bawah memakai satu tokoh.

Setiap PNG transparan melalui `python3 tools/cek_aset.py --rapikan`. Setelah pemangkasan, gambar diperbesar secara proporsional dengan filter Lanczos dan dipusatkan pada kanvas transparan sesuai nilai `rasio` di `slot.json`. Pemeriksaan akhir memakai `python3 tools/cek_aset.py` tanpa pemangkasan. Sisa ruang transparan dihitung dari batas alfa di atas 24 seperti pada alat tersebut.

Ciri M-02 dan M-12 yang dicocokkan pada tiap tokoh meliputi bohlam kaca biru muda mengilap, mata cokelat berkilau, alis gelap, wajah tanpa hidung, topi biru berhuruf M putih dengan tepi ungu, dua bilah biru dan bola ungu, ulir perak, lengan, sarung tangan dan kaki ungu, serta sepatu putih-biru beraksen ungu. Hanya huruf M pada topi yang tampil. Tidak ada garis gerak atau tanda seru.

## Slide 1 · `s1-janji-nanti.png`

- Acuan terlampir `pose-clipboard.png`, `pose-hp-lonceng-wink.png`, `pose-pintu-bingung.png`
- 2 percobaan, hasil terakhir dipakai
- 1 tokoh, sesuai M-02 dan M-12. Sambil tersenyum kecil, maskot tetap memandang laptop di kanan. Satu tangan di keyboard, jempol lainnya terangkat ke arah ponsel di kiri. Ada satu kertas tempel kuning dan cangkir putih. Percobaan kedua memperlebar meja.
- `cek_aset.py --rapikan` OK · `cek_aset.py` akhir OK
- PNG RGBA 1802 × 1304 px · rasio 1,382 · ruang transparan 4,52–5,33 %

### Prompt final

```text
3D cartoon mascot illustration, glossy toy-like render, soft studio lighting, saturated colors.
Every Memoris character in the scene (1: a relaxed worker acknowledging a message while typing) must match the attached
reference images exactly, and EACH of them wears the full blue cap with the white "M" badge, purple brim
and blue propeller (glasses or accessories may be added but never replace the cap). Each character is a light-blue glossy glass light bulb
with big brown eyes with white highlights, thin dark-brown eyebrows, no nose, small expressive mouth;
blue baseball cap with a dark-blue oval badge showing a white letter "M", purple cap brim and trim,
a small purple ball and two blue propeller blades on top of the cap; slim purple tube arms and legs,
purple cartoon gloves; a shiny silver screw base between the bulb and the legs; white-and-blue sneakers
with purple accents.
Scene: A new wide miniature desk vignette. The one mascot sits on a little stool slightly right of center behind a small thin rounded pale lavender desktop on slim violet legs. The phone lights up on the viewer's front LEFT, while the open lavender laptop is on the viewer's RIGHT. View from slightly above and front in three-quarter perspective, see both gloved hands, face, silver threads and both shoes under the open desk. Acting: quiet confidence with a small closed smile and relaxed brows, both eyes open, eyes looking at the laptop down to viewer RIGHT, absolutely ignoring the phone, body and hands relaxed and upright, glove on viewer RIGHT resting on the keyboard typing, opposite glove giving a very clear casual upright thumbs-up directly above the phone at the left, away from the face. Props: one purple smartphone propped up on the front left of the desk facing us, glowing violet screen with one simple blank white chat bubble silhouette on the screen, a plain lavender laptop with a single blank yellow sticky note on its lid edge and unmarked keys, one white mug on the desk. Keep laptop turned toward worker, unbranded, any visible display purely abstract.
Framing: full body, whole character visible with generous empty margin on all sides. landscape 1840 x 1332, ratio 1.382. Compact wide composition including entire desk with 5% clear space on every edge. Title is outside this image. Bare face without glasses or wink, no clipboard, bell, door, room or floating icons.
Background: transparent background, no floor, no shadow plate.
No text, no logo, no watermark, no QR code, no exclamation marks, no motion lines, no action/emphasis strokes around the characters. Thematic accents that support the story (e.g. music notes) are allowed: none.
Composition correction: use a wider desk, spanning almost the full wide canvas, with legs set well apart. The complete desk vignette silhouette from left to right should be 1.38 times as wide as the vertical distance between propeller and feet, e.g. 1540 by 1115 pixels. Put the worker's face at 53% of the image width. Keep the phone on a little stand on the far left and white mug between it and worker. Use a pale lilac top, splayed purple legs and a low round lavender stool. Separate the props and keep the friendly closed smile.
```

## Slide 2 · `s2-fokus-notif.png`

- Acuan terlampir `pose-vr.png`, `pose-clipboard.png`, `pose-pintu-bingung.png`
- 1 percobaan, hasil terakhir dipakai
- 1 tokoh, sesuai M-02 dan M-12. Maskot condong ke laptop, mata menyipit, alis turun dan mulut terkatup. Kedua tangan mengetik. Ponsel di ujung kanan menyala. Dua kertas tempel, tumpukan kertas dan jam tanpa angka menandai berlalunya waktu.
- `cek_aset.py --rapikan` OK · `cek_aset.py` akhir OK
- PNG RGBA 1840 × 1120 px · rasio 1,643 · ruang transparan 4,73–5,16 %

### Prompt final

```text
3D cartoon mascot illustration, glossy toy-like render, soft studio lighting, saturated colors.
Every Memoris character in the scene (1: a worker deep in concentration typing with BOTH hands) must match the attached
reference images exactly, and EACH of them wears the full blue cap with the white "M" badge, purple brim
and blue propeller (glasses or accessories may be added but never replace the cap). Each character is a light-blue glossy glass light bulb
with big brown eyes with white highlights, thin dark-brown eyebrows, no nose, small expressive mouth;
blue baseball cap with a dark-blue oval badge showing a white letter "M", purple cap brim and trim,
a small purple ball and two blue propeller blades on top of the cap; slim purple tube arms and legs,
purple cartoon gloves; a shiny silver screw base between the bulb and the legs; white-and-blue sneakers
with purple accents.
Scene: New extra-wide miniature desk vignette, a busy work session hours later. Mascot seated on a small stool LEFT of center at a wide thin rounded pale lavender desk with slim violet legs. Three-quarter view slightly from above and in front shows the typing hands from the side and silver base, both bent legs and sneakers beneath the open desk. Laptop just right of mascot, lit phone isolated on the very far RIGHT edge of desk with an obvious gap from the computer. Acting: absorbed serious focus, distinctly narrowed eyes under lowered brows, tiny tightly closed straight mouth, no smile, eyes looking at the nearby laptop screen only, down and slightly to viewer right, oblivious to the distant phone, body and hands leaning forward intently toward the laptop, both purple gloves rapidly typing side by side on the keyboard, fingertips on keys. Props: open unbranded lavender laptop with blank keys and abstract shapes only if screen visible, two partly overlapping blank yellow sticky notes on laptop lid edge, neat thick stack of plain white loose paper, a small round purple desk clock with plain white face and hands only, one upright purple phone facing us at extreme right with glowing violet screen and one blank white chat bubble silhouette. No digits anywhere.
Framing: full body, whole character visible with generous empty margin on all sides. landscape 1840 x 1120, ratio 1.643. Entire desk and contents with 5% clear space on every edge. Bare face, no eyewear or headset, no clipboard, no door, no room, no mug, no floating elements.
Background: transparent background, no floor, no shadow plate.
No text, no logo, no watermark, no QR code, no exclamation marks, no motion lines, no action/emphasis strokes around the characters. Thematic accents that support the story (e.g. music notes) are allowed: none.
```

## Slide 5 · `s5-tunjuk-daftar.png`

- Acuan terlampir `pose-clipboard.png`, `pose-hp-lonceng-wink.png`
- 1 percobaan, hasil terakhir dipakai
- 1 tokoh, sesuai M-02 dan M-12. Maskot tersenyum dengan satu alis terangkat dan menatap pembaca. Telunjuk mengarah ke kiri, tangan lain memegang papan lavender dengan tiga kotak kosong. Pensil di samping topi tidak menutup M.
- `cek_aset.py --rapikan` OK · `cek_aset.py` akhir OK
- PNG RGBA 1703 × 1800 px · rasio 0,946 · ruang transparan 4,94–5,17 %

### Prompt final

```text
3D cartoon mascot illustration, glossy toy-like render, soft studio lighting, saturated colors.
Every Memoris character in the scene (1: a confident guide presenting a list off canvas) must match the attached
reference images exactly, and EACH of them wears the full blue cap with the white "M" badge, purple brim
and blue propeller (glasses or accessories may be added but never replace the cap). Each character is a light-blue glossy glass light bulb
with big brown eyes with white highlights, thin dark-brown eyebrows, no nose, small expressive mouth;
blue baseball cap with a dark-blue oval badge showing a white letter "M", purple cap brim and trim,
a small purple ball and two blue propeller blades on top of the cap; slim purple tube arms and legs,
purple cartoon gloves; a shiny silver screw base between the bulb and the legs; white-and-blue sneakers
with purple accents.
Scene: New standalone pose, upright on both feet angled very slightly to viewer LEFT, looking directly into camera. Big readable silhouette. The checklist is on the viewer RIGHT and the pointing gesture leads away from it, out of the picture to the LEFT. Acting: encouraging confident smile and one eyebrow slightly raised, eyes looking at the reader, both eyes open and making eye contact, body and hands standing tall, the arm on viewer LEFT extends straight out sideways with a clearly extended index finger pointing horizontally LEFT off canvas at an unseen list, the other glove holds a small front-facing lavender clipboard beside the body at viewer RIGHT. Props: one small lavender clipboard with silver clip and a blank white sheet with exactly THREE empty outlined square checkboxes in a single vertical column, all clearly visible, no checks or lines. One short pencil tucked in the side band of the cap, clear of the M and propeller.
Framing: full body, whole character visible with generous empty margin on all sides. nearly square portrait 1512 x 1600, ratio 0.946. Make the width from fingertip to board almost equal to height. 5% clear space on every edge. Full legs, shoes, screw base visible. No glasses, bell, phone or wink.
Background: transparent background, no floor, no shadow plate.
No text, no logo, no watermark, no QR code, no exclamation marks, no motion lines, no action/emphasis strokes around the characters. Thematic accents that support the story (e.g. music notes) are allowed: none.
```

## Slide 6 · `s6-lega-tunjuk-chat.png`

- Acuan terlampir `pose-hp-lonceng-wink.png`, `pose-pintu-bingung.png`
- 2 percobaan, hasil terakhir dipakai
- 1 tokoh, sesuai M-02 dan M-12. Maskot tersenyum lega, satu tangan di pinggang, telunjuk dan pandangan ke kiri atas. Percobaan kedua mengarahkan badan sedikit ke kiri. Tidak ada properti.
- `cek_aset.py --rapikan` OK · `cek_aset.py` akhir OK
- PNG RGBA 1008 × 1800 px · rasio 0,560 · ruang transparan 4,22–5,46 %

### Prompt final

```text
3D cartoon mascot illustration, glossy toy-like render, soft studio lighting, saturated colors.
Every Memoris character in the scene (1: a relieved assistant pointing to an unseen message) must match the attached
reference images exactly, and EACH of them wears the full blue cap with the white "M" badge, purple brim
and blue propeller (glasses or accessories may be added but never replace the cap). Each character is a light-blue glossy glass light bulb
with big brown eyes with white highlights, thin dark-brown eyebrows, no nose, small expressive mouth;
blue baseball cap with a dark-blue oval badge showing a white letter "M", purple cap brim and trim,
a small purple ball and two blue propeller blades on top of the cap; slim purple tube arms and legs,
purple cartoon gloves; a shiny silver screw base between the bulb and the legs; white-and-blue sneakers
with purple accents.
Scene: New standalone narrow vertical pose. The mascot stands to the right of an imaginary phone outside the frame. Only the mascot is in the image. Angle the face slightly upward to viewer LEFT. Acting: a big relieved open smile with a pink tongue, soft lifted brows and BOTH eyes open, eyes looking at the upper LEFT corner, both pupils distinctly looking up and to viewer left toward the offscreen message, body and hands standing comfortably with shoulders dropped, weight on one leg, feet close, leaning a little to viewer LEFT. The glove on viewer LEFT has its index finger extended diagonally UP and LEFT toward the upper left corner, raised beside the cheek with elbow bent close to body. Other hand rests on hip by silver screw base, elbow tucked in. Keep gesture compact, readable, clear of the face. Props: none. No phone, message bubble, bell, room, door, wink or accessories.
Framing: full body, whole character visible with generous empty margin on all sides. very narrow vertical 1008 x 1800 portrait, ratio 0.56. Keep a tall slim silhouette with slightly longer legs, width from fingertip to opposite elbow about 56% of total height. Propeller slightly foreshortened. 5% clear space around all edges, from entire propeller to both shoes.
Background: transparent background, no floor, no shadow plate.
No text, no logo, no watermark, no QR code, no exclamation marks, no motion lines, no action/emphasis strokes around the characters. Thematic accents that support the story (e.g. music notes) are allowed: none.
Pose correction: place the two sneakers toward the RIGHT side of the frame and the propeller toward the LEFT side of the frame. Hips to the right, upper body gently leaning LEFT, head tilted toward the raised index finger. Show clear diagonal up-left eyeline and point. Width of the silhouette including the pointing hand should be just over half its height (56 percent).
```

## Revisi slide 6 · `s6b-sandar-hp.png` · 18 Desember 2026

Menggantikan pose menunjuk chat pada catatan sebelumnya. Aset slide 1, 2 dan 5 tetap.

- Acuan terlampir `brand/maskot/pose/pose-hp-lonceng-wink.png` dan `brand/maskot/pose/pose-pintu-bingung.png`.
- 1 percobaan, 1 tokoh. Ciri M-02 dan M-12 sesuai daftar di awal catatan, dari kedua bilah baling-baling hingga kedua sepatu. Mata melirik kanan atas, senyum lega, jempol di kiri, telapak terbuka di kanan dan kaki menyilang. HP disediakan template.
- `cek_aset.py --rapikan` OK. Setelah penyesuaian proporsional ke kanvas RGBA 1280 × 1760 px (rasio 0,727), `cek_aset.py` kembali OK.
- Sesuai arahan khusus A-14 dan M-15, posisi mengikuti titik tumpu. Pada ambang alfa 24, jarak bawah sol 2 px dan jarak kanan telapak 75 px. Sisa ruang di kiri 110 px dan di atas 72 px. Dalam slot 400 × 550 di (80, 720), batas sol berada di y ≈ 1269 dan telapak mencapai x ≈ 457, melewati tepi bingkai x 441 serta tetap di kiri chat x 484. Angka ini dihitung dari slot.

### Prompt final

```text
3D cartoon mascot illustration, glossy toy-like render, soft studio lighting, saturated colors.
Every Memoris character in the scene (1: a relieved assistant welcoming a reminder) must match the attached
reference images exactly, and EACH of them wears the full blue cap with the white "M" badge, purple brim
and blue propeller (glasses or accessories may be added but never replace the cap). Each character is a light-blue glossy glass light bulb
with big brown eyes with white highlights, thin dark-brown eyebrows, no nose, small expressive mouth;
blue baseball cap with a dark-blue oval badge showing a white letter "M", purple cap brim and trim,
a small purple ball and two blue propeller blades on top of the cap; slim purple tube arms and legs,
purple cartoon gloves; a shiny silver screw base between the bulb and the legs; white-and-blue sneakers
with purple accents.
Scene: A new isolated full-body pose with no objects whatsoever. The character stands firmly on the ground and leans its weight to the viewer’s RIGHT against an INVISIBLE vertical surface, bracing itself with the gloved hand at the far RIGHT of the image. The support is implicit from the gesture alone. Only the character is visible. Acting: a warm open smile of relief showing a little pink tongue, relaxed brows and BOTH eyes wide open, eyes looking at the upper RIGHT corner of the picture, both brown irises clearly gazing upward and right, head tilted slightly clockwise to the right, body and hands in three-quarter view facing viewer RIGHT, weight tilted right. At picture RIGHT, extend the arm sideways and press the open purple glove flat against an imaginary upright surface at shoulder height, fingers together pointing up, palm facing right in profile, as if leaning against a wall. Make this hand the farthest right point of the silhouette, well beyond the cap, touching empty air. At picture LEFT the other gloved hand makes a distinct cheerful thumbs-up. Legs casually crossed at the ankles, one blue sneaker planted flat carrying the weight and the other crossing lightly in front resting on the toe on the same baseline. Both shoes firmly grounded. Props: none. No phone or frame, no visible support, no wall or vertical stripe, no ledge, no bell, no room, no door, no speech bubble, no wink.
Framing: full body, whole character visible with generous empty margin on all sides. Portrait 1280 × 1760 at width to height ratio 0.727, compact silhouette with width from thumb to bracing palm about 72% of the total height. Keep both shoes as near the bottom as possible, all of the soles intact. Full propeller and both hands in frame. Allow a slim transparent safety border. Use the two references only for identity, proportions and rendering.
Background: transparent background, no floor, no shadow plate.
No text, no logo, no watermark, no QR code, no exclamation marks, no motion lines, no action/emphasis strokes around the characters. Thematic accents that support the story (e.g. music notes) are allowed: none.
```
