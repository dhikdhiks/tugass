# Kumpulan Tugas Pemrograman

Repositori ini berisi kumpulan kode tugas dari berbagai mata kuliah pemrograman (mayoritas menggunakan **Python**).

---

<p align="center">
  <img src="https://i.ibb.co.com/hxhtDt78/images-4.jpg" alt="Tampilan aplikasi" width="500" />
</p>


## Opsi 1: Download Langsung (Tanpa Install Git - Paling Mudah)

Kalau kamu hanya ingin mengambil filenya tanpa ribet install Git:
1. Klik tombol hijau **`<> Code`** di bagian atas halaman ini.
2. Pilih **`Download ZIP`**.
3. Cari file `.zip` di folder **Downloads** kamu, klik kanan lalu pilih **Extract All...**.
4. Buka folder hasil ekstrak menggunakan **VS Code**.

---

## Opsi 2: Menggunakan Git di Windows (Direkomendasikan)

### Langkah 1: Install Git di Windows
1. Buka [git-scm.com/download/win](https://git-scm.com/download/win) dan download installer (**64-bit Git for Windows Setup**).
2. Jalankan file installer-nya, lalu klik **Next** terus sampai selesai (pengaturan bawaan sudah aman).
3. Untuk memastikan Git sudah terpasang, buka **Command Prompt (CMD)** atau **PowerShell**, lalu ketik:
   ```cmd
   git --version
### Langkah 2: Clone (Menyalin) Repositori Ini
1. Buka **File Explorer**, masuk ke folder tempat kamu ingin menyimpan tugas (misalnya di `Documents` atau `D:\Kuliah`).
2. Klik kanan di area kosong dalam folder tersebut, lalu pilih **Open in Terminal** (atau ketik `cmd` di *address bar* File Explorer lalu tekan **Enter**).
3. Jalankan perintah berikut untuk menyalin seluruh isi repositori ini:
   ```cmd
   git clone <URL_REPOSITORY_KAMU>
   ```
4. Masuk ke dalam folder hasil *clone*:
   ```cmd
   cd tugas
   ```

*(Catatan: Kalau nanti ada update tugas baru di GitHub ini, kamu tidak perlu `git clone` ulang. Cukup buka terminal di dalam folder `tugas` lalu ketik `git pull`).*

---

## Cara Menjalankan Kode Python di Windows

1. Buka folder tugas yang diinginkan di **VS Code**.
2. Buka terminal di VS Code dengan menekan tombol **`Ctrl + ~`** (atau menu **Terminal > New Terminal**).
3. *(Opsional tapi disarankan)* Buat dan aktifkan **Virtual Environment**:
   ```cmd
   python -m venv .venv
   .venv\Scripts\activate
   ```
   *(Jika berhasil, akan muncul tulisan `(.venv)` di sebelah kiri baris terminal).*
4. **Install library** yang dibutuhkan (jika di dalam folder tugas tersebut ada file `requirements.txt`):
   ```cmd
   pip install -r requirements.txt
   ```
5. **Jalankan program:**
   * **File `.py`:** Ketik `python nama_file.py` di terminal, atau klik tombol **Play (▶)** di pojok kanan atas VS Code.
   * **File `.ipynb`:** Buka file-nya di VS Code, pilih kernel `.venv`, lalu klik **Run All**.

---

## Bonus: Cara Pakai Git untuk Proyek Tugas Kamu Sendiri (`git init`)

Jika kamu ingin menyimpan tugasmu sendiri ke GitHub:

1. **Atur nama dan email Git** (cukup dilakukan 1 kali seumur hidup di laptop kamu):
   ```cmd
   git config --global user.name "Nama Kamu"
   git config --global user.email "emailkamu@gmail.com"
   ```
2. **Inisialisasi Git** di dalam folder proyek tugas kamu:
   ```cmd
   git init
   ```
3. **Simpan perubahan ke Git (Commit):**
   ```cmd
   git add .
   git commit -m "Menambahkan tugas pertama"
   ```
4. **Upload ke GitHub:** Buat repositori baru di GitHub, lalu jalankan perintah yang muncul di halaman GitHub (biasanya seperti ini):
   ```cmd
   git branch -M main
   git remote add origin [https://github.com/username/nama-repo.git](https://github.com/username/nama-repo.git)
   git push -u origin main
   ```