# Mengubah feedback menjadi revisi atau aturan

Ini bagian yang membuat tuning tidak perlu diulang-ulang. Setiap feedback (Discord, chat dengan manusia, temuan QA) diklasifikasikan dulu.

## 1. Klasifikasi
| Jenis | Contoh | Tindakan |
|---|---|---|
| **A. Khusus carousel ini** | "slide 3 ganti kata bengong" | revisi di folder run saja |
| **B. Aturan permanen** | "jangan pernah pakai tema lavender untuk cover", "maskot kebesaran terus" | ubah `brand/` + changelog (langkah 3) |
| **C. Tidak jelas** | "kurang nendang" | tanya balik: slide mana, ID aturan apa, contoh yang diinginkan |

Ragu antara A dan B? Kerjakan sebagai A, lalu tanyakan: "Mau dijadikan aturan permanen?" Jangan mengubah `brand/` tanpa persetujuan eksplisit manusia.

## 2. Revisi carousel (A)
Catat di `revisi.md` di folder run: kutipan feedback, slide, ID aturan terkait, pemilik, apa yang diubah. Pemilik memperbaiki, designer render + lint, QA cek seluruh paket.

## 3. Aturan permanen (B)
1. Cari ID aturan yang paling dekat di `brand/*.md`. Ubah kalimatnya di tempat; jangan menambah paragraf "ketentuan terbaru" di bawah. Bila benar-benar baru, beri ID berikutnya di file yang tepat.
2. Hapus atau ubah aturan lama yang bertentangan. Satu topik = satu kalimat aturan.
3. Bila bisa diukur mesin, tambahkan pengecekan: pola teks di `brand/cek-otomatis.json`, angka/token di `templates/slide.css`, atau cek layout di `tools/lint.py`. Tandai aturannya `[lint]`.
4. Untuk feedback visual, simpan contoh gambar di `brand/contoh/<ID>-<benar|salah>-<ringkas>.jpg`.
5. Tambah entri di `brand/changelog.md`.
6. Render ulang `examples/doorway` dan pastikan `tools/lint.py` tetap lulus.
7. Commit terpisah: `aturan: <ID> <ringkas>` lalu push ke GitHub.
8. **Jangan** menyalin aturan ke `.codex/agents/*.toml` atau `AGENTS.md`.

## 4. Acuan maskot baru
Bila manusia menyetujui ilustrasi baru di review dan ingin menjadikannya acuan identitas: salin PNG ke `brand/maskot/pose/`, tambah entri di `index.json`, commit `maskot: tambah acuan <nama>`. Acuan tetap tidak boleh dipakai langsung sebagai maskot final (M-11).
