# Dynanca Profile · Enam produk

**Folder yang diunggah ke hosting adalah `dist/`.** Letakkan isinya pada root situs, sehingga `index.html`, `en/`, `assets/`, `_headers` dan `_redirects` berada di tingkat teratas. Paket ini sudah memuat hasil build.

## Membuka di komputer

1. Ekstrak seluruh ZIP.
2. Di folder yang memuat panduan ini, jalankan `python PREVIEW.py` dengan Python 3.9 atau lebih baru. Di Windows, perintah `py PREVIEW.py` juga dapat digunakan.
3. Buka `http://127.0.0.1:8080/` untuk bahasa Indonesia atau `http://127.0.0.1:8080/en/` untuk bahasa Inggris. Tekan Ctrl+C untuk menutup. Gunakan HTTP agar tautan dari root, bahasa, video dan takarir bekerja.

## Isi paket

| Lokasi | Kegunaan |
|---|---|
| `dist/` | Website statis lengkap, termasuk seluruh media publik. |
| `source/` | Website asli, katalog dua bahasa, penyesuaian CSS dan JavaScript, serta program build. |
| `media-originals/` | Tangkapan produk dan rekaman browser asli. |
| `media-published/` | WebP responsif, poster, MP4 H.264 dan takarir WebVTT. |
| `media-ledger.csv` | Asal, waktu, dimensi, keterangan, izin dan lokasi setiap adegan. |
| `RELEASE_REPORT.md` | Tujuan keenam tombol, hasil pengujian, cakupan dan keterbatasan. |
| `evidence/` | Matriks 50 pemeriksaan, rekonsiliasi 78 adegan dan bukti pengujian browser. |
| `ROLLBACK.md` | Cara menggunakan kembali versi tiga produk. |
| `SHA256SUMS` | Checksum setiap berkas selain manifest itu sendiri. |

Untuk membangun ulang, instal Python dan paket `lxml`, lalu jalankan `python source/build.py --dist dist-baru` dari folder ini. Untuk mengaudit integritas setelah ekstraksi gunakan `python VERIFY.py`. Informasi rekening dan WhatsApp mengikuti data yang diberikan pemilik. Pengunjung melihat harga dan ketentuan pada website masing-masing produk.
