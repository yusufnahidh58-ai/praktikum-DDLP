import math

def main():
    print("program menghitung luas dan keliling lingkaran")
    r = float(input("Masukkan nilai jari-jari"))
    Luas = math.pi * r ** 2
    Keliling = 2 * math.pi * r
    print(f"Luas lingkaran : {Luas}")
    print(f"Keliling lingkaran: {Keliling}")
if __name__== "__main__":
    main()