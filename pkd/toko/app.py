import csv
import os
import streamlit as st

FILE_CSV = "toko.csv"
KOLOM_CSV = ["kode_barang", "nama_barang", "kategori", "harga", "stok"]


# ==========================================
# BAGIAN 1: PENGELOLAAN FILE CSV (MODUL CSV BAWAAN)
# ==========================================
def bersihkan_angka(nilai):
    if nilai is None:
        return 0
    if isinstance(nilai, (int, float)):
        return int(nilai)
    # Mengambil digit angka saja jika tertulis seperti "Rp 185.000"
    teks_angka = ""
    for karakter in str(nilai):
        if karakter.isdigit():
            teks_angka += karakter
    return int(teks_angka) if teks_angka != "" else 0


def muat_data():
    if not os.path.exists(FILE_CSV):
        st.error(f"File '{FILE_CSV}' tidak ditemukan. Pastikan berada satu folder dengan app.py.")
        return []

    data_list = []
    with open(FILE_CSV, mode="r", encoding="utf-8", newline="") as file:
        # Deteksi otomatis pemisah koma (,) atau titik koma (;) dari Excel
        baris_awal = file.readline()
        pemisah = ";" if ";" in baris_awal else ","
        file.seek(0)

        pembaca = csv.DictReader(file, delimiter=pemisah)
        for baris in pembaca:
            # Lewati baris kosong jika ada
            if not baris.get("kode_barang"):
                continue

            data_list.append({
                "kode_barang": baris["kode_barang"].strip(),
                "nama_barang": baris["nama_barang"].strip(),
                "kategori": baris["kategori"].strip(),
                "harga": bersihkan_angka(baris["harga"]),
                "stok": bersihkan_angka(baris["stok"]),
            })

    return data_list


def simpan_data(data_list):
    with open(FILE_CSV, mode="w", encoding="utf-8", newline="") as file:
        penulis = csv.DictWriter(file, fieldnames=KOLOM_CSV)
        penulis.writeheader()
        for item in data_list:
            # Hanya menulis 5 kolom utama ke CSV
            penulis.writerow({
                "kode_barang": item["kode_barang"],
                "nama_barang": item["nama_barang"],
                "kategori": item["kategori"],
                "harga": item["harga"],
                "stok": item["stok"],
            })


# ==========================================
# BAGIAN 2: LOOP & IF-ELIF-ELSE (STATUS STOK)
# ==========================================
def beri_status_stok(data_list):
    hasil = []
    for item in data_list:
        barang = item.copy()
        stok = barang["stok"]

        if stok == 0:
            barang["status_stok"] = "Habis"
        elif stok < 5:
            barang["status_stok"] = "Menipis"
        else:
            barang["status_stok"] = "Aman"

        hasil.append(barang)
    return hasil


# ==========================================
# BAGIAN 3: SEARCHING (LINEAR SEARCH)
# ==========================================
def cari_produk(data_list, kata_kunci, kategori_pilihan):
    hasil_cari = []
    kata_kunci = kata_kunci.lower().strip()

    for item in data_list:
        cocok_kategori = (kategori_pilihan == "Semua") or (item["kategori"] == kategori_pilihan)
        cocok_teks = (
            kata_kunci == ""
            or kata_kunci in item["nama_barang"].lower()
            or kata_kunci in item["kode_barang"].lower()
        )

        if cocok_kategori and cocok_teks:
            hasil_cari.append(item)

    return hasil_cari


# ==========================================
# BAGIAN 4: SORTING (BUBBLE SORT)
# ==========================================
def urutkan_produk(data_list, kriteria, urutan_menaik=True):
    data = data_list.copy()
    n = len(data)

    for i in range(n):
        for j in range(0, n - i - 1):
            kiri = data[j][kriteria]
            kanan = data[j + 1][kriteria]

            if isinstance(kiri, str):
                kiri = kiri.lower()
                kanan = kanan.lower()

            if urutan_menaik:
                perlu_tukar = kiri > kanan
            else:
                perlu_tukar = kiri < kanan

            if perlu_tukar:
                data[j], data[j + 1] = data[j + 1], data[j]

    return data


# ==========================================
# BAGIAN 5: KALKULASI TRANSAKSI & DISKON
# ==========================================
def hitung_transaksi(keranjang, is_member, kode_promo):
    subtotal = 0
    total_qty = 0

    for item in keranjang:
        subtotal += item["harga"] * item["qty"]
        total_qty += item["qty"]

    # Percabangan diskon bertingkat
    if subtotal >= 1000000:
        persen_diskon = 0.15
        info_diskon = "Diskon Belanja >= Rp 1.000.000 (15%)"
    elif subtotal >= 500000:
        persen_diskon = 0.10
        info_diskon = "Diskon Belanja >= Rp 500.000 (10%)"
    elif subtotal >= 200000:
        persen_diskon = 0.05
        info_diskon = "Diskon Belanja >= Rp 200.000 (5%)"
    else:
        persen_diskon = 0.0
        info_diskon = "Belum memenuhi syarat diskon minimum (Rp 200.000)"

    diskon_belanja = int(subtotal * persen_diskon)
    diskon_member = int(subtotal * 0.05) if is_member else 0

    kode_bersih = kode_promo.strip().upper()
    if kode_bersih == "HEMAT15" and subtotal >= 100000:
        potongan_voucher = 15000
        pesan_voucher = "Voucher HEMAT15 aktif (-Rp 15.000)"
    elif kode_bersih == "":
        potongan_voucher = 0
        pesan_voucher = ""
    else:
        potongan_voucher = 0
        pesan_voucher = "Voucher tidak valid atau belanja kurang dari Rp 100.000"

    total_akhir = max(0, subtotal - diskon_belanja - diskon_member - potongan_voucher)

    return {
        "total_qty": total_qty,
        "subtotal": subtotal,
        "diskon_belanja": diskon_belanja,
        "info_diskon": info_diskon,
        "diskon_member": diskon_member,
        "potongan_voucher": potongan_voucher,
        "pesan_voucher": pesan_voucher,
        "total_akhir": total_akhir,
    }


# ==========================================
# BAGIAN 6: ANTARMUKA PENGGUNA (STREAMLIT)
# ==========================================
st.set_page_config(page_title="Sistem Kasir & Inventaris TechMart", layout="wide")

if "keranjang" not in st.session_state:
    st.session_state.keranjang = []
if "struk_terakhir" not in st.session_state:
    st.session_state.struk_terakhir = None

st.title("Sistem Manajemen Inventaris & Kasir TechMart")
st.caption("Aplikasi Pengelolaan Stok, Pencarian, Pengurutan, dan Transaksi Diskon (Pure Python + Streamlit)")

data_mentah = muat_data()
if len(data_mentah) == 0:
    st.stop()

data_lengkap = beri_status_stok(data_mentah)

# Hitung ringkasan KPI menggunakan loop dasar
total_unit = 0
jumlah_menipis_habis = 0
total_nilai_aset = 0

for item in data_lengkap:
    total_unit += item["stok"]
    total_nilai_aset += item["harga"] * item["stok"]
    if item["stok"] < 5:
        jumlah_menipis_habis += 1

col_m1, col_m2, col_m3, col_m4 = st.columns(4)
col_m1.metric("Jenis Produk", f"{len(data_lengkap)} Item")
col_m2.metric("Total Unit Stok", f"{total_unit} Unit")
col_m3.metric("Stok Menipis / Habis", f"{jumlah_menipis_habis} Item")
col_m4.metric("Total Nilai Aset", f"Rp {total_nilai_aset:,.0f}")

st.divider()

tab_katalog, tab_kasir, tab_tambah = st.tabs([
    "Katalog & Pencarian",
    "Kasir & Diskon",
    "Tambah Produk Baru"
])

# ------------------------------------------
# TAB 1: KATALOG, SEARCHING, & SORTING
# ------------------------------------------
with tab_katalog:
    st.subheader("Daftar Inventaris Barang")

    # Mengumpulkan kategori unik secara manual menggunakan loop
    kategori_unik = []
    for item in data_lengkap:
        if item["kategori"] not in kategori_unik:
            kategori_unik.append(item["kategori"])
    kategori_unik.sort()
    daftar_kategori = ["Semua"] + kategori_unik

    col1, col2, col3 = st.columns([2, 1, 1])
    with col1:
        keyword = st.text_input("Cari Nama atau Kode Barang", placeholder="Contoh: Mouse atau BRG04")
    with col2:
        kategori_dipilih = st.selectbox("Filter Kategori", daftar_kategori)
    with col3:
        opsi_urut = st.selectbox(
            "Urutkan Berdasarkan",
            [
                "Kode (A - Z)",
                "Nama (A - Z)",
                "Harga Termurah",
                "Harga Termahal",
                "Stok Tersedikit",
                "Stok Terbanyak",
            ],
        )

    hasil_filter = cari_produk(data_lengkap, keyword, kategori_dipilih)

    if opsi_urut == "Kode (A - Z)":
        hasil_urut = urutkan_produk(hasil_filter, "kode_barang", True)
    elif opsi_urut == "Nama (A - Z)":
        hasil_urut = urutkan_produk(hasil_filter, "nama_barang", True)
    elif opsi_urut == "Harga Termurah":
        hasil_urut = urutkan_produk(hasil_filter, "harga", True)
    elif opsi_urut == "Harga Termahal":
        hasil_urut = urutkan_produk(hasil_filter, "harga", False)
    elif opsi_urut == "Stok Tersedikit":
        hasil_urut = urutkan_produk(hasil_filter, "stok", True)
    else:
        hasil_urut = urutkan_produk(hasil_filter, "stok", False)

    if len(hasil_urut) == 0:
        st.warning("Produk tidak ditemukan untuk kata kunci atau filter tersebut.")
    else:
        st.write(f"Menampilkan **{len(hasil_urut)}** produk:")
        # Streamlit menerima list of dict secara langsung tanpa pandas
        st.dataframe(hasil_urut, use_container_width=True, hide_index=True)

# ------------------------------------------
# TAB 2: SIMULASI KASIR & DISKON
# ------------------------------------------
with tab_kasir:
    col_kiri, col_kanan = st.columns([1.2, 1])

    with col_kiri:
        st.subheader("Pilih Barang Belanja")

        barang_tersedia = []
        pilihan_label = []
        for item in data_lengkap:
            if item["stok"] > 0:
                barang_tersedia.append(item)
                pilihan_label.append(
                    f"{item['kode_barang']} - {item['nama_barang']} (Rp {item['harga']:,.0f} | Stok: {item['stok']})"
                )

        if len(barang_tersedia) == 0:
            st.warning("Semua stok barang sedang habis.")
        else:
            item_terpilih_str = st.selectbox("Produk Tersedia", pilihan_label)
            kode_terpilih = item_terpilih_str.split(" - ")[0]

            produk_obj = None
            for b in barang_tersedia:
                if b["kode_barang"] == kode_terpilih:
                    produk_obj = b
                    break

            qty_beli = st.number_input("Jumlah Beli", min_value=1, max_value=produk_obj["stok"], value=1)

            if st.button("Tambah ke Keranjang"):
                sudah_ada = False
                for item_keranjang in st.session_state.keranjang:
                    if item_keranjang["kode_barang"] == produk_obj["kode_barang"]:
                        if item_keranjang["qty"] + qty_beli <= produk_obj["stok"]:
                            item_keranjang["qty"] += qty_beli
                            st.success(f"Jumlah {produk_obj['nama_barang']} diperbarui.")
                        else:
                            st.warning("Total jumlah di keranjang melebihi stok tersedia!")
                        sudah_ada = True
                        break

                if not sudah_ada:
                    st.session_state.keranjang.append({
                        "kode_barang": produk_obj["kode_barang"],
                        "nama_barang": produk_obj["nama_barang"],
                        "harga": produk_obj["harga"],
                        "qty": qty_beli,
                    })
                    st.success(f"{produk_obj['nama_barang']} ditambahkan ke keranjang.")

        st.markdown("### Isi Keranjang Belanja")
        if len(st.session_state.keranjang) == 0:
            st.info("Keranjang masih kosong.")
        else:
            tabel_keranjang = []
            for k in st.session_state.keranjang:
                tabel_keranjang.append({
                    "Kode": k["kode_barang"],
                    "Nama Barang": k["nama_barang"],
                    "Harga Satuan": k["harga"],
                    "Qty": k["qty"],
                    "Subtotal": k["harga"] * k["qty"],
                })
            st.dataframe(tabel_keranjang, use_container_width=True, hide_index=True)

            if st.button("Kosongkan Keranjang"):
                st.session_state.keranjang = []
                st.rerun()

    with col_kanan:
        st.subheader("Rincian Diskon & Pembayaran")
        is_member = st.checkbox("Pelanggan Member Toko (Tambahan Diskon 5%)")
        kode_promo = st.text_input("Kode Voucher Promo", placeholder="Coba ketik: HEMAT15")

        if len(st.session_state.keranjang) > 0:
            ringkasan = hitung_transaksi(st.session_state.keranjang, is_member, kode_promo)

            st.write(f"**Total Item:** {ringkasan['total_qty']} pcs")
            st.write(f"**Subtotal:** Rp {ringkasan['subtotal']:,.0f}")
            st.write(f"**Diskon Belanja:** -Rp {ringkasan['diskon_belanja']:,.0f} ({ringkasan['info_diskon']})")

            if is_member:
                st.write(f"**Diskon Member (5%):** -Rp {ringkasan['diskon_member']:,.0f}")

            if ringkasan["pesan_voucher"]:
                if ringkasan["potongan_voucher"] > 0:
                    st.success(ringkasan["pesan_voucher"])
                else:
                    st.warning(ringkasan["pesan_voucher"])

            st.markdown(f"### Total Bayar: Rp {ringkasan['total_akhir']:,.0f}")

            uang_bayar = st.number_input("Uang Tunai Diterima (Rp)", min_value=0, step=10000)

            if st.button("Proses Pembayaran", type="primary"):
                if uang_bayar < ringkasan["total_akhir"]:
                    kurang = ringkasan["total_akhir"] - uang_bayar
                    st.error(f"Uang pembayaran kurang Rp {kurang:,.0f}!")
                else:
                    kembalian = uang_bayar - ringkasan["total_akhir"]

                    # Update stok menggunakan nested loop
                    for item_beli in st.session_state.keranjang:
                        for item_stok in data_mentah:
                            if item_stok["kode_barang"] == item_beli["kode_barang"]:
                                item_stok["stok"] -= item_beli["qty"]

                    simpan_data(data_mentah)
                    st.session_state.struk_terakhir = {
                        "total_akhir": ringkasan["total_akhir"],
                        "uang_bayar": uang_bayar,
                        "kembalian": kembalian,
                        "hemat": ringkasan["subtotal"] - ringkasan["total_akhir"],
                    }
                    st.session_state.keranjang = []
                    st.rerun()

        if st.session_state.struk_terakhir is not None:
            struk = st.session_state.struk_terakhir
            st.success(
                f"Transaksi Berhasil! | Total: Rp {struk['total_akhir']:,.0f} | "
                f"Tunai: Rp {struk['uang_bayar']:,.0f} | Kembalian: Rp {struk['kembalian']:,.0f} "
                f"(Total Hemat: Rp {struk['hemat']:,.0f})"
            )

# ------------------------------------------
# TAB 3: TAMBAH DATA BARANG KE CSV
# ------------------------------------------
with tab_tambah:
    st.subheader("Tambah Produk Baru ke Dataset")
    with st.form("form_tambah_barang"):
        kode_baru = st.text_input("Kode Barang", placeholder="Contoh: BRG13").strip().upper()
        nama_baru = st.text_input("Nama Barang", placeholder="Contoh: Kabel HDMI 2 Meter").strip()
        kategori_baru = st.selectbox("Kategori", ["Periferal", "Penyimpanan", "Audio", "Aksesoris", "Display"])
        harga_baru = st.number_input("Harga Satuan (Rp)", min_value=1000, step=5000, value=50000)
        stok_baru = st.number_input("Stok Awal", min_value=0, step=1, value=10)

        submit_baru = st.form_submit_button("Simpan ke toko.csv")

        if submit_baru:
            if kode_baru == "" or nama_baru == "":
                st.error("Kode barang dan nama barang wajib diisi.")
            else:
                duplikat = False
                for item in data_mentah:
                    if item["kode_barang"].upper() == kode_baru:
                        duplikat = True
                        break

                if duplikat:
                    st.error(f"Kode barang '{kode_baru}' sudah terdaftar!")
                else:
                    data_mentah.append({
                        "kode_barang": kode_baru,
                        "nama_barang": nama_baru,
                        "kategori": kategori_baru,
                        "harga": int(harga_baru),
                        "stok": int(stok_baru),
                    })
                    simpan_data(data_mentah)
                    st.success(f"Produk '{nama_baru}' berhasil disimpan ke {FILE_CSV}!")
                    st.rerun()