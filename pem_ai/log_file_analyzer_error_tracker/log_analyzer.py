# Langkah 2.1 — Membuat Class & Tempat Penyimpanan Data
class LogFileAnalyzer:
    def __init__(self, file_input, file_output):
        self.file_input = file_input
        self.file_output = file_output
        self.daftar_log = []
        self.baris_rusak = 0

#Langkah 2.2 — Membaca & Memecah Isi app.log
    def baca_log(self):
        try:
            with open(self.file_input, "r", encoding="utf-8") as file:
                semua_baris = file.readlines()

            for nomor_baris, baris in enumerate(semua_baris, start=1):
                baris_bersih = baris.strip()
                if baris_bersih == "":
                    continue
                bagian = baris_bersih.split("|", 3)
                if len(bagian) < 4:
                    self.baris_rusak += 1
                    continue

                self.daftar_log.append({
                    "nomor": nomor_baris,
                    "waktu": bagian[0].strip(),
                    "level": bagian[1].strip(),
                    "modul": bagian[2].strip(),
                    "pesan": bagian[3].strip()
                })

            return True
        except FileNotFoundError:
            print(f"File {self.file_input} tidak ditemukan.")
            return False


    #Langkah 2.3 — Menghitung Statistik Error & Warning Tanpa Library (Baris 36–87)
    def analisis_error(self):
        total = len(self.daftar_log)
        jml_info = 0
        jml_warning = 0
        jml_error = 0
        frekuensi_error = {}
        error_per_modul = {}
        daftar_masalah = []

        for log in self.daftar_log:
            if log["level"] == "INFO":
                jml_info += 1
            elif log["level"] == "WARNING":
                jml_warning += 1
                daftar_masalah.append(log)
            elif log["level"] == "ERROR":
                jml_error += 1
                daftar_masalah.append(log)

                pesan = log["pesan"]
                if pesan in frekuensi_error:
                    frekuensi_error[pesan] += 1
                else:
                    frekuensi_error[pesan] = 1

                modul = log["modul"]
                if modul in error_per_modul:
                    error_per_modul[modul] += 1
                else:
                    error_per_modul[modul] = 1

        persen_error = (jml_error / total * 100) if total > 0 else 0.0
        persen_warning = (jml_warning / total * 100) if total > 0 else 0.0

        error_trurut = sorted(
            frekuensi_error.items(), key=lambda x: x[1], reverse=True
        )
        modul_terurut = sorted(
            error_per_modul.items(), key=lambda x: x[1], reverse=True
        )

        return {
            "total": total,
            "info": jml_info,
            "warning": jml_warning,
            "error": jml_error,
            "persen_error": persen_error,
            "persen_warning": persen_warning,
            "error_terurut": error_trurut,
            "modul_terurut": modul_terurut,
            "masalah": daftar_masalah,
        }

    #Langkah 2.4 — Membuat File Laporan & Menjalankan Program
    def buat_laporan(self, hasil):
        with open(self.file_output, "w", encoding="utf-8") as out:
            out.write("LAPORAN ANALISIS LOG & ERROR TRACKER\n")
            out.write("=" * 50 + "\n")
            out.write(f"Total Log Valid : {hasil['total']}\n")
            out.write(f"Total INFO : {hasil['info']}\n")
            out.write(f"Total WARNING : {hasil['warning']}({hasil['persen_warning']:.2f}%)\n")
            out.write(f"Total ERROR : {hasil['error']}({hasil['persen_error']:.2f}%)\n")

            out.write("\nSTATISTIK JENIS ERROR TERBANYAK:\n")
            for no, (pesan, jumlah) in enumerate(hasil["error_terurut"], start=1):
                out.write(f"{no}. [{jumlah}x] {pesan}\n")

            out.write("\nMODUL DENGAN ERROR TERBANYAK:\n")
            for modul, jumlah in hasil["modul_terurut"]:
                out.write(f"- {modul}: {jumlah} error\n")

            out.write("\nDETAIL LOG WARNING & ERROR\n")
            out.write("-" * 50 + "\n")
            for item in hasil["masalah"]:
                out.write(
                    f"Baris {item['nomor']:02d} | {item['waktu']} | "
                    f"{item['level']:7} | {item['modul']} -> {item['pesan']}\n"
                )
        print("Laporan selesai dibuat:", self.file_output)

analyzer = LogFileAnalyzer("app.log", "laporan_error.txt")
if analyzer.baca_log():
    hasil_analisis = analyzer.analisis_error()
    analyzer.buat_laporan(hasil_analisis)