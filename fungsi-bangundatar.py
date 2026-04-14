def persegi():
    # menampilkan judul program
    print("=== Program Menghitung Luas persegi===")

    # meminta input sisi dari pengguna
    s = float(input("Masukkan panjang sisi persegi: "))
    
    # menghitung luas persegi
    luas = s ** 2

    # menampilkan hasil
    print(F"Luas persegi: {luas}")

if __name__ == "__main__":
    persegi()

def persegi_panjang():
    # menampilkan judul program
    print("=== Program Menghitung Luas Persegi Panjang ===")

    # meminta input nilai dari pengguna
    p = float(input("Masukkan nilai panjang persegi panjang: "))
    l = float(input("masukkan nilai lebar persegi panjang: "))

    # menghitung luas persegi_panjang
    luas = p * l

    # menampilkan hasil
    print(F"Luas persegi panjang adalah : {luas}")

if __name__ == "__main__":
    persegi_panjang()

def Jajar_genjang():
    # menampilkan judul program
    print("=== program menghitung luar Jajar genjang")

    # meminta input nilai dari pengguna
    a = float(input("Masukkan nilai alas Jajar genjang:"))
    t = float(input("masukkan nilai tinggi Jajar genjang: "))

    # menghitung luas persegi
    luas = a * t

    # menampilkan hasil
    print(F"Luas Jajar genjang adalah: {luas}")

if __name__ == "__main__":
    Jajar_genjang()

def Trapesium():
    # menampilkan judul program
    print("=== Program Menghitung Luas Trapesium  ===")

    # meminta input nilai dari pengguna
    a = float(input("Masukkan nilai sisi sejajar Trapesium: "))
    b = float(input("masukkan nilai sisi sejajar Trapesium: "))
    t = float(input("masukkan nilai tinggi Trapesium: "))

    # menghitung luas Trapesium
    luas = 0.5 * (a + b) * t

    # menampilkan hasil
    print(F"Luas Trapesium: {luas}")

if __name__ == "__main__":
    Trapesium()

def Layang_layang():
    # menampilkan judul program
    print("=== Program Menghitung Luas Layang-layang ===")

    # meminta input nilai dari pengguna
    d1 = float(input("Masukkan nilai diagonal 1 Layang-layang: "))
    d2 = float(input("masukkan nilai diagonal 2 Layang-layang: "))

    # menghitung luas Layang-layang
    luas = 0.5 * d1 * d2

    # menampilkan hasil
    print(F"Luas Layang-layang adalah: {luas}")

if __name__ == "__main__":
    Layang_layang()

def Belah_ketupat():
    # menampilkan judul program
    print("=== Program Menghitung Luas Belah ketupat ===")

    # meminta input nilai dari pengguna
    d1 = float(input("Masukkan nilai diagonal 1 Belah ketupat: "))
    d2 = float(input("masukkan nilai diagonal 2 Belah ketupat: "))

    # menghitung luas Belah ketupat
    luas = 0.5 * d1 * d2

    # menampilkan hasil
    print(F"Luas Belah ketupat: {luas}")

if __name__ == "__main__":
    Belah_ketupat()

def Segitiga():
    # menampilkan judul program
    print("=== Program Menghitung Luas Segitiga ===")

    # meminta input nilai dari pengguna
    a = float(input("Masukkan nilai sisi Segitiga: "))
    t = float (input("masukkan nilai tinggi Segitiga"))

    # menghitung luas Segitiga
    luas = 0.5 * a * t

    # menampilkan hasil
    print(F"Luas Segitiga: {luas}")

if __name__ == "__main__":
    Segitiga()

def Lingkaran():
    # menampilkan judul program
    print("=== Program Menghitung Luas Lingkaran===")

    # meminta nilai dari pengguna
    PHI = 3.14
    r = float(input("masukkan nilai jari-jari Lingakaran: "))
    r = float(input("masukkan nilai jari-jari Lingkaran: "))

    # menghitung laus Lingkaran
    luas = PHI * r * r
    # menampilkan hasil
    print(F"Luas Lingkaran: {luas}")

if __name__ == "__main__":
    Lingkaran()