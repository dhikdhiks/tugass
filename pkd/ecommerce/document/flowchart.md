## Tahap 4 (Revisi Final): Flowchart Lengkap (Siap Gambar Ulang)

Karena proses upload dan validasi CSV sudah dihapus, alur utama jadi **jauh lebih pendek (cuma 11 langkah!)** sehingga Teman A (Anggota 2) bisa menggambarnya dengan sangat rapi di Draw.io (`diagrams.net`), Lucidchart, atau Canva.

### Legenda Simbol Standar
- **Oval (Terminator):** `Mulai` dan `Selesai`.
- **Jajar Genjang (Input/Output):** Input pengguna dan tampilan hasil.
- **Persegi Panjang (Process):** Perhitungan, inisialisasi, atau pengolahan data.
- **Belah Ketupat (Decision):** Percabangan (`Ya` / `Tidak`).
- **Persegi Panjang Bergaris Samping (Predefined Process):** Pemanggilan fungsi/subprogram.

### Flowchart 1: Alur Utama Program (`ALDO_MARKET`)

| No | Simbol | Teks di Dalam Simbol | Panah Selanjutnya |
| :--- | :--- | :--- | :--- |
| 1 | Oval | **Mulai** | Ke 2 |
| 2 | Persegi Panjang | Siapkan data awal `DATA_BARANG` (60 item) | Ke 3 |
| 3 | Predefined Process | `data_siap` ← `proses_data(DATA_BARANG)` | Ke 4 |
| 4 | Jajar Genjang | Input `kolom_cari`, `kata_kunci`, `mode_sort`, `urutan_naik` | Ke 5 |
| 5 | Predefined Process | `data_hasil` ← `cari_barang(data_siap, kata_kunci, kolom_cari)` | Ke 6 |
| 6 | Belah Ketupat | `mode_sort != "Default"`? | **Ya** → 7 \| **Tidak** → 8 |
| 7 | Predefined Process | `data_hasil` ← `urutkan_barang(data_hasil, mode_sort, urutan_naik)` | Ke 8 |
| 8 | Predefined Process | `ringkasan` ← `hitung_ringkasan(data_hasil)` | Ke 9 |
| 9 | Predefined Process | `tabel_tampil` ← `beri_nomor_tampilan(data_hasil)` | Ke 10 |
| 10 | Belah Ketupat | `panjang(tabel_tampil) == 0`? | **Ya** → 11 \| **Tidak** → 12 |
| 11 | Jajar Genjang | Tampilkan KPI & pesan "Barang tidak ditemukan" | Ke 13 |
| 12 | Jajar Genjang | Tampilkan kartu KPI & `tabel_tampil` | Ke 13 |
| 13 | Oval | **Selesai** | — |

### Flowchart 2: Subprogram `tentukan_status_stok(stok_aktual)`

| No | Simbol | Teks di Dalam Simbol | Panah Selanjutnya |
| :--- | :--- | :--- | :--- |
| 1 | Oval | **Mulai** (`stok_aktual`) | Ke 2 |
| 2 | Belah Ketupat | `stok_aktual == 0`? | **Ya** → 3 \| **Tidak** → 4 |
| 3 | Persegi Panjang | `status` ← `"Habis"` | Ke 7 |
| 4 | Belah Ketupat | `stok_aktual <= 10`? | **Ya** → 5 \| **Tidak** → 6 |
| 5 | Persegi Panjang | `status` ← `"Menipis"` | Ke 7 |
| 6 | Persegi Panjang | `status` ← `"Tersedia"` | Ke 7 |
| 7 | Jajar Genjang | Kembalikan `status` | Ke 8 |
| 8 | Oval | **Selesai** | — |

### Flowchart 3: Subprogram `cari_barang` (Sequential Search)

| No | Simbol | Teks di Dalam Simbol | Panah Selanjutnya |
| :--- | :--- | :--- | :--- |
| 1 | Oval | **Mulai** (`data_barang, kata_kunci, kolom_cari`) | Ke 2 |
| 2 | Persegi Panjang | `kata_bersih` ← huruf kecil & hapus spasi pinggir | Ke 3 |
| 3 | Belah Ketupat | `kata_bersih == ""`? | **Ya** → 4 \| **Tidak** → 5 |
| 4 | Jajar Genjang | Kembalikan salinan `data_barang` | Ke 11 |
| 5 | Persegi Panjang | `hasil` ← `[]`, `i` ← `0` | Ke 6 |
| 6 | Belah Ketupat | `i < panjang(data_barang)`? | **Ya** → 7 \| **Tidak** → 10 |
| 7 | Belah Ketupat | `kata_bersih` ada di `data_barang[i][kolom_cari]` (huruf kecil)? | **Ya** → 8 \| **Tidak** → 9 |
| 8 | Persegi Panjang | Tambahkan `data_barang[i]` ke `hasil` | Ke 9 |
| 9 | Persegi Panjang | `i` ← `i + 1` | Kembali ke 6 |
| 10 | Jajar Genjang | Kembalikan `hasil` | Ke 11 |
| 11 | Oval | **Selesai** | — |

### Flowchart 4: Subprogram `urutkan_barang` (Selection Sort)

| No | Simbol | Teks di Dalam Simbol | Panah Selanjutnya |
| :--- | :--- | :--- | :--- |
| 1 | Oval | **Mulai** (`data_barang, kolom_urut, urutan_naik`) | Ke 2 |
| 2 | Persegi Panjang | `salinan` ← salin `data_barang`, `n` ← `panjang(salinan)`, `i` ← `0` | Ke 3 |
| 3 | Belah Ketupat | `i < n - 1`? | **Ya** → 4 \| **Tidak** → 12 |
| 4 | Persegi Panjang | `indeks_target` ← `i`, `j` ← `i + 1` | Ke 5 |
| 5 | Belah Ketupat | `j < n`? | **Ya** → 6 \| **Tidak** → 9 |
| 6 | Belah Ketupat | (Naik & `salinan[j] < target`) atau (Turun & `salinan[j] > target`)? | **Ya** → 7 \| **Tidak** → 8 |
| 7 | Persegi Panjang | `indeks_target` ← `j` | Ke 8 |
| 8 | Persegi Panjang | `j` ← `j + 1` | Kembali ke 5 |
| 9 | Belah Ketupat | `indeks_target != i`? | **Ya** → 10 \| **Tidak** → 11 |
| 10 | Persegi Panjang | Tukar `salinan[i]` dan `salinan[indeks_target]` | Ke 11 |
| 11 | Persegi Panjang | `i` ← `i + 1` | Kembali ke 3 |
| 12 | Jajar Genjang | Kembalikan `salinan` | Ke 13 |
| 13 | Oval | **Selesai** | — |

Ketik **"Lanjut"** untuk masuk ke **Tahap 5A (Kode `data_barang.py` & `logika_toko.py` — Versi Tanpa CSV)** dengan format **Kode → Penjelasan → Alur & Cara Kerja** per blok.