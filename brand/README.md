# Aturan brand Memoris (sumber tunggal)

Semua aturan konten dan desain hanya ditulis **di folder ini**. File agen di `.codex/agents/` tidak boleh menyalin isi aturan; mereka cukup menunjuk file dan ID aturan di sini. Kalau mau mengubah perilaku agen, ubah satu baris di sini.

| File | Prefiks ID | Isi |
|---|---|---|
| [identitas.md](identitas.md) | P- | audiens, produk, rotasi situasi |
| [produk.md](produk.md) | F- | fakta fitur Memoris yang sudah diverifikasi (+ tanggal cek) |
| [riset.md](riset.md) | R- | hierarki sumber, replikasi, klaim ber-ID, topik mingguan |
| [copy.md](copy.md) | C- | gaya bahasa slide, sumber, caption |
| [visual.md](visual.md) | V- | layout, tipografi, warna, ruang, ukuran ekspor |
| [maskot.md](maskot.md) | M- | character sheet maskot, pemakaian, prompt generate |
| [sampul.md](sampul.md) | S- | komposisi sampul, adegan penuh, judul dalam adegan |
| [cta.md](cta.md) | A- | slide terakhir, mockup iPhone dan WhatsApp |
| [logo.md](logo.md) | L- | varian logo dan label memoris.id |
| [cek-otomatis.json](cek-otomatis.json) | (pakai ID di atas) | pola yang dicek `tools/lint.py` |
| [changelog.md](changelog.md) | – | riwayat perubahan aturan |

## Cara membaca aturan
- Setiap aturan punya ID tetap, misalnya `V-01`. QA, lint, dan feedback merujuk ID ini. ID tidak dipakai ulang; aturan yang dihapus ditandai `(dihapus YYYY-MM-DD)`.
- **WAJIB** = pelanggaran membuat paket gagal. **Arahan** = pedoman selera; boleh disimpangi dengan alasan yang ditulis di `naskah.md` atau `qa.md`.
- Tanda **[lint]** berarti aturan dicek otomatis oleh `tools/lint.py` atau `tools/cek_aset.py`. Sisanya dinilai QA dengan mata.
- Token angka (warna, ukuran huruf, margin) ada di `templates/slide.css`. Ubah angkanya di sana, bukan di slides.json.

## Prioritas bila aturan bentrok
1. Keamanan akun dan publikasi (`workflow/mingguan.md`, `ops/`).
2. Kebenaran: fakta, sumber, fitur Memoris (P-03, C-04, R-*, produk.md).
3. Aturan WAJIB di folder ini.
4. Token template (`templates/slide.css`).
5. Arahan selera dan variasi.

Jika dua aturan dengan tingkat sama bentrok, jangan memilih diam-diam: tahan, tulis bentroknya di `qa.md`, dan tanyakan ke manusia. Setelah dijawab, perbaiki aturannya (lihat `workflow/revisi.md`).

## Referensi visual
- `maskot/pose/` dan `maskot/pose/index.json`: gambar acuan identitas maskot untuk dilampirkan saat generate (bukan aset final).
- `referensi-ui/`: kartu persona chat dari memoris.id (gaya pacar, bos, asisten).
- `contoh/`: contoh benar dan salah per ID aturan, termasuk `A-benar-cta-proposal.png` (acuan CTA). Tambahkan gambar setiap kali ada feedback visual baru.
- `../examples/doorway/`: carousel contoh dengan template v2 yang lulus lint.
- `../examples/doorway-v8-asli/`: hasil v1 yang pernah dipakai, untuk perbandingan.
