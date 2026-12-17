# Changelog aturan

Catat setiap perubahan aturan permanen di sini, terbaru di atas. Format:

```
## YYYY-MM-DD · ID aturan · ringkas
- Sebelumnya: …
- Sekarang: …
- Alasan / feedback: (tautan Discord atau kutipan singkat)
- Contoh: brand/contoh/<file> (bila visual)
- Dicek otomatis: ya (cek-otomatis.json / lint.py / slide.css) | tidak
```

## 2026-12-17 · semua · Migrasi ke v2
- Sebelumnya: aturan tersebar dan disalin di profil.md, AGENTS.md, FLOW.md, dan kelima file agen.
- Sekarang: aturan hanya di `brand/`, masing-masing ber-ID. Layout memakai template `templates/` + `tools/render.py`, dicek `tools/lint.py`. Agen ilustrator ditambahkan. Library pose maskot di `brand/maskot/pose/`.
- Catatan isi: semua ketentuan v1 dipindahkan tanpa mengubah maknanya, kecuali:
  - `senin-v3/` (tidak ada di repo v1) diganti library pose.
  - "CTA wajib memuat contoh chat" diganti "CTA wajib menampilkan ponsel dengan percakapan WhatsApp Memoris" supaya tidak bentrok dengan larangan label "Contoh chat".
  - Panduan konversi Canva dipindah ke `workflow/canva.md`.
