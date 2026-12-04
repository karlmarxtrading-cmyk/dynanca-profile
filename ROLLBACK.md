# Kembali ke profil tiga produk

Versi awal lengkap tersedia dalam `source/baseline/`. Untuk meninjaunya, jalankan `python PREVIEW.py --baseline`, lalu buka `http://127.0.0.1:8080/` dan `/en/`.

Bila rilis enam produk telah dipublikasikan, pilih deployment lama di riwayat hosting atau terbitkan isi `source/baseline/` sebagai satu versi lengkap pada **proyek profil yang sama**. Gunakan mekanisme penggantian versi atomik hosting agar HTML dan aset berpindah bersama. Verifikasi halaman ID dan EN, tiga tombol tujuan, tema, dan respons 404. Untuk kembali ke enam produk, terbitkan isi `dist/` sebagai satu versi.

Rehearsal yang tercatat di `evidence/rollback-local.json` membuka kedua bahasa lewat HTTP, berpindah dari enam produk ke tiga produk, lalu kembali ke enam. Setiap respons HTML dicocokkan dengan hash berkas sumbernya. Tindakan di hosting diserahkan kepada pemilik.
