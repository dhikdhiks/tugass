import streamlit as st
from logic_toko import (
    DATA_BARANG,
    proses_data,
    ambil_daftar_kategori,
    filter_barang,
    cari_barang,
    urutkan_barang,
    hitung_ringkasan,
    beri_nomor_antrian,
)


def format_rupiah(angka):
    """Mengubah angka bulat menjadi format rupiah dengan titik ribuan."""
    return f"Rp {angka:,.0f}".replace(",", ".")


DAFTAR_BULAN = {
    "Semua": "Semua Bulan",
    "01": "Januari",
    "02": "Februari",
    "03": "Maret",
    "04": "April",
    "05": "Mei",
    "06": "Juni",
    "07": "Juli",
    "08": "Agustus",
    "09": "September",
    "10": "Oktober",
    "11": "November",
    "12": "Desember",
}

# --- PENGATURAN HALAMAN ---
st.set_page_config(page_title="Aldo Market", page_icon="🛒", layout="wide")
st.title("🛒 Aldo Market — Manajemen Stok & Penjualan")
st.caption("Aplikasi Python murni dengan Filter, Sequential Search, Selection Sort, dan logika stok otomatis.")

# --- PROSES DATA AWAL ---
data_siap = proses_data(DATA_BARANG)
daftar_kategori = ["Semua"] + ambil_daftar_kategori(data_siap)

# --- BARIS 1: SEARCH LANGSUNG & SORTIR ---
kolom_cari, kolom_sort = st.columns([2, 1.5])

with kolom_cari:
    kata_kunci = st.text_input(
        "Cari barang (No Barang atau Nama Barang)",
        placeholder="Contoh: AM039, kopi, susu...",
    )

with kolom_sort:
    mode_sort = st.selectbox(
        "Urutkan berdasarkan",
        options=["Default", "tanggal", "harga_jual", "jenis_barang"],
        format_func=lambda x: {
            "Default": "Default (Acak)",
            "tanggal": "Tanggal",
            "harga_jual": "Harga Jual",
            "jenis_barang": "Kategori (Jenis Barang)",
        }[x],
    )

# Pilihan arah sortir menyesuaikan kolom yang dipilih
urutan_naik = True
if mode_sort == "tanggal":
    arah = st.radio("Arah pengurutan", ["Terbaru → Terlama", "Terlama → Terbaru"], horizontal=True)
    urutan_naik = arah == "Terlama → Terbaru"
elif mode_sort == "harga_jual":
    arah = st.radio("Arah pengurutan", ["Termurah → Termahal", "Termahal → Termurah"], horizontal=True)
    urutan_naik = arah == "Termurah → Termahal"
elif mode_sort == "jenis_barang":
    arah = st.radio("Arah pengurutan", ["A–Z", "Z–A"], horizontal=True)
    urutan_naik = arah == "A–Z"

# --- BARIS 2: FILTER (KATEGORI, BULAN, STATUS STOK) ---
f1, f2, f3 = st.columns(3)

with f1:
    filter_kategori = st.selectbox("Filter Kategori", options=daftar_kategori)

with f2:
    filter_bulan = st.selectbox(
        "Filter Bulan",
        options=list(DAFTAR_BULAN.keys()),
        format_func=lambda x: DAFTAR_BULAN[x],
    )

with f3:
    filter_status = st.selectbox(
        "Filter Status Stok",
        options=["Semua", "Stock Aman", "Stock Menipis", "Habis"],
    )

# --- EKSEKUSI FILTER, SEARCH, SORT, KPI & RESET NOMOR ---
data_hasil = filter_barang(data_siap, filter_kategori, filter_bulan, filter_status)
data_hasil = cari_barang(data_hasil, kata_kunci)

if mode_sort != "Default":
    data_hasil = urutkan_barang(data_hasil, mode_sort, urutan_naik)

ringkasan = hitung_ringkasan(data_hasil)
tabel_tampil = beri_nomor_antrian(data_hasil)

# --- TAMPILAN KARTU RINGKASAN (KPI) ---
st.subheader("Ringkasan Data yang Ditampilkan")
kpi1, kpi2, kpi3, kpi4 = st.columns(4)
kpi1.metric("Jenis Barang", f"{ringkasan['total_jenis_barang']} item")
kpi2.metric("Total Terjual", f"{ringkasan['total_terjual']} unit")
kpi3.metric("Total Omzet", format_rupiah(ringkasan["total_omzet"]))
kpi4.metric("Total Profit", format_rupiah(ringkasan["total_profit"]))

kpi5, kpi6, kpi7, kpi8 = st.columns(4)
kpi5.metric("Nilai Sisa Stok", format_rupiah(ringkasan["total_nilai_sisa"]))
kpi6.metric("Stock Aman", f"{ringkasan['jml_tersedia']} item")
kpi7.metric("Stock Menipis", f"{ringkasan['jml_menipis']} item")
kpi8.metric("Habis", f"{ringkasan['jml_habis']} item")

# --- TAMPILAN TABEL DATA ---
st.subheader("Daftar Barang Aldo Market")

if len(tabel_tampil) == 0:
    st.warning("Barang tidak ditemukan. Coba ubah filter atau kata kunci pencarian.")
else:
    st.dataframe(tabel_tampil, hide_index=True, use_container_width=True)
