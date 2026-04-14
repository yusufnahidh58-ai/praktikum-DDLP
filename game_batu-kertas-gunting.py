import random

def batu_gunting_kertas():
    pilihan = ["batu", "gunting", "kertas"]
    komputer = random.choice(pilihan)

    print("✊✌️✋ GAME BATU GUNTING KERTAS")
    pemain = input("Pilih (batu/gunting/kertas): ").lower()

    print("Komputer memilih:", komputer)

    if pemain == komputer:
        print("Hasil: Seri 🤝")
    elif (
        (pemain == "batu" and komputer == "gunting") or
        (pemain == "gunting" and komputer == "kertas") or
        (pemain == "kertas" and komputer == "batu")
    ):
        print("Hasil: Kamu Menang 🎉")
    else:
        print("Hasil: Kamu Kalah 😢")

batu_gunting_kertas()