import time

# ================= FUNGSI UMUM =================

def garis():
    print("=" * 55)

def loading():
    print("Memulai Kuis Pelajaran", end="")
    for i in range(4):
        time.sleep(0.5)
        print(".", end="")
    print("\n")

def menu():
    garis()
    print("            KUIS PELAJARAN")
    garis()
    print("1. Kuis IPA")
    print("2. Kuis IPS")
    print("3. Kuis PAI")
    print("4. Kuis Matematika")
    print("5. Lihat Rekap Nilai")
    print("6. Keluar")
    garis()

def hitung_nilai(skor, jumlah):
    nilai = skor / (jumlah * 10) * 100
    if nilai >= 85:
        predikat = "A (Sangat Baik)"
    elif nilai >= 70:
        predikat = "B (Baik)"
    elif nilai >= 55:
        predikat = "C (Cukup)"
    else:
        predikat = "D (Perlu Belajar)"
    return int(nilai), predikat

# ================= FUNGSI KUIS =================

def kuis(judul, soal, rekap, mapel):
    skor = 0
    jumlah = len(soal)

    print("\n---", judul, "---")
    print("Jumlah soal:", jumlah)
    print("Waktu dimulai...\n")

    mulai = time.time()

    for tanya, jawab in soal.items():
        user = input(tanya + " ").lower()
        if user == jawab:
            print("Benar ✅")
            skor += 10
        else:
            print("Salah ❌ Jawaban:", jawab)

    selesai = time.time()
    durasi = int(selesai - mulai)

    nilai, predikat = hitung_nilai(skor, jumlah)

    rekap[mapel] = {
        "skor": skor,
        "nilai": nilai,
        "predikat": predikat,
        "waktu": durasi
    }

    garis()
    print("Skor        :", skor)
    print("Nilai Akhir :", nilai)
    print("Predikat    :", predikat)
    print("Waktu       :", durasi, "detik")
    garis()
    print()

# ================= DATA SOAL =================

def kuis_ipa(rekap):
    soal = {
        "Planet terdekat dari matahari adalah": "merkurius",
        "Alat pernapasan manusia adalah": "paru paru",
        "Air membeku pada suhu berapa derajat celcius": "0",
        "Tumbuhan membuat makanan melalui proses": "fotosintesis",
        "Alat pernapasan ikan adalah": "insang"
    }
    kuis("KUIS IPA", soal, rekap, "IPA")

def kuis_ips(rekap):
    soal = {
        "Ibukota negara Indonesia adalah": "jakarta",
        "Benua terbesar di dunia adalah": "asia",
        "Gunung tertinggi di Indonesia adalah": "puncak jaya",
        "Mata uang Indonesia adalah": "rupiah",
        "Lembaga pencetak uang Indonesia adalah": "bank indonesia"
    }
    kuis("KUIS IPS", soal, rekap, "IPS")

def kuis_pai(rekap):
    soal = {
        "Nabi terakhir adalah Nabi": "muhammad",
        "Kitab suci umat Islam adalah": "alquran",
        "Jumlah rukun Islam ada": "5",
        "Jumlah rukun iman ada": "6",
        "Ibadah wajib di bulan Ramadhan adalah": "puasa"
    }
    kuis("KUIS PAI", soal, rekap, "PAI")

def kuis_matematika(rekap):
    soal = {
        "5 + 7 =": "12",
        "10 x 6 =": "60",
        "20 : 4 =": "5",
        "15 - 8 =": "7",
        "Luas persegi dengan sisi 4 adalah": "16"
    }
    kuis("KUIS MATEMATIKA", soal, rekap, "Matematika")

# ================= REKAP NILAI =================

def tampil_rekap(rekap):
    garis()
    print("            REKAP NILAI AKHIR")
    garis()

    if not rekap:
        print("Belum ada kuis yang dikerjakan.")
        return

    total_nilai = 0

    for mapel, data in rekap.items():
        print("Mapel   :", mapel)
        print("Nilai   :", data["nilai"])
        print("Predikat:", data["predikat"])
        print("Waktu   :", data["waktu"], "detik")
        garis()
        total_nilai += data["nilai"]

    rata = total_nilai // len(rekap)
    print("Rata-rata Nilai:", rata)
    garis()

# ================= PROGRAM UTAMA =================

rekap_nilai = {}
loading()

while True:
    menu()
    pilih = input("Pilih menu (1-6): ")

    if pilih == "1":
        kuis_ipa(rekap_nilai)
    elif pilih == "2":
        kuis_ips(rekap_nilai)
    elif pilih == "3":
        kuis_pai(rekap_nilai)
    elif pilih == "4":
        kuis_matematika(rekap_nilai)
    elif pilih == "5":
        tampil_rekap(rekap_nilai)
    elif pilih == "6":
        print("Terima kasih, semangat belajar! 📚✨")
        break
    else:
        print("Pilihan tidak valid!\n")
