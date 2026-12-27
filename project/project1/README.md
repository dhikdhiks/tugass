# Program Deteksi Jumlah Jari (1 - 10) Menggunakan Kamera

Program Python untuk mendeteksi dan menghitung jumlah angka dari jari tangan (1 sampai 10) secara real-time melalui kamera webcam menggunakan **OpenCV** dan **MediaPipe**.

## Fitur Utama
1. **Deteksi 1 s.d. 10 Jari:**
   - 1 Tangan: Menghitung angka **1 - 5**.
   - 2 Tangan: Menghitung angka **6 - 10** (atau kombinasi lainnya hingga 10).
2. **Visualisasi Interaktif (HUD Modern):**
   - Kartu angka besar di bagian atas menunjukkan jumlah total jari.
   - Bounding box dan skeleton tangan dengan efek warna modern.
   - Titik ujung jari berwarna **Hijau Menyala** jika jari terbuka, dan **Abu-abu** jika terlipat.
   - Menampilkan rincian jari terbuka per tangan (misal: Jempol, Telunjuk).
3. **Stabilisasi Pengukuran:**
   - Menggunakan smoothing buffer untuk mencegah angka berkedip/flicker saat tangan bergerak.
4. **Fitur Screenshot:**
   - Tekan tombol `s` untuk menyimpan tangkapan layar langsung ke folder `screenshots/`.
5. **Tombol Keluar:**
   - Tekan `q` atau tombol `ESC` untuk menutup program dengan aman.

---

## Cara Menjalankan

Buka terminal di direktori proyek ini, lalu jalankan:

```bash
# Menggunakan virtual environment yang sudah disiapkan:
./venv/bin/python3 finger_counter.py
```

Atau jika virtual environment sudah diaktifkan:
```bash
source venv/bin/activate
python finger_counter.py
```

---

## Kontrol Keyboard
| Tombol | Aksi |
|---|---|
| `Q` / `ESC` | Keluar dari aplikasi |
| `S` | Mengambil screenshot dan menyimpannya di folder `screenshots/` |
