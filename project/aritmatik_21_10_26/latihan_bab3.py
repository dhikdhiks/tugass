# Print * menurun urut dari 1

i = 1
x = 5
while i <= x:
    print("*" * i)
    i += 1
    

y = 5
for i in range(y, 0, -1):
    print("*" * i)   
    
    
z = 5
for i in range(1, z + 1):
    print("*" * i)
for i in range(z - 1, 0, -1):
    print("*" * i)   
    
    
x = 5
#1 - 5
for i in range(1, x + 1):
    if i == 1:
        print(" " * (x-i) + "*")
    else:
        print(" " * (x-i) + "*" + " " * (2*i-3) + "*")
        
for i in list(range(1, x + 1)) + list(range(x - 1, 0, -1)):
    print(" " * (x - i) + "*" + " " * max(2*i - 3, 0) + ("*" if i > 1 else ""))   

#
for i in range (x, 0, -1):
    if i <= x and i > 1:
        print(" " * (x-i) + "*" + " " * (2*i-3) + "*")
    else:
        print(" " * (x-i) + "*")

x = 5

for i in range(1, x, 1):
    print("*" * i)
    i += 1
    
for i in range(x, 0, -1):
    print("*" * i)
    i -= 1
    
for i in range(1, x, 1):
    print(" " * (x-i) + "*" + " " * (2*i-3) + ("*" if i > 1 else ""))

i = 1
while i <= x:
    print("*" * i)
    i += 1
    
while x >= 1:
    print("*" * x)
    x -= 1
menu = ["Nasi Goreng", "Mie Goreng", "Ayam Bakar", "Sate Ayam"]
while True:
    print("\n === Menu ===")
    print("1. Lihat Menu")
    print("2. Tambah Menu")
    print("3. Keluar")
    choice = input("Pilih menu (1/2/3): ")
    
    if choice == "3":
        print("Terimakasih Sampai Jumpa")
        break
    elif choice == "1":
        print(menu)
    elif choice == "2":
        new_item = input("Masukkan menu baru: ")
        menu.append(new_item)
        print(f"{new_item} berhasil ditambahkan ke menu.")
    else:
        print("Pilihan tidak valid. Silakan pilih 1, 2, atau 3.")
    
x = 6
for baris in range(1, x + 1):
    for spasi in range(x - baris):
        print(" ", end="")
    for kolom in range(2 * baris - 1):
        print("*", end="")
    print()   
    

for baris in range(x - 1, 0, -1):
    for spasi in range(x - baris):
        print(" ", end="")
    for kolom in range(2 * baris - 1):
        print("*", end="")
    print()
    
x = 5
for baris in list(range(1, x + 1)) + list(range(x - 1, 0, -1)):
    for koom in range(baris):
        print("*", end="")
    print()   
    
for baris in range(5, 0, -1):
    for kolom in range(baris):
        print("*", end="")
    print()
    
# age = int(input("Masukkan umur Anda: "))
# if age >= 18 and age < 30:
#     print("Anda Remaja.")
# elif age < 18:
#     print("Anda masih di bawah umur.")
# elif age >= 30 and age < 50:
#     print("Anda sudah dewasa.")
# else:
#     print("Anda sudah tua.")