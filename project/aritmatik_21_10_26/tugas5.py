# Segitiga Angka tanpa none
print("Segitiga Angka:")
def segitiga_angka(n):
    for i in range(1, n + 1):
        for j in range(1, i + 1):
            print(j, end=" ")
        print()
segitiga_angka(5)

# Piramida Bintang
print("\nPiramida Bintang:")
def piramida_bintang(x):
    for baris in range(1, x + 1):
        for spasi in range(x - baris):
            print(" ", end="")
        for kolom in range(2 * baris - 1):
            print("*", end="")
        print()
piramida_bintang(5)

#tabel perkalia
def tabel_perkalian(n):
    print("\nTabel Perkalian:")
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            print(f"{i * j:4}", end="")
        print()
tabel_perkalian(5)

#checkerboard (papan catur)
def checkerboard(n):
    print("\nCheckerboard:")
    for i in range(n):
        for j in range(n):
            if (i + j) % 2 == 0:
                print("#", end=" ")
            else:
                print(".", end=" ")
        print()
checkerboard(5)

#hollow square (kotak berlubang)
def hollow_square(n):
    print("\nHollow Square:")
    for i in range(n):
        for j in range(n):
            if i == 0 or i == n - 1 or j == 0 or j == n - 1:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()
hollow_square(5)


