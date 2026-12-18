# Template slide dan format `slides.json`

Designer tidak menggambar layout dari nol. Designer menulis `slides.json`, lalu:

```bash
python3 tools/render.py runs/<minggu>/<hari>/slides.json   # → 01.jpg… + kontak.jpg + render/laporan.json
python3 tools/lint.py   runs/<minggu>/<hari>/slides.json   # → lint.json, exit 1 bila gagal
```

Header, logo per tema, kapsul memoris.id, garis, tekstur kertas, zona aman 80 px, font, dan warna sudah diatur `slide.css`. Contoh lengkap: `examples/doorway/slides.json`.

## Struktur

```json
{
  "judul_kampanye": "Doorway Effect",
  "topik": "Kok bisa lupa mau ambil apa pas masuk kamar?",
  "slides": [
    {
      "peran": "cover | isi | cta",
      "tema": "terang | lavender | gelap",
      "rata": "atas | tengah | bawah",
      "sumber": "Radvansky dkk., 2011, Walking Through Doorways Causes Forgetting",
      "klaim": ["K1"],
      "isi": [ { "blok": "…" } ],
      "tumpuk": [ { "src": "aset/…png", "jenis": "maskot", "x": 600, "y": 700, "lebar": 400, "tinggi": 500 } ],
      "latar": "aset/sampul-adegan.png",
      "latar_posisi": "50% 50%",
      "balon": [ { "teks": "Eh, tadi mau ambil apa?", "x": 560, "y": 820, "lebar": 380, "ekor": "bawah-kiri" } ]
    }
  ]
}
```

- `peran`: slide pertama biasanya `cover`, terakhir **wajib** `cta` (A-01).
- `puncak`: `true` hanya untuk satu slide puncak informasi; satu-satunya slide yang boleh `tema: gelap` (V-23).
- `tema`: default `terang`. Logo dipilih otomatis (L-01).
- `rata`: posisi vertikal isi. Default `atas`.
- `sumber`: footer satu baris (C-08). Kosongkan bila slide tidak memakai riset.
- `klaim`: ID klaim dari `klaim.json` yang dipakai di slide ini (R-06, R-07). Wajib bila slide punya `sumber`, angka, atau klaim fitur.
- `judul_kampanye` dan `topik` (level atas): dipakai untuk riwayat topik (R-10).
- `isi`: daftar blok, disusun dari atas ke bawah dengan jarak 40 px.
- `tumpuk` (opsional): gambar posisi bebas dalam piksel kanvas, untuk pose mengintip atau maskot yang bertumpu di HP. Tetap harus di zona aman kecuali `close_up`.
- `latar` (opsional, sampul adegan penuh S-01): ilustrasi menutup seluruh kanvas di belakang teks. Header, logo, kapsul, dan garis tetap tampil di atasnya. Lint mengecek kontras teks di atas latar (S-03). `latar_posisi` = CSS object-position.
- `balon` (opsional): teks yang bisa diedit di atas ilustrasi, posisi piksel kanvas. `gaya`: `dialog` (balon putih berekor; `ekor`: `bawah-kiri`, `bawah-kanan`, `kiri`, `kanan`) atau `papan` (papan putih bergaris ungu, teks ungu tebal, untuk papan yang dipegang maskot). `miring`: rotasi -8 sampai 8 derajat.

## Markup teks
`==frasa==` sorotan blok ungu siku-siku · `_frasa_` aksen Playfair italic · `**frasa**` tebal · `\n` baris baru.

## Blok

| blok | field | catatan |
|---|---|---|
| `judul` | `teks`, `ukuran` (`xl` 132 px, `l` 96, `m` 76, `s` 58), `rata` (`tengah`), `dekoratif` (true, hanya sampul dan slide puncak), `warna` (`biru`, `ungu`, `hitam`, `lime`, `putih`, untuk dekoratif) | Poppins Bold; dekoratif = Caveat Brush |
| `teks` | `teks`, `ukuran` (`besar`, `kecil`), `rata` | Inter 34 px |
| `gambar` | `src`, `jenis` (`maskot`, `ilustrasi`, `latar`), `tinggi` (`"sisa"` atau px), `rata` (`kiri`, `tengah`, `kanan`), `rata_v` (`atas`, `tengah`, `bawah`), `cermin`, `close_up`, `boleh_tumpuk` | `"sisa"` = mengisi ruang tersisa. `src` relatif ke folder run, atau `brand/maskot/pose/…` |
| `dua_kartu` | `kiri` dan `kanan`: `{label, isi}` | kartu sama besar, panah di tengah (V-08) |
| `angka_judul` | `angka`, `judul`, `ukuran` | angka besar ungu + judul di sampingnya |
| `daftar` | `butir`: `[{judul, isi}]` | checklist hijau |
| `ponsel` | `chat`: `[{dari: user|memoris, teks, jam}]` (1–4), `potong`, `tinggi_ponsel`, `tinggi`, `rata`, `jam_status`, `belum_dibaca` | iPhone + WhatsApp iOS (brand/cta.md). `potong: true` = HP parsial, bagian bawah melewati kanvas (A-08), `tinggi_ponsel` default 1180. Avatar diambil dari `brand/aset/logo/avatar.*` |
| `baris` | `kolom`: `[[blok…], [blok…]]`, `rasio` (mis. `"1.15fr 1fr"`), `tinggi` | dua kolom berdampingan |
| `dorong` | – | pendorong: blok setelahnya turun ke bawah |

## Slot ilustrasi
Untuk alur dua mesin, `src` boleh menunjuk `aset/<nama>.png` yang belum ada bila render memakai `--izinkan-slot`. Slot tampil sebagai kotak ungu putus-putus dan ukurannya dicatat di `aset/slot.json` untuk Codex. Render final tanpa flag itu.

## Pola layout (pilih berbeda untuk slide berurutan, V-24)
| Pola | Susunan blok | Cocok untuk |
|---|---|---|
| Ilustrasi atas | `gambar` (tinggi 480–620) → `teks` → `judul` | membuka situasi, cerita |
| Teks atas, ilustrasi besar | `judul` → `teks` → `gambar` (sisa) | sampul format kertas, pernyataan |
| Berdampingan | `baris` [teks/judul \| gambar] | penjelasan + maskot bereaksi |
| Maskot mengintip | `judul` → `teks` + `tumpuk` maskot di tepi | kutipan, pertanyaan |
| Angka / daftar | `angka_judul` → `daftar` (+ `gambar` kecil di baris) | tips, langkah |
| Dua kartu | `teks` → `dua_kartu` → `judul` | perbandingan, sebelum–sesudah |
| Adegan penuh | `latar` + `judul` (+ `balon`) | sampul, momen kunci |
| Puncak (tema gelap) | `teks` (pengantar, di atas) → `dorong` → `judul` xl dekoratif lime/putih → `dorong` → `teks`, `"puncak": true` | satu temuan utama saja (V-23, V-27) |
| CTA | `judul` → `teks` → `ponsel` parsial di satu sisi + maskot berpijak di dasar sisi lain, menempel/menunjuk HP | slide terakhir (A-13, A-14) |

## Menambah atau mengubah blok
Bila butuh tampilan baru (grafik, kutipan besar, dsb.): tambahkan metode `b_<nama>` di `tools/render.py` dan gayanya di `slide.css`, dokumentasikan di tabel ini, render ulang `examples/doorway`, pastikan lint tetap lulus, lalu commit terpisah dengan pesan `template: …`. Jangan membuat HTML lepas di folder run.
