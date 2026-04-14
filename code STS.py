#soal 1
nama = input("masukkan nama:")
print("halo,nama:")
#soal 2
umur = int(input("masukkan umur:"))
tahun_lahir = 2025 - umur
print("tahun lahir kamu:", tahun_lahir)
#soal 3
angka1 = 10
angka2 = 5
hasil = angka1 + angka2
print(hasil)
#soal 4
nilai = int(input("masukkkab nilai:"))

if nilai >= 75:
    print("Lulus")
else :
    print("tidak lulus")
#soal 5
def sapa():
    print(" Selamar pagi!")

sapa()
#soal 6
nama = "Andi"
kelas = 7
print(nama, "kelas", kelas)
#soal 7
angka = int(input("masukkan angka:"))

if angka % 2 == 0:
    print("Genap")
else:
    print("Ganjil")
#soal 8
def Luas_persegi():
    sisi= int(input("masukkan sisi:"))
    luas = sisi * sisi
    print("luas persegi:", luas)

Luas_persegi()
#soal 9
def keliling_persegi_panjang():
    panjang = int(input("masukkan panjang:"))
    lebar =  int(input("masukkan lebar:"))
    keliling = 2*(panjang + lebar)
    print("keliling persegi panjang:", keliling)

keliling_persegi_panjang()
#soal 10
def luas_segitiga():
    alas = float(input("masukkan alas:"))
    tinggi = float(input("masukkan tinggi:"))
    luas = 0.5 * alas * tinggi
    print("luas segitiga:", luas)

luas_segitiga()