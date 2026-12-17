nama = "Andhika August Farnaz"
umur = 20
tinggi_badan = 175
adalah_mahasiswa = True

print("===== Latihan 1 - Variabel untuk data pribadi =====")
print("Nama:", nama)
print("Umur:", umur)
print("Tinggi Badan:", tinggi_badan)
print("Adalah Mahasiswa:", adalah_mahasiswa)

print("\n===== Latihan 2 - Tipe Data =====")
print(type(42))
print(type(3.14))
print(type("Hello, World!"))
print(type(True))
print(type([1, 2, 3]))
print(type((1, 2, 3)))
print(type({"name": "Alice", "age": 30}))
print(type({1, 2, 3}))
print(type(None))

print("\n===== Latihan 3 - Konversi Tipe Data =====")
print("\n===== String ke Integer =====")
num_str = "12345"
num_int = int(num_str)
print(num_int)


print("\n===== Integer to String =====")
num_int = 67890
num_str = str(num_int)
print(repr(num_str))

print("\n===== String to Float=====")
num_str = "67890"
num_float = float(num_str)
print(num_float)

print("\n===== Float to Integer =====")
num_float = 67890.998
num_int = int(num_float)
print(num_int)

print("\n===== Boolean to Integer =====")
benar = True
salah = False
print(int(benar))
print(int(salah))

print("\n===== String to Boolean =====")
print(bool(""))
print(bool("Hello, World!"))
print(bool(1))
print(bool(0))


print("\n===== Latihan 4 - True False =====")
print(10 == 10)
print(10 == "10")
print(10 != 5)
print(10 > 5)
print(5 < 10)
print(10 >= 10)
print(10 >= 5)
print(5 <= 10)
print("apple" < "banana")
print("apple" == "banana")

print("\n===== Latihan 5 - True False =====")
print("=== AND Operator ===")
print(True and True)
print(True and False)
print(False and False)
print(10 > 5 and 5 < 10)
print("=== OR Operator ===")
print(True or True)
print(True or False)
print(False or False)
print(10 > 5 or 5 > 10)
print("=== NOT Operator ===")
print(not True)
print(not False)
print(not (10 > 5))
print("=== True of False Identity ===")
print((umur >= 18) and (tinggi_badan >= 160))

print("\n===== Latihan 6 - Input dari Pengguna =====")
nama  = str(input("Masukkan nama Anda: "))
print("Hallo, nama saya " + nama)
usia = int(input("Masukkan umur Anda: "))
print("Umur saya adalah " + str(usia) + " tahun")

print("\n===== Tugas Konversi 3 angka ke int lalu mencari rata-rata dari ketiga angka tersebut   =====")  
num1 = input("Masukkan angka pertama: ")
num2 = input("Masukkan angka kedua: ")
num3 = input("Masukkan angka ketiga: ")

num1 = int(num1)
num2 = int(num2)
num3 = int(num3)

rata_rata = (num1 + num2 + num3) / 3
print("Rata-rata dari ketiga angka tersebut adalah: " + str(rata_rata))






