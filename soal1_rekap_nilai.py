def hitung_nilai_akhir(koding, logika, sikap):
    nilai_akhir = (koding * 0.50) + (logika * 0.30) + (sikap * 0.20)
    return nilai_akhir

def tentukan_predikat(nilai_akhir, sikap):
    if sikap < 70:
        return "Tidak Lulus (kendala kehadiran/sikap)"
    elif nilai_akhir >= 85:
        return "Sangat Kompeten"
    elif nilai_akhir >= 75:
        return "Kompeten"
    else:
        return "Belum Kompeten (Remedial)"

print("====================================")
print("       PROGRAM REKAP NILAI SISWA")
print("====================================")

n = int(input("Masukkan jumlah siswa: "))

data_siswa = []
total_lulus = 0

for i in range(n):
    print("Data Siswa ke", i + 1)

    nama = input("Masukkan nama siswa: ")
    koding = float(input("Nilai praktik koding: "))
    logika = float(input("Nilai logika AI: "))
    sikap = float(input("Nilai sikap/kehadiran: "))

    nilai_akhir = hitung_nilai_akhir(koding, logika, sikap)
    predikat = tentukan_predikat(nilai_akhir, sikap)

    if predikat == "Kompeten" or predikat == "Sangat Kompeten":
        total_lulus += 1

    data_siswa.append([nama, nilai_akhir, predikat])

print("==============================================")
print("              HASIL REKAP NILAI")
print("==============================================")
print(f"{'Nama':<15} {'Nilai Akhir':<15} {'Predikat'}")
print("----------------------------------------------")

for siswa in data_siswa:
    print(f"{siswa[0]:<15} {siswa[1]:<15.2f} {siswa[2]}")

print("----------------------------------------------")
print("Total siswa       :", n)
print("Total siswa lulus :", total_lulus)
print("Total tidak lulus :", n - total_lulus)
print("==============================================")
