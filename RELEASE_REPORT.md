# Dynanca Profile · Rilis etalase enam produk

**4 Desember 2026 · Siap diunggah.** Folder `dist/` berisi website statis Indonesia dan Inggris. Logo, warna, kedua font, pilihan tema, urutan, deskripsi, dan alamat tiga produk pertama dipertahankan. PaperForma, Novel Helper, dan PTN 2027 menjadi kartu keempat sampai keenam. Matriks mencatat **48 dari 50 pemeriksaan lulus** pada paket, pratinjau HTTP dan tujuan HTTPS yang relevan. Dua pemeriksaan hosting diserahkan kepada pemilik sesuai instruksi penyerahan ZIP.

## Produk dan media yang tampil

| Produk | Tujuan tombol pada profil | Gambar asli | Video asli | Alur yang dapat dilihat |
|---|---|---:|---:|---|
| Matematika | https://dynanca.laravel.cloud/ | 10 | 3 | Menemukan bank Algebra, mencari topik, dan membaca panduan latihan. |
| Python | https://dynanca-user.mursofi1.workers.dev/ | 10 | 3 | Membuka materi, mengetik dan menjalankan kode, serta menjawab checkpoint. |
| BUKAN FILSUF | https://filsafat-pemula.laravel.cloud/ | 8 | 3 | Mengenal pendekatan belajar, status Free, dan langkah aktivasi dari halaman publik. |
| PaperForma | https://ai-to-html.laravel.cloud/ | 10 | 3 | Membandingkan Markdown, rumus dan tabel dengan dokumen hasil serta pilihan ekspor. |
| Novel Helper | https://novel.laravel.cloud/ | 10 | 3 | Menulis naskah fiktif *Peta Cahaya*, berpindah bab, membuka Notes, mencari teks, dan meninjau menu ekspor. |
| Prediksi Soal PTN 2027 | https://sukses-ptn.laravel.cloud/ | 10 | 3 | Memilih paket UTBK, menjawab satu soal, memeriksa pembahasan, dan melihat progres contoh. |
| **Total** | **6 tujuan** | **58** | **18** | **76 adegan produk, ditambah 18 poster dan 36 berkas takarir.** |

Dua belas klik langsung, satu untuk setiap produk dari masing-masing bahasa, mencapai domain HTTPS yang ditentukan. Lima tujuan memberikan HTTP 200 langsung. PTN mengalihkan pengunjung ke `/login` dan kemudian menampilkan formulir masuk. Rekaman alur PTN diambil dari aplikasi latihan publik `ptn-9co.pages.dev`. Semua tujuan dan sumber aktual tercantum pada ledger.

Dari 78 adegan yang direncanakan, 63 sesuai adegan, 13 memakai alur alternatif yang direkam dan dijelaskan, dan dua adegan BUKAN FILSUF memerlukan akses belajar privat. Dua adegan itu adalah isi pertanyaan dan umpan balik jawaban. Untuk Matematika, galeri memperlihatkan katalog dan panduan publik. Tiga situs referensi pemrograman yang diperiksa memang membahas Python. Naskah, progres, dan jawaban contoh dibuat di sesi lokal sementara. Audit mencakup peninjauan sumber dan OCR pada semua gambar serta dua cuplikan setiap video. [Rekonsiliasi 78 adegan](evidence/shotlist-78.csv) · [Ledger media](media-ledger.csv)

## Tampilan dan interaksi

Galeri menyediakan gambar yang dapat diperbesar, video H.264 berdurasi 11,1–21,1 detik, kontrol pemutaran, serta takarir ID dan EN. Memutar video berikutnya menjeda video sebelumnya. Tombol Escape menutup gambar dan mengembalikan fokus. Situs tetap menampilkan 58 gambar dan 18 video di kedua bahasa saat JavaScript dimatikan. Seksi bantuan mencantumkan tiga rekening lengkap dengan pemilik dan mata uang, tombol salin, serta dua kontak WhatsApp. Tombol WhatsApp diuji sampai alamat tujuan. Tidak ada pesan atau transfer yang dikirim. [Bukti interaksi](evidence/browser/anchor-and-playback.json) · [Rekaman pengujian 18 pemutar](evidence/media-qa/playback-proof.mp4)

Pada desktop 1440 px, ukuran judul utama naik dari 48 menjadi 64,8 px, judul seksi 34 menjadi 44,64 px, dan paragraf 18 menjadi 19 px. Pada ponsel 390 px, judul utama naik dari 34 menjadi 38 px dan label tombol produk dari 17 menjadi 18 px. Warna dan keluarga huruf merujuk ke stylesheet dan font asli. Keterangan Matematika lama “27.000 soal” diganti dengan keterangan yang dapat ditelusuri ke katalog publik, yaitu 200 soal pada topik Algebra. [Perbandingan desktop](evidence/browser/before-after-desktop.jpg) · [Perbandingan ponsel](evidence/browser/before-after-mobile.jpg)

## Pengujian dan performa

| Pengujian | Hasil |
|---|---|
| Beranda, galeri, navigasi, tema dan salin rekening | Lulus melalui browser. Semua gambar berhasil didekode di ID dan EN baik dengan maupun tanpa JavaScript. |
| Pemutaran, takarir dan pengiriman media | 18 MP4 diputar dan dijeda. Kedua track pada setiap video diparse. Respons 206 dan potongan byte tiap MP4 cocok dengan isi berkas. |
| Keterbacaan dan tata letak | 18 konfigurasi Chromium mencakup 320, 390, 768 dan 1440 px, bahasa ID/EN, dua tema, serta dua pengujian reflow setara zoom 200%. Lebar yang melampaui viewport tercatat 0 px. |
| Aksesibilitas | 4 pemindaian axe beranda dan 2 pemindaian halaman 404 menghasilkan nol pelanggaran pada aturan yang dijalankan. Navigasi keyboard, fokus, pengurangan gerak dan lightbox diperiksa secara terpisah. |
| Muat pertama | Median isi respons terkompresi naik dari 146.357 menjadi sekitar 160.185 byte. Tidak ada permintaan media galeri saat muat awal. |
| Visual saat pemuatan | Pada fixture lokal, median LCP ponsel 72 → 76 ms dan desktop 114 → 102 ms. CLS maksimum 0,003. Angka ini mengukur pratinjau pada mesin uji. |
| Tautan, keamanan dan cache | 6 tujuan HTTPS, tautan internal, takarir, header CSP dan cache, MIME aset, dan 404 dua bahasa diperiksa. Seluruh media di-host bersama website. |
| Rollback | Pertukaran rilis lokal menghasilkan 6 → 3 → 6 kartu di kedua bahasa. Hash HTML pada setiap langkah cocok dengan versi acuannya. |
| G45 dan G47 | **BLOCKED / deployment oleh pemilik.** Keduanya memerlukan identitas proyek hosting dan verifikasi URL profil publik setelah terbit. |

Browser uji utama menggunakan Chromium 156.0.8078.79. Cloud Browser juga membuka pratinjau final, galeri PaperForma, dan sumber produk terkait. Ukuran ponsel dan reflow 200% diuji lewat emulasi browser. Firefox dan perangkat fisik belum diuji. Pratinjau menggunakan aturan routing, header, rentang byte, dan gzip pada server lokal. Hosting penerima perlu menerapkan aturan yang setara. [Matriks 50 pemeriksaan](evidence/status-50-gates.csv) · [Hasil pengukuran](evidence/browser/summary.json) · [Hasil media dan tujuan HTTPS](evidence/media-qa/asset-browser-qa.json)

## Identitas rilis dan sumber

| Objek | SHA-256 |
|---|---|
| ZIP situs asli, 16 berkas | `140f0fa66782399ea682e2f75c5c9b99775aa5819ec61ce44bc39a85b0f8730a` |
| ZIP referensi komposisi media, 124 berkas | `c7731ac5133827d09db6bd17b36fe8417d69873a134d2e3c064553282c87f7c2` |
| Pohon distribusi final | `24e41f49b06859f6553088a2c8f93b379c9a056fad007af5aba5c170340149e6` |

Seluruh 140 berkas masukan cocok dengan inventaris. Dua build dari source yang sama menghasilkan 248 berkas distribusi dengan checksum identik. Distribusi berukuran 9.978.862 byte, termasuk 230 berkas media publik. Diff HTML disajikan per elemen agar perubahan terbaca. Berkas HTML asli tetap tersedia utuh di `source/baseline/`. Verifikasi pohon memakai SHA-256 atas urutan path relatif, byte NUL, SHA-256 berkas dalam heksadesimal, dan LF untuk setiap path yang diurutkan. [Bukti build](evidence/reproducible-build.json) · [Diff baseline](evidence/source-diff.patch) · [Checksum seluruh paket](SHA256SUMS)

Penyerahan berupa satu ZIP. Publikasi dilakukan pemilik. URL publik untuk rilis profil ini, commit Git, dan deployment ID belum tersedia. Enam URL dalam tabel merupakan tujuan produk, dan pengujian menggunakan rute publiknya. Seluruh pekerjaan pada profil berlangsung tanpa provisioning atau perubahan aplikasi tujuan. [Cara membuka dan mengunggah](00_MULAI_DI_SINI.md) · [Cara kembali ke rilis awal](ROLLBACK.md)
