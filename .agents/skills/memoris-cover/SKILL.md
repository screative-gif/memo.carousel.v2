---
name: memoris-cover
description: Gunakan saat menulis, merancang, membuat ilustrasi, merevisi, atau menilai sampul (slide pertama) carousel Memoris, termasuk adegan penuh, interaksi maskot, judul dalam adegan, dan balon dialog.
---

# Sampul Memoris

Aturan ada di `brand/sampul.md` (S-01 sampai S-05) dan `brand/maskot.md` (M-05, M-12). Skill ini hanya membagi tugas per peran; jangan menyalin aturan ke sini.

| Peran | Yang dikerjakan |
|---|---|
| copywriter | Hook + usulan pemenggalan baris judul; dialog terpisah bila jadi hook (S-02). |
| designer | Pilih format kertas atau ilustrasi penuh (S-01, lihat `brand/contoh/S-01-*`). Render judul asli dulu, tandai area judul/wajah/aksi di `maskot.md` run. Pasang judul, sorotan siku-siku, dan `balon` sebagai lapisan template; latar adegan lewat field `latar`. |
| ilustrator | Generate adegan sesuai `maskot.md` dengan area judul tenang; sebut ciri lengkap setiap tokoh. Cek dengan `tools/cek_aset.py --latar` untuk latar penuh. |
| qa | Lint (kontras S-03, zona aman S-05). Cek mata di 360 px dan feed: hook terbaca berurutan, aksi tidak tertutup, setiap tokoh lengkap (M-12), tidak ada detail ramai di belakang huruf. Catat di `qa.md`. |
