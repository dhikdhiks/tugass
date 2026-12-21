angka = [17, 23, 8, 111, 67, 45, 90, 12, 34, 56]
n = len(angka)

for i in range (n):
    for j in range(0, n-i-1):
        if angka[j] > angka[j+1]: # ( ubah > = kecil - besar ), ( < = besar - kecil )
            temp = angka[j]
            angka[j] = angka[j+1]
            angka[j+1] = temp

print("Hasil pengurutan angka terkecil:", angka)


siswa = ["Andi", "Zama", "Budi", "Joko", "Cipenk", "uy", "Tatang", "Bowok", "Owi", "Wowok", "Wowi", "xi"]
n = len(siswa)

for i in range (n):
    for j in range(0, n-i-1):
        if siswa[j].lower() > siswa[j+1].lower(): # ( ubah > = kecil - besar ), ( < = besar - kecil )
            temp = siswa[j]
            siswa[j] = siswa[j+1]
            siswa[j+1] = temp

print("Hasil pengurutan nama terkecil:", siswa)