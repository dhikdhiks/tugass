DATA_BARANG <- [
    {
        no_barang: "AM039",
        tanggal: "2026-08-21",
        nama_barang: "Pewangi Pakaian Molto 720ml",
        jenis_barang: "Rumah Tangga",
        stok_awal: 14,
        barang_terjual: 14,
        harga_beli: 20000,
        harga_jual: 24000
    },
    ... (total 60 dictionary barang)
]

DAFTAR_BULAN <- {
    "Semua": "Semua Bulan", "01": "Januari", "02": "Februari", "03": "Maret",
    "04": "April", "05": "Mei", "06": "Juni", "07": "Juli",
    "08": "Agustus", "09": "September", "10": "Oktober",
    "11": "November", "12": "Desember"
}

OPSI_STATUS <- ["Semua", "Stock Aman", "Stock Menipis", "Habis"]

FUNCTION format_rupiah(angka)
    RETURN "Rp " + format_ribuan_titik(angka)
ENDFUNCTION

FUNCTION tentukan_status_stok(stok_aktual)
    IF (stok_aktual == 0) THEN
        RETURN "Habis"
    ELSEIF (stok_aktual <= 10) THEN
        RETURN "Stock Menipis"
    ELSE
        RETURN "Stock Aman"
    ENDIF
ENDFUNCTION

FUNCTION proses_data(data_mentah)
    data_siap <- []
    i <- 0
    WHILE (i < length(data_mentah)) DO
        item <- data_mentah[i]
        stok_aktual     <- item["stok_awal"] - item["barang_terjual"]
        omzet           <- item["barang_terjual"] * item["harga_jual"]
        profit          <- (item["harga_jual"] - item["harga_beli"]) * item["barang_terjual"]
        nilai_sisa_stok <- stok_aktual * item["harga_jual"]
        status_stok     <- tentukan_status_stok(stok_aktual)

        item_diproses <- {
            no_barang: item["no_barang"], tanggal: item["tanggal"],
            nama_barang: item["nama_barang"], jenis_barang: item["jenis_barang"],
            stok_awal: item["stok_awal"], barang_terjual: item["barang_terjual"],
            stok_aktual: stok_aktual, harga_beli: item["harga_beli"],
            harga_jual: item["harga_jual"], omzet: omzet,
            profit: profit, nilai_sisa_stok: nilai_sisa_stok,
            status_stok: status_stok
        }
        append item_diproses to data_siap
        i <- i + 1
    ENDWHILE
    RETURN data_siap
ENDFUNCTION

FUNCTION ambil_daftar_kategori(data_barang)
    kategori <- ["Semua"]
    i <- 0
    WHILE (i < length(data_barang)) DO
        IF (data_barang[i]["jenis_barang"] NOT IN kategori) THEN
            append data_barang[i]["jenis_barang"] to kategori
        ENDIF
        i <- i + 1
    ENDWHILE
    RETURN kategori
ENDFUNCTION

FUNCTION filter_barang(data_barang, kategori, bulan, status)
    hasil <- []
    i <- 0
    WHILE (i < length(data_barang)) DO
        barang <- data_barang[i]
        cocok_kategori <- (kategori == "Semua" OR barang["jenis_barang"] == kategori)
        cocok_bulan    <- (bulan == "Semua" OR substring(barang["tanggal"], 5, 7) == bulan)
        cocok_status   <- (status == "Semua" OR barang["status_stok"] == status)

        IF (cocok_kategori AND cocok_bulan AND cocok_status) THEN
            append barang to hasil
        ENDIF
        i <- i + 1
    ENDWHILE
    RETURN hasil
ENDFUNCTION

FUNCTION cari_barang(data_barang, kata_kunci)
    kata_bersih <- lower(trim(kata_kunci))
    IF (kata_bersih == "") THEN
        RETURN copy(data_barang)
    ENDIF

    hasil <- []
    i <- 0
    WHILE (i < length(data_barang)) DO
        no_cek   <- lower(data_barang[i]["no_barang"])
        nama_cek <- lower(data_barang[i]["nama_barang"])
        IF (kata_bersih IN no_cek OR kata_bersih IN nama_cek) THEN
            append data_barang[i] to hasil
        ENDIF
        i <- i + 1
    ENDWHILE
    RETURN hasil
ENDFUNCTION

FUNCTION urutkan_barang(data_barang, kolom_urut, urutan_naik)
    salinan <- copy(data_barang)
    n <- length(salinan)
    i <- 0
    WHILE (i < n - 1) DO
        index_target <- i
        j <- i + 1
        WHILE (j < n) DO
            nilai_j      <- salinan[j][kolom_urut]
            nilai_target <- salinan[index_target][kolom_urut]
            IF (urutan_naik == TRUE) THEN
                IF (nilai_j < nilai_target) THEN
                    index_target <- j
                ENDIF
            ELSE
                IF (nilai_j > nilai_target) THEN
                    index_target <- j
                ENDIF
            ENDIF
            j <- j + 1
        ENDWHILE

        IF (index_target != i) THEN
            temp <- salinan[i]
            salinan[i] <- salinan[index_target]
            salinan[index_target] <- temp
        ENDIF
        i <- i + 1
    ENDWHILE
    RETURN salinan
ENDFUNCTION

FUNCTION hitung_total_keuangan(data_barang)
    total_terjual    <- 0
    total_omzet      <- 0
    total_profit     <- 0
    total_nilai_sisa <- 0

    i <- 0
    WHILE (i < length(data_barang)) DO
        barang <- data_barang[i]
        total_terjual    <- total_terjual + barang["barang_terjual"]
        total_omzet      <- total_omzet + barang["omzet"]
        total_profit     <- total_profit + barang["profit"]
        total_nilai_sisa <- total_nilai_sisa + barang["nilai_sisa_stok"]
        i <- i + 1
    ENDWHILE
    RETURN total_terjual, total_omzet, total_profit, total_nilai_sisa
ENDFUNCTION

FUNCTION hitung_jumlah_status(data_barang)
    jml_aman    <- 0
    jml_menipis <- 0
    jml_habis   <- 0

    i <- 0
    WHILE (i < length(data_barang)) DO
        IF (data_barang[i]["status_stok"] == "Stock Aman") THEN
            jml_aman <- jml_aman + 1
        ELSEIF (data_barang[i]["status_stok"] == "Stock Menipis") THEN
            jml_menipis <- jml_menipis + 1
        ELSE
            jml_habis <- jml_habis + 1
        ENDIF
        i <- i + 1
    ENDWHILE
    RETURN jml_aman, jml_menipis, jml_habis
ENDFUNCTION

FUNCTION hitung_ringkasan(data_barang)
    total_terjual, total_omzet, total_profit, total_nilai_sisa <- hitung_total_keuangan(data_barang)
    jml_aman, jml_menipis, jml_habis <- hitung_jumlah_status(data_barang)

    RETURN {
        total_jenis_barang: length(data_barang),
        total_terjual: total_terjual,
        total_omzet: format_rupiah(total_omzet),
        total_profit: format_rupiah(total_profit),
        total_nilai_sisa: format_rupiah(total_nilai_sisa),
        jml_tersedia: jml_aman,
        jml_menipis: jml_menipis,
        jml_habis: jml_habis
    }
ENDFUNCTION

FUNCTION beri_nomor_antrian(data_barang)
    hasil_tabel <- []
    nomor <- 1
    i <- 0
    WHILE (i < length(data_barang)) DO
        baris_tampil <- {No: nomor} + data_barang[i]
        append baris_tampil to hasil_tabel
        nomor <- nomor + 1
        i <- i + 1
    ENDWHILE
    RETURN hasil_tabel
ENDFUNCTION

FUNCTION proses_tampilan(data_mentah, kata_kunci, mode_sort, urutan_naik, kategori, bulan, status)
    data_siap  <- proses_data(data_mentah)
    data_hasil <- filter_barang(data_siap, kategori, bulan, status)
    data_hasil <- cari_barang(data_hasil, kata_kunci)

    IF (mode_sort != "Default") THEN
        data_hasil <- urutkan_barang(data_hasil, mode_sort, urutan_naik)
    ENDIF

    ringkasan    <- hitung_ringkasan(data_hasil)
    tabel_tampil <- beri_nomor_antrian(data_hasil)
    RETURN tabel_tampil, ringkasan
ENDFUNCTION

START
WRITE("Aldo Market — Manajemen Stok & Penjualan")

daftar_kategori <- ambil_daftar_kategori(DATA_BARANG)

INPUT(kata_kunci)
INPUT(mode_sort)
INPUT(urutan_naik)
INPUT(filter_kategori)
INPUT(filter_bulan)
INPUT(filter_status)

tabel_tampil, ringkasan <- proses_tampilan(
    DATA_BARANG, kata_kunci, mode_sort, urutan_naik,
    filter_kategori, filter_bulan, filter_status
)

WRITE(ringkasan)
IF (length(tabel_tampil) == 0) THEN
    WRITE("Barang tidak ditemukan. Coba ubah filter atau kata kunci pencarian.")
ELSE
    WRITE(tabel_tampil)
ENDIF
END
