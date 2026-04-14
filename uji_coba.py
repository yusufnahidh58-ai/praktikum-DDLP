import random

def game_tebak_angka():
    angka_rahasia = random.randint(1, 7)
    kesempatan = 6

    print("Selamat datang di Game Tebak Angka!")
    print("Saya menyimpan angka dari 1 sampai 7")
    print("Kamu punya 6 kesempatan\n")

    while kesempatan > 0:
        tebakan = int(input("Masukkan tebakanmu: "))

        if tebakan == angka_rahasia:
            print("🎉 Selamat! Tebakanmu benar!")
            break
        else:
            kesempatan -= 1
            print("❌ Tebakan salah!")
            print("Sisa kesempatan:", kesempatan)

    if kesempatan == 0:
        print("\n😢 Game Over")
        print("Angka rahasianya adalah:", angka_rahasia)

game_tebak_angka()