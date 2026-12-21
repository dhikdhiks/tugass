angka = [17, 23, 8, 111, 67, 45, 90, 12, 34, 56]
n = len(angka)

for i in range (n):
    min_index = i
    for j in range(i+1, n):
        if angka[j] < angka[min_index]:
            min_index = j
    angka[i], angka[min_index] = angka[min_index], angka[i]

print("Hasil pengurutan angka:", angka)

siswa = ["Andi", "Zama", "Budi", "Joko", "Cipenk", "Tatang", "Bowok", "Owi", "Wowok", "Wowi", "rio"] 
n = len(siswa)

for i in range (n):
    min_index = i
    for j in range(i+1, n):
        if siswa[j].lower() < siswa[min_index].lower():
            min_index = j
    siswa[i], siswa[min_index] = siswa[min_index], siswa[i]

print("Hasil pengurutan nama:", siswa)