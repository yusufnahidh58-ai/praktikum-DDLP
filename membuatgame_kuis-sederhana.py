def kuis_sederhana():
    skor = 0
    print("🧠 KUIS SEDERHANA")
    print("================")

    print("1. siapa ibu kota indonesia?")
    print("a. Bandung")
    print("b. Jakarta")
    print("c. Surabaya")
    jawaban = input("Jawaban: ")

    if jawaban.lower() == "b":
        skor += 1
        print("Benar!\n")
    else:
        print("Salah!\n")

    print("2. 5 * 6 + 35 * 4 / 2 = ?")
    jawaban = input("Jawaban: ")

    if jawaban == "100":
        skor += 1
        print("Benar!\n")
    else:
        print("Salah!\n")

    print("3. Bahasa pemrograman Python dibuat oleh?")
    jawaban = input("Jawaban: ")

    if jawaban.lower() == "guido van rossum":
        skor += 1
        print("Benar!\n")
    else:
        print("Salah!\n")

    print("🎯 Skor akhir kamu:", skor, "/3")

kuis_sederhana()