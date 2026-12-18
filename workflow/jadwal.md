# Jadwal otomatis (alur dua mesin, Asia/Jakarta)

Berlaku sejak 18 Des 2026. Jam di `workflow/mingguan.md` yang berbeda diganti oleh tabel ini.

| Kapan | Siapa | Apa |
|---|---|---|
| Senin 07.52 | Claude · "Memoris topik mingguan" | Laras menyusun `runs/<Senin>/topics.json` (10 topik + bobot), `cek_topik.py` LULUS, kirim **ballot** ke Discord (batas 10.00), commit state ke `main` |
| Senin 10.00 | tim | voting ditutup |
| Sen/Rab/Jum 10.00 | Claude · "Memoris draf carousel" | Senin: **rank** dulu (tanpa suara atau kurang → bobot terbesar). Susun draf hari itu (MO/WE/FR dari `rank.json`) dengan slot ilustrasi, kunci, `SIAP-ILUSTRASI`, push branch `draf/<tanggal>-<slug>` |
| begitu draf siap (±10.15–10.30) | Codex cloud · dipicu komentar `@codex` | Claude membuka PR draf dan menulis komentar `@codex` berisi perintah Mode ilustrasi; Codex cloud menjalankannya di branch PR itu |
| Sen/Rab/Jum 10.20 | Claude · "Memoris ilustrasi dan review" | Menunggu `ILUSTRASI-SELESAI` (cek tiap 3 menit, sampai 12.00), render final, lint, QA Sari, lalu **langsung kirim review** (JPEG + caption) ke Discord |
| sampai 13.00 | tim | ✅ setuju · ✏️ revisi + reply · 🛑 tahan |
| Sen/Rab/Jum 13.00 | Claude · "Memoris feedback" | Kumpulkan feedback. Revisi teks/layout → kerjakan, QA, kirim versi revisi. Feedback ilustrasi → balas di Discord bahwa belum bisa diubah otomatis dan harus lewat agent langsung. 🛑 → tahan |
| Sen/Rab/Jum 17.00 | Claude · "Memoris posting" | Cek feedback terakhir, unggah ke Cloudinary, `post.json`, tanda QA, publikasi ke @memorisdotid, kirim permalink ke Discord |

## Aturan keputusan
- **Tayang 17.00** bila: review terkirim, QA terakhir LULUS, tidak ada 🛑 atau reply berisi tahan/stop, semua revisi teks/layout sudah dikerjakan dan versi revisinya terkirim, dan tidak ada permintaan ilustrasi yang belum dikerjakan manual (`ilustrasi-tertunda` di folder run). Tidak ada respons sama sekali = setuju.
- **Tahan** bila salah satu syarat tidak terpenuhi, status tidak pasti, atau sudah ada postingan hari ini. Beri tahu pemilik.
- Feedback ilustrasi dikerjakan manual lewat Codex (Mode ilustrasi dengan `aset/revisi-ilustrasi.md`). Setelah selesai, hapus file `ilustrasi-tertunda` dan minta Claude merender final + kirim versi revisi.

## State yang di-commit
Sesi terjadwal selalu mulai dari nol, jadi state disimpan di git (`git add -f`):
- `main`: `runs/<Senin>/topics.json`, `ballot.id`, `rank.json`, `runs/riwayat-topik.json`, `runs/receipts/*.receipt`.
- branch `draf/<tanggal>-<slug>`: folder run lengkap, `review.id`, `feedback.json`, `balas-*.id`, `final.id`, `post.json`, `qa.sha256`, `media.id`, `report.id`.

## Rahasia (environment variable di environment Claude, tidak pernah di repo)
`DISCORD_BOT_TOKEN`, `CLOUDINARY_CLOUD_NAME`, `CLOUDINARY_API_KEY`, `CLOUDINARY_API_SECRET`, `IG_TOKEN`, `IG_VERSION`. Tanpa token yang dibutuhkan, langkah itu TERTAHAN dan pemilik diberi tahu.

## Pemicu Codex cloud lewat GitHub
Codex cloud memulai cloud task bila `@codex` disebut di komentar PR dengan isi selain `review`. Syarat: Codex cloud terhubung ke repo ini dan integrasi GitHub/Code review untuk repo ini aktif di pengaturan Codex. Komentar pemicu yang dipakai jadwal draf:

```
@codex Jalankan "Mode ilustrasi" di AGENTS.md untuk branch PR ini: hanya peran Gilang, hanya menulis aset/*.png dan aset/prompt.md, ikuti maskot.md dan aset/slot.json, cek_aset --rapikan, kunci.py cek harus UTUH, ganti SIAP-ILUSTRASI dengan ILUSTRASI-SELESAI, commit "ilustrasi: <slug>" (git add -f), push ke branch PR ini. Jangan render, jangan QA, jangan kirim ke Discord/Instagram.
```

## Cadangan: automation Codex di aplikasi desktop (hanya bila laptop menyala)
```
Repo memo.carousel.v2. Tunggu draf hari ini: ulangi tiap 2 menit selama maksimal 45 menit:
git fetch origin, cari branch origin/draf/<tanggal hari ini WIB>-* yang folder run-nya memuat file SIAP-ILUSTRASI.
Tidak ketemu setelah 45 menit → selesai tanpa mengubah apa pun.
Ketemu → checkout branch itu dan jalankan "Mode ilustrasi" di AGENTS.md persis: hanya peran Gilang, hanya menulis aset/*.png dan aset/prompt.md,
cek_aset --rapikan, kunci.py cek harus UTUH, ganti SIAP-ILUSTRASI dengan ILUSTRASI-SELESAI, commit "ilustrasi: <slug>" (git add -f), push ke branch yang sama.
Jangan render, jangan QA, jangan kirim apa pun ke Discord atau Instagram.
```
