# Bagian paling atas app.py
import streamlit as st
from logic_toko import (
    DATA_BARANG,
    proses_data,
    hitung_ringkasan,
    cari_barang,
    urutkan_barang,
    beri_nomor_antrian,
)

def format_rupiah(angka):
    """Mengubah angka bulat menjadi format rupiah dengan tanda titik sebagai pemisah ribuan."""
    return f"Rp {angka:,.0f}".replace(",", ".")

# --- PENGATURAN HALAMAN ---
st.set_page_config(page_title="Aldo Market", page_icon="🛒", layout="wide")
st.title("🛒 Aldo Market — Manajemen Stok & Penjualan")
st.caption("Aplikasi Python murni dengan Sequential Search, Selection Sort, dan logika stok otomatis.")

# --- PROSES DATA AWAL ---
data_siap = proses_data(DATA_BARANG)

# --- PANEL KONTROL PENCARIAN & PENGURUTAN ---
kolom_kiri, kolom_tengah, kolom_kanan = st.columns([1.2, 2, 1.5])

with kolom_kiri:
    pilihan_cari = st.selectbox(
        "Cari berdasarkan",
        options=["nama_barang", "no_barang"],
        format_func=lambda x: "Nama Barang" if x == "nama_barang" else "No Barang",
    )

with kolom_tengah:
    kata_kunci = st.text_input(
        "Kata kunci pencarian",
        placeholder="Contoh: kopi, susu, AM039...",
    )

with kolom_kanan:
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

# Pilihan arah urut hanya muncul jika bukan mode Default
urutan_naik = True
if mode_sort != "Default":
    label_naik = "Naik (Terlama / Termurah / A–Z)"
    label_turun = "Turun (Terbaru / Termahal / Z–A)"
    arah = st.radio("Arah pengurutan", options=[label_naik, label_turun], horizontal=True)
    urutan_naik = arah == label_naik

# --- EKSEKUSI SEARCHING, SORTING, RINGKASAN & RESET NOMOR ---
data_hasil = cari_barang(data_siap, kata_kunci, pilihan_cari)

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
kpi6.metric("Stok Tersedia", f"{ringkasan['jml_tersedia']} item")
kpi7.metric("Stok Menipis", f"{ringkasan['jml_menipis']} item")
kpi8.metric("Stok Habis", f"{ringkasan['jml_habis']} item")

# --- TAMPILAN TABEL DATA ---
st.subheader("Daftar Barang Aldo Market")

if len(tabel_tampil) == 0:
    st.warning("Barang tidak ditemukan. Coba kata kunci lain.")
else:
    st.dataframe(tabel_tampil, hide_index=True, use_container_width=True)