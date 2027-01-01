## Tahap 6: Draf Isi PPT Presentasi (10 Slide + Catatan Pembicara)

Draf ini sudah **100% sinkron** dengan versi final kodemu (`logic_toko.py` + `app.py`, data di variabel `DATA_BARANG`, tanpa CSV/Pandas, dan label `"Stock Aman"`, `"Stock Menipis"`, `"Habis"`). Teman B (Anggota 3) tinggal memindahkan teks tiap slide ke PowerPoint atau Canva, lalu menempelkan gambar flowchart dan screenshot aplikasi.

### Slide 1 — Judul
- **Judul:** Aplikasi Manajemen Stok & Penjualan **Aldo Market**
- **Subjudul:** Implementasi Python Murni (Bab 1–12) & Antarmuka Streamlit
- **Isi bawah:** Nama kelompok (3 anggota) + NIM + Mata Kuliah & Dosen Pengampu
- **Visual:** Ikon minimarket/keranjang belanja atau screenshot halaman utama aplikasi.
- **Catatan pembicara (Teman B):** *"Selamat pagi/siang. Kami akan mempresentasikan aplikasi manajemen stok dan penjualan sederhana untuk studi kasus Aldo Market yang dibangun menggunakan Python murni tanpa Pandas."*

### Slide 2 — Latar Belakang & Tujuan
- **Masalah:** Pencatatan stok minimarket manual menyulitkan pengecekan barang habis/menipis, pencarian produk, dan perhitungan omzet serta profit.
- **Tujuan:**
  - Menghitung `stok_aktual`, status stok, omzet, dan profit secara otomatis.
  - Memudahkan pencarian barang berdasarkan nomor barang atau nama.
  - Mengurutkan data berdasarkan tanggal, harga jual, atau kategori.
  - Menyediakan antarmuka web sederhana (Streamlit) agar tidak perlu lewat terminal.
- **Catatan pembicara (Teman B):** *"Fokus kami bukan membuat sistem kasir yang rumit, melainkan menerapkan logika dasar pemrograman Bab 1–12 ke masalah nyata yang mudah dipakai pengguna awam."*

### Slide 3 — Pembagian Tugas & Arsitektur Proyek
- **Pembagian 3 anggota (5 tugas utama):**
  - **Anggota 1 (Programmer Utama):** `logic_toko.py`, `app.py`, dan kerangka pseudocode.
  - **Anggota 2 (Data & Visual):** Pengumpulan/validasi 60 data barang dan penggambaran flowchart.
  - **Anggota 3 (PPT & Uji Pengguna):** Penyusunan slide PPT, kerapian pseudocode, dan uji coba UI.
- **Struktur file:** `logic_toko.py` (`DATA_BARANG` + 6 fungsi murni) dan `app.py` (antarmuka Streamlit).
- **Catatan pembicara (Kamu):** *"Kami sengaja memisahkan file logika dan file tampilan supaya kodenya rapi dan mudah diuji. Semua data disimpan di variabel `DATA_BARANG` agar bebas error pembacaan file eksternal."*

### Slide 4 — Struktur Data (`DATA_BARANG`)
- **Format:** `list` berisi **60 `dictionary`** (12 bulan × 5 barang, periode Jan–Des 2026).
- **8 atribut awal:** `no_barang`, `tanggal`, `nama_barang`, `jenis_barang`, `stok_awal`, `barang_terjual`, `harga_beli`, `harga_jual`.
- **6 atribut hasil hitung otomatis Python:** `No` (dinamis reset dari `1`), `stok_aktual`, `status_stok`, `omzet`, `profit`, `nilai_sisa_stok`.
- **Visual:** Tabel contoh 2–3 baris dari `DATA_BARANG`.
- **Catatan pembicara (Teman A):** *"Di data awal tidak kami simpan kolom nomor urut maupun status stok supaya tidak terjadi data tidak sinkron. Semuanya dihitung langsung oleh Python."*

### Slide 5 — Logika Bisnis & Peta Materi Kuliah (Bab 4–12)
- **Rumus otomatis:**
  - `stok_aktual = stok_awal - barang_terjual`
  - `omzet = barang_terjual × harga_jual`
  - `profit = barang_terjual × (harga_jual - harga_beli)`
  - `status_stok`: `0` → **Habis** | `1–10` → **Stock Menipis** | `>10` → **Stock Aman**
- **Peta materi:** Sekuensial (hitung kolom turunan), Percabangan (`status_stok`), Perulangan (`for` akumulator KPI), Struktur Data (`list` of `dict`), Searching, Function, dan Sorting.
- **Catatan pembicara (Kamu):** *"Seluruh fitur di aplikasi ini punya padanan langsung dengan materi kuliah dari Bab 4 sampai Bab 12."*

### Slide 6 — Alasan Pemilihan Algoritma
- **Searching — Sequential Search:**
  - Tidak mewajibkan data sudah terurut terlebih dahulu.
  - Mendukung pencarian sebagian kata (*case-insensitive*), misalnya mengetik `"kopi"` atau `"am039"`.
  - Cepat dan tepat untuk skala 60 barang minimarket (dibanding Binary Search yang wajib urut dulu dan hanya cocok *exact match*).
- **Sorting — Selection Sort:**
  - Hanya melakukan maksimal **$n - 1$ pertukaran posisi (`swap`)**, lebih hemat dibanding Bubble Sort yang sering menukar elemen di dalam loop.
  - Alur mudah ditelusuri manual saat pengujian.
  - Mendukung urut `tanggal`, `harga_jual`, dan `jenis_barang` (naik/turun).
- **Catatan pembicara (Kamu):** *"Dua algoritma ini paling cocok dengan karakter data dan kebutuhan pencarian kasir minimarket."*

### Slide 7 — Flowchart Program
- **Visual utama:** Tempelkan gambar **Flowchart 1 (Alur Utama)** buatan Teman A.
- **Visual pendukung (slide tambahan opsional):** Flowchart 2 (`tentukan_status_stok`), Flowchart 3 (`cari_barang`), dan Flowchart 4 (`urutkan_barang`).
- **Catatan pembicara (Teman A):** *"Alur dimulai dari pemrosesan `DATA_BARANG`, lalu input pencarian dan pengurutan pengguna, diakhiri perhitungan ringkasan KPI dan pemberian nomor urut baru mulai dari 1."*

### Slide 8 — Implementasi Kode (Cuplikan Inti)
- **Visual:** Screenshot 3 fungsi inti dari `logic_toko.py`:
  1. `tentukan_status_stok()` *(percabangan)*
  2. `cari_barang()` *(Sequential Search)*
  3. `urutkan_barang()` *(Selection Sort)*
- **Catatan pembicara (Kamu):** *"Di fungsi `urutkan_barang()`, kami selalu menyalin list terlebih dahulu dengan `list(data_barang)` agar urutan `Default` tidak ikut rusak saat pengguna kembali ke tampilan awal."*

### Slide 9 — Hasil & Demo Aplikasi Streamlit
- **Visual:** Tempelkan **3 screenshot** dari aplikasi yang sudah jalan:
  1. Tampilan awal (`Default` — 60 item, nomor `1` adalah `AM039`).
  2. Hasil pencarian `"kopi"` (4 barang ditemukan, KPI otomatis ikut menyesuaikan).
  3. Hasil sortir harga jual termurah (nomor `1` otomatis reset menjadi `Indomie Goreng Original`, `Rp 3.500`).
- **Angka KPI keseluruhan:** `60` item | `844` unit terjual | Omzet **Rp 13.038.600** | Profit **Rp 2.204.000** | Nilai Sisa Stok **Rp 11.660.000** | Status: **37** Aman, **17** Menipis, **6** Habis.
- **Catatan pembicara (Teman B):** *"Selain menampilkan tabel, 8 kartu KPI di atas langsung berubah mengikuti hasil pencarian, dan kolom `No` selalu reset mulai dari 1 setiap kali data diurutkan."*

### Slide 10 — Kesimpulan & Saran Pengembangan
- **Kesimpulan:**
  - Aplikasi Aldo Market berhasil mengintegrasikan Python murni (Bab 4–12) dengan antarmuka Streamlit.
  - Sequential Search dan Selection Sort bekerja akurat untuk pencarian dan pengurutan 60 data barang.
  - Pemisahan data mentah dan kolom turunan menjaga akurasi status stok, omzet, dan profit.
- **Saran pengembangan berikutnya:**
  - Menghubungkan data ke file CSV/database SQL agar bisa tambah & edit barang secara permanen.
  - Menambahkan filter rentang tanggal per bulan dan ekspor laporan.
- **Penutup:** Terima kasih & sesi tanya jawab.

### Checklist Akhir Sebelum Presentasi
- Semua 5 tugas resmi sudah lengkap: **Dataset (`DATA_BARANG` di `logic_toko.py`)**, **Pseudocode (Tahap 3 Final)**, **Flowchart (Tahap 4 Final)**, **Code (`logic_toko.py` + `app.py`)**, dan **PPT Presentasi (Tahap 6)**.
- Latih 1 skenario demo langsung di browser: buka default → ketik `"kopi"` → kosongkan pencarian → ubah sortir ke `Harga Jual (Naik)` untuk menunjukkan reset kolom `No`.

Kalau kamu butuh bantuan menyiapkan pertanyaan kemungkinan dari dosen (dan jawaban singkatnya) atau merapikan file dokumen pseudocode untuk dikumpulkan bareng PPT, tinggal bilang saja!