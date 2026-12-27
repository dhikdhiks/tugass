import streamlit as st
from logic_toko import (
    DATA_BARANG,
    DAFTAR_BULAN,
    OPSI_STATUS,
    ambil_daftar_kategori,
    proses_tampilan,
)

# --- PENGATURAN HALAMAN ---
st.set_page_config(page_title="Aldo Market", page_icon="🛒", layout="wide")
st.title("🛒 Aldo Market — Manajemen Stok & Penjualan")
st.caption("Seluruh logika ada di logic_toko.py; Streamlit hanya untuk tampilan.")

# --- BARIS 1: SEARCH & SORTIR ---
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

# --- BARIS 2: FILTER ---
f1, f2, f3 = st.columns(3)

with f1:
    filter_kategori = st.selectbox("Filter Kategori", options=ambil_daftar_kategori(DATA_BARANG))
with f2:
    filter_bulan = st.selectbox(
        "Filter Bulan",
        options=list(DAFTAR_BULAN.keys()),
        format_func=lambda x: DAFTAR_BULAN[x],
    )
with f3:
    filter_status = st.selectbox("Filter Status Stok", options=OPSI_STATUS)

# --- PANGGIL SATU FUNGSI UTAMA ---
tabel_tampil, ringkasan = proses_tampilan(
    DATA_BARANG, kata_kunci, mode_sort, urutan_naik,
    filter_kategori, filter_bulan, filter_status,
)

# --- TAMPILAN KPI ---
st.subheader("Ringkasan Data yang Ditampilkan")
kpi1, kpi2, kpi3, kpi4 = st.columns(4)
kpi1.metric("Jenis Barang", f"{ringkasan['total_jenis_barang']} item")
kpi2.metric("Total Terjual", f"{ringkasan['total_terjual']} unit")
kpi3.metric("Total Omzet", ringkasan["total_omzet"])
kpi4.metric("Total Profit", ringkasan["total_profit"])

kpi5, kpi6, kpi7, kpi8 = st.columns(4)
kpi5.metric("Nilai Sisa Stok", ringkasan["total_nilai_sisa"])
kpi6.metric("Stock Aman", f"{ringkasan['jml_tersedia']} item")
kpi7.metric("Stock Menipis", f"{ringkasan['jml_menipis']} item")
kpi8.metric("Habis", f"{ringkasan['jml_habis']} item")

# --- TAMPILAN TABEL ---
st.subheader("Daftar Barang Aldo Market")
if len(tabel_tampil) == 0:
    st.warning("Barang tidak ditemukan. Coba ubah filter atau kata kunci pencarian.")
else:
    st.dataframe(tabel_tampil, hide_index=True, use_container_width=True)
