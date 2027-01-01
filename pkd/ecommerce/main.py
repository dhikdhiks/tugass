# Program utama versi terminal (tanpa Streamlit)
from logic_toko import (
    DATA_BARANG,
    OPSI_KATEGORI,
    DAFTAR_BULAN,
    OPSI_STATUS,
    proses_tampilan,
)


# Menampilkan ringkasan KPI dan tabel barang di terminal
def tampilkan_hasil(tabel_tampil, ringkasan):
    print("\n=== RINGKASAN DATA ALDO MARKET ===")
    print(f"Jenis Barang   : {ringkasan['total_jenis_barang']} item")
    print(f"Total Terjual  : {ringkasan['total_terjual']} unit")
    print(f"Total Omzet    : {ringkasan['total_omzet']}")
    print(f"Total Profit   : {ringkasan['total_profit']}")
    print(f"Nilai Sisa Stok: {ringkasan['total_nilai_sisa']}")
    print(f"Status Stok    : {ringkasan['jml_tersedia']} Aman | {ringkasan['jml_menipis']} Menipis | {ringkasan['jml_habis']} Habis")

    print("\n=== DAFTAR BARANG ===")
    if len(tabel_tampil) == 0:
        print("Barang tidak ditemukan. Coba ubah filter atau kata kunci.")
        return

    print(f"{'No':<4} {'Kode':<7} {'Tanggal':<11} {'Nama Barang':<32} {'Kategori':<15} {'Sisa':<5} {'Harga Jual':<11} {'Status'}")
    print("-" * 105)
    for b in tabel_tampil:
        print(
            f"{b['No']:<4} {b['no_barang']:<7} {b['tanggal']:<11} "
            f"{b['nama_barang'][:30]:<32} {b['jenis_barang']:<15} "
            f"{b['stok_aktual']:<5} {b['harga_jual']:<11} {b['status_stok']}"
        )


# Menyimpan kondisi pencarian, filter, dan sortir saat ini
kata_kunci = ""
mode_sort = "Default"
urutan_naik = True
filter_kategori = "Semua"
filter_bulan = "Semua"
filter_status = "Semua"

# Perulangan menu utama
while True:
    tabel_tampil, ringkasan = proses_tampilan(
        DATA_BARANG, kata_kunci, mode_sort, urutan_naik,
        filter_kategori, filter_bulan, filter_status,
    )
    tampilkan_hasil(tabel_tampil, ringkasan)

    print("\n=== MENU ===")
    print("1. Cari barang (No Barang / Nama)")
    print("2. Filter kategori")
    print("3. Filter bulan")
    print("4. Filter status stok")
    print("5. Sortir (Tanggal / Harga / Kategori)")
    print("6. Reset semua filter & pencarian")
    print("0. Keluar")

    pilihan = input("Pilih menu (0-6): ").strip()

    if pilihan == "1":
        kata_kunci = input("Masukkan kata kunci pencarian: ")

    elif pilihan == "2":
        print("Pilihan kategori:", ", ".join(OPSI_KATEGORI))
        inp = input("Ketik kategori (kosongkan untuk Semua): ").strip()
        filter_kategori = inp if inp in OPSI_KATEGORI else "Semua"

    elif pilihan == "3":
        print("Pilihan bulan (01-12) atau Semua:")
        for kode, nama in DAFTAR_BULAN.items():
            print(f"  {kode} = {nama}")
        inp = input("Masukkan kode bulan (misal 08 atau Semua): ").strip()
        filter_bulan = inp if inp in DAFTAR_BULAN else "Semua"

    elif pilihan == "4":
        print("Pilihan status:", ", ".join(OPSI_STATUS))
        inp = input("Ketik status (kosongkan untuk Semua): ").strip()
        filter_status = inp if inp in OPSI_STATUS else "Semua"

    elif pilihan == "5":
        print("Pilih kolom sortir: 1=Tanggal | 2=Harga Jual | 3=Kategori | 4=Default")
        kol = input("Pilih (1-4): ").strip()
        if kol == "1":
            mode_sort = "tanggal"
            arah = input("Arah: 1=Terbaru->Terlama | 2=Terlama->Terbaru: ").strip()
            urutan_naik = arah == "2"
        elif kol == "2":
            mode_sort = "harga_jual"
            arah = input("Arah: 1=Termurah->Termahal | 2=Termahal->Termurah: ").strip()
            urutan_naik = arah == "1"
        elif kol == "3":
            mode_sort = "jenis_barang"
            arah = input("Arah: 1=A-Z | 2=Z-A: ").strip()
            urutan_naik = arah == "1"
        else:
            mode_sort = "Default"
            urutan_naik = True

    elif pilihan == "6":
        kata_kunci = ""
        mode_sort = "Default"
        urutan_naik = True
        filter_kategori = "Semua"
        filter_bulan = "Semua"
        filter_status = "Semua"

    elif pilihan == "0":
        print("Program selesai. Terima kasih!")
        break

    else:
        print("Pilihan tidak valid, silakan masukkan angka 0-6.")
