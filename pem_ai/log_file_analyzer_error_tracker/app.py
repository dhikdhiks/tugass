detik = 10
#Bagian 1: Menyusun aplikasi_utama.py (Penghasil Log & Error Nyata)

#Langkah 1.1 — Membuat Fungsi Perekam Log
def catat_log(level, modul, pesan):
    global detik
    waktu = f"2026-12-11 21:45:{detik:02d}"
    detik += 1
    baris = f"{waktu} | {level} | {modul} | {pesan}\n"
    with open("app.log", "a", encoding="utf-8") as file:
        file.write(baris)

#Langkah 1.2 — Mengosongkan Log Lama & Mencatat Aktivitas Awal
with open("app.log", "w", encoding="utf-8") as file:
    file.write("")

catat_log("INFO", "SistemUtama", "Aplikasi kasir dijalankan")

stok = 2
if stok < 5:
    catat_log("WARNING", "Gudang", f"Stok barang menipis: {stok} item tersisa")

#Langkah 1.3 — Memicu & Menangkap 4 Error Asli Python

try:
    rata_rata = 5000 / 0 
except ZeroDivisionError as err:
    catat_log("ERROR", "KasirHitung", f"ZeroDivisionError: {err}")
try:
    harga = int("lima_puluh_ribu")
except ValueError as err:
    catat_log("ERROR", "InputHarga", f"ValueError: {err}")
try:
    with open("data_pelanggan.txt", "r", encoding="utf-8") as f:
        isi = f.read()
except FileNotFoundError as err:
    catat_log("ERROR", "DatabaseFile", f"FileNotFoundError: {err}")
try:
    rata_rata_2 = 100000/0
except ZeroDivisionError as err:    
    catat_log("ERROR", "KasirHitung", f"ZeroDivisionError: {err}")
catat_log("INFO", "SistemUtama", "Aplikasi kasir selesai dijalankan")
print("Log & Error telah dicatat di app.log. Silakan jalankan log_analyzer.py untuk menganalisisnya.")


