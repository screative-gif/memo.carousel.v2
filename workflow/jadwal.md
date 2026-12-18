# Jadwal otomatis (alur dua mesin, Asia/Jakarta)

| Kapan | Siapa | Apa |
|---|---|---|
| Jumat 15.39 | Claude (jadwal "Memoris topik mingguan") | Laras menyusun `runs/<Senin depan>/topics.json` (10 topik, bobot), `tools/cek_topik.py` LULUS, kirim **ballot** ke Discord, commit state ke `main` |
| Senin 08.00 | – | voting ditutup |
| Senin/Rabu/Jumat 08.10 | Claude (jadwal "Memoris draf carousel") | Senin: **rank** dulu (tanpa suara → bobot terbesar). Lalu susun draf hari itu (MO/WE/FR dari `rank.json`) dengan slot ilustrasi, kunci, `SIAP-ILUSTRASI`, push branch `draf/<tanggal>-<slug>` |
| Senin/Rabu/Jumat 09.30 (cadangan 10.00) | Codex (automation di Codex) | Mode ilustrasi (AGENTS.md) |
| Senin/Rabu/Jumat 10.38 | Claude (jadwal "Memoris final dan review") | Render final, lint, QA Sari. LULUS → kirim **review** ke Discord (JPEG + caption). Ilustrasi belum ada / GAGAL → tahan dan beri tahu pemilik |
| 14.00 dan seterusnya | alur lama (`workflow/mingguan.md`) | batas review, feedback 15.00, final, publikasi 17.00 |

## State yang di-commit
Sesi terjadwal selalu mulai dari nol, jadi state mingguan disimpan di git:
- `runs/<Senin>/topics.json`, `ballot.id`, `rank.json` → di `main` (`git add -f`).
- Folder carousel → di branch `draf/<tanggal>-<slug>`, termasuk `review.id` setelah review terkirim.

## Rahasia
- Sesi Claude butuh `DISCORD_BOT_TOKEN` sebagai environment variable di environment Claude. Tidak pernah ditulis di repo atau di prompt.
- Tanpa token: sesi tetap menyusun file dan push, lalu memberi tahu pemilik bahwa langkah Discord tertahan.

## Prompt automation Codex (tempel di Codex, Senin/Rabu/Jumat 09.30 dan 10.00 WIB)
```
Repo memo.carousel.v2. git fetch origin. Cari branch draf/* yang dibuat hari ini dan memuat file SIAP-ILUSTRASI di folder run-nya.
Tidak ada → selesai tanpa mengubah apa pun.
Ada → checkout branch itu dan jalankan "Mode ilustrasi" di AGENTS.md persis: hanya peran Gilang, hanya menulis aset/*.png dan aset/prompt.md,
cek_aset --rapikan, kunci.py cek harus UTUH, ganti SIAP-ILUSTRASI dengan ILUSTRASI-SELESAI, commit "ilustrasi: <slug>" (git add -f), push ke branch yang sama.
Jangan render, jangan QA, jangan kirim apa pun ke Discord atau Instagram.
```
