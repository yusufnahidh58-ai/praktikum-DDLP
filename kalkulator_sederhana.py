import math
import time
import os

# -----------------------------------------
# Fungsi Tampilan
# -----------------------------------------
def clear():
    os.system("cls" if os.name == "nt" else "clear")

def garis():
    print("=" * 60)

def judul():
    garis()
    print("        KALKULATOR LENGKAP PYTHON")
    print("      Dasar | Ilmiah | Persentase")
    garis()

def loading():
    print("Memuat aplikasi", end="")
    for _ in range(3):
        time.sleep(0.5)
        print(".", end="")
    print("\n")

# -----------------------------------------
# Riwayat Perhitungan
# -----------------------------------------
riwayat = []

def simpan_riwayat(teks):
    riwayat.append(teks)

def tampilkan_riwayat():
    garis()
    print("RIWAYAT PERHITUNGAN")
    if not riwayat:
        print("Belum ada riwayat.")
    else:
        for i, r in enumerate(riwayat, start=1):
            print(f"{i}. {r}")
    garis()
    input("Tekan ENTER untuk kembali...")

# -----------------------------------------
# Validasi Input Angka
# -----------------------------------------
def input_angka(pesan):
    while True:
        try:
            return float(input(pesan))
        except ValueError:
            print("❌ Input harus berupa angka!")

# -----------------------------------------
# Kalkulator Dasar
# -----------------------------------------
def kalkulator_dasar():
    clear()
    judul()
    print("KALKULATOR DASAR")
    garis()
    print("1. Penjumlahan")
    print("2. Pengurangan")
    print("3. Perkalian")
    print("4. Pembagian")
    print("0. Kembali")
    garis()

    pilihan = input("Pilih menu: ")

    if pilihan == "0":
        return

    a = input_angka("Masukkan angka pertama: ")
    b = input_angka("Masukkan angka kedua  : ")

    if pilihan == "1":
        hasil = a + b
        teks = f"{a} + {b} = {hasil}"
    elif pilihan == "2":
        hasil = a - b
        teks = f"{a} - {b} = {hasil}"
    elif pilihan == "3":
        hasil = a * b
        teks = f"{a} x {b} = {hasil}"
    elif pilihan == "4":
        if b == 0:
            print("❌ Tidak bisa dibagi nol!")
            input("Tekan ENTER...")
            return
        hasil = a / b
        teks = f"{a} : {b} = {hasil}"
    else:
        print("❌ Menu tidak valid!")
        input("Tekan ENTER...")
        return

    print(f"Hasil: {hasil}")
    simpan_riwayat(teks)
    input("Tekan ENTER untuk kembali...")

# -----------------------------------------
# Kalkulator Pangkat & Akar
# -----------------------------------------
def kalkulator_pangkat():
    clear()
    judul()
    print("KALKULATOR PANGKAT & AKAR")
    garis()
    print("1. Pangkat")
    print("2. Akar Kuadrat")
    print("0. Kembali")
    garis()

    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        a = input_angka("Masukkan angka: ")
        b = input_angka("Masukkan pangkat: ")
        hasil = a ** b
        print(f"Hasil: {hasil}")
        simpan_riwayat(f"{a}^{b} = {hasil}")
    elif pilihan == "2":
        a = input_angka("Masukkan angka: ")
        if a < 0:
            print("❌ Tidak bisa akar negatif!")
        else:
            hasil = math.sqrt(a)
            print(f"Hasil: {hasil}")
            simpan_riwayat(f"√{a} = {hasil}")
    elif pilihan == "0":
        return
    else:
        print("❌ Menu tidak valid!")

    input("Tekan ENTER untuk kembali...")

# -----------------------------------------
# Kalkulator Trigonometri
# -----------------------------------------
def kalkulator_trigonometri():
    clear()
    judul()
    print("KALKULATOR TRIGONOMETRI")
    garis()
    print("1. Sinus")
    print("2. Cosinus")
    print("3. Tangen")
    print("0. Kembali")
    garis()

    pilihan = input("Pilih menu: ")

    if pilihan == "0":
        return

    sudut = input_angka("Masukkan sudut (derajat): ")
    radian = math.radians(sudut)

    if pilihan == "1":
        hasil = math.sin(radian)
        teks = f"sin({sudut}) = {hasil}"
    elif pilihan == "2":
        hasil = math.cos(radian)
        teks = f"cos({sudut}) = {hasil}"
    elif pilihan == "3":
        hasil = math.tan(radian)
        teks = f"tan({sudut}) = {hasil}"
    else:
        print("❌ Menu tidak valid!")
        input("Tekan ENTER...")
        return

    print(f"Hasil: {hasil}")
    simpan_riwayat(teks)
    input("Tekan ENTER untuk kembali...")

# -----------------------------------------
# Kalkulator Persentase
# -----------------------------------------
def kalkulator_persen():
    clear()
    judul()
    print("KALKULATOR PERSENTASE")
    garis()
    print("1. Persen dari angka")
    print("2. Kenaikan persen")
    print("3. Penurunan persen")
    print("0. Kembali")
    garis()

    pilihan = input("Pilih menu: ")

    if pilihan == "0":
        return

    angka = input_angka("Masukkan angka: ")
    persen = input_angka("Masukkan persen (%): ")

    if pilihan == "1":
        hasil = angka * persen / 100
        teks = f"{persen}% dari {angka} = {hasil}"
    elif pilihan == "2":
        hasil = angka + (angka * persen / 100)
        teks = f"{angka} naik {persen}% = {hasil}"
    elif pilihan == "3":
        hasil = angka - (angka * persen / 100)
        teks = f"{angka} turun {persen}% = {hasil}"
    else:
        print("❌ Menu tidak valid!")
        input("Tekan ENTER...")
        return

    print(f"Hasil: {hasil}")
    simpan_riwayat(teks)
    input("Tekan ENTER untuk kembali...")

# -----------------------------------------
# Menu Utama
# -----------------------------------------
def menu_utama():
    while True:
        clear()
        judul()
        print("MENU UTAMA")
        garis()
        print("1. Kalkulator Dasar")
        print("2. Pangkat & Akar")
        print("3. Trigonometri")
        print("4. Persentase")
        print("5. Riwayat Perhitungan")
        print("0. Keluar")
        garis()

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            kalkulator_dasar()
        elif pilihan == "2":
            kalkulator_pangkat()
        elif pilihan == "3":
            kalkulator_trigonometri()
        elif pilihan == "4":
            kalkulator_persen()
        elif pilihan == "5":
            tampilkan_riwayat()
        elif pilihan == "0":
            clear()
            print("Terima kasih telah menggunakan kalkulator 🙏")
            break
        else:
            print("❌ Menu tidak valid!")
            time.sleep(1)

# -----------------------------------------
# Program Utama
# -----------------------------------------
clear()
judul()
loading()
menu_utama()