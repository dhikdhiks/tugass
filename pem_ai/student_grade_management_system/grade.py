import os
from statistics import mean, stdev


class StudentGradeManager:
    """Class untuk mengelola data nilai siswa dari file CSV"""

    def __init__(self, input_file, output_file):
        self.input_file = input_file
        self.output_file = output_file
        self.students = {}

    def read_grades_from_file(self):
        """Membaca data nilai dari file CSV. Format: nama,nilai1,nilai2,nilai3"""
        try:
            print(f"Membaca file: {self.input_file}")
            with open(self.input_file, "r", encoding="utf-8") as file:
                lines = file.readlines()

            for line_num, line in enumerate(lines, start=1):
                line = line.strip()
                if not line:
                    continue

                parts = [item.strip() for item in line.split(",")]
                if len(parts) < 2:
                    print(f"Baris {line_num} diabaikan karena format tidak valid: {line}")
                    continue

                nama = parts[0]
                try:
                    nilai = [float(x) for x in parts[1:]]
                    self.students[nama] = nilai
                except ValueError:
                    print(f"Baris {line_num} memiliki nilai bukan angka: {line}")

            print(f"Berhasil memuat data {len(self.students)} siswa.\n")
            return True

        except FileNotFoundError:
            print(f"Error: File '{self.input_file}' tidak ditemukan.")
            return False
        except Exception as e:
            print(f"Terjadi kesalahan saat membaca file: {e}")
            return False

    def calculate_statistics(self):
        """Menghitung rata-rata (mean) dan standar deviasi (stdev) tiap siswa"""
        results = {}
        for nama, nilai in self.students.items():
            rata_rata = mean(nilai)
            simpangan_baku = stdev(nilai) if len(nilai) > 1 else 0.0
            results[nama] = {
                "nilai": nilai,
                "rata_rata": rata_rata,
                "stdev": simpangan_baku,
            }
        return results

    def save_report(self, results):
        """Menyimpan hasil rekap nilai ke file output"""
        try:
            with open(self.output_file, "w", encoding="utf-8") as out:
                out.write("LAPORAN REKAP NILAI SISWA\n")
                out.write("=" * 45 + "\n")
                for nama, data in results.items():
                    nilai_str = ", ".join(str(int(n) if n.is_integer() else n) for n in data["nilai"])
                    out.write(
                        f"Nama: {nama}\n"
                        f"  Nilai       : {nilai_str}\n"
                        f"  Rata-rata   : {data['rata_rata']:.2f}\n"
                        f"  Std Dev     : {data['stdev']:.2f}\n\n"
                    )
            print(f"Laporan berhasil disimpan ke: {os.path.abspath(self.output_file)}")
        except Exception as e:
            print(f"Gagal menyimpan laporan: {e}")


if __name__ == "__main__":
    manager = StudentGradeManager(
        input_file="student_grades.csv",
        output_file="rekap_nilai.txt",
    )

    if manager.read_grades_from_file():
        stats = manager.calculate_statistics()
        for nama, data in stats.items():
            print(
                f"{nama:8} | Rata-rata: {data['rata_rata']:6.2f} | "
                f"Stdev: {data['stdev']:5.2f}"
            )
        print()
        manager.save_report(stats)