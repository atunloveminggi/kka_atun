basis_pengetahuan = {
    "jurusan": "SMK Informatika Utama memiliki jurusan Rekayasa Perangkat Lunak (RPL) dan bidang keahlian lainnya.",
    "jadwal pendaftaran": "Pendaftaran peserta didik baru dibuka melalui proses penerimaan siswa baru. Silakan hubungi pihak sekolah untuk informasi jadwal terbaru.",
    "biaya": "Informasi biaya pendaftaran dan pendidikan dapat ditanyakan langsung kepada bagian administrasi sekolah.",
    "fasilitas laboratorium": "SMK Informatika Utama memiliki fasilitas penunjang pembelajaran seperti ruang kelas, laboratorium komputer, dan perpustakaan.",
    "lokasi": "SMK Informatika Utama berlokasi di wilayah cinere. Silakan hubungi pihak sekolah untuk mengetahui alamat lengkap.",
}

def proses_pesan(kalimat):
    pesan = kalimat.lower()

    if "halo" in pesan or "hai" in pesan:
        return (
            "Halo! Selamat datang di layanan chatbot "
            "SMK Informatika Utama."
            "Ada yang bisa saya bantu?"
            "Topik yang bisa ditanyakan:"
            "Jurusan"
            "jadwal pendaftaran"
            "Biaya"
            "Fasilitas Laboratorium"
            "Lokasi"
        )

    for kata_kunci in basis_pengetahuan:
        if kata_kunci in pesan:
            return basis_pengetahuan[kata_kunci]

    return (
        "Maaf, saya belum memahami pertanyaan Anda."
        "Silakan tanyakan tentang jurusan, jadwal pendaftaran, "
        "biaya, fasilitas laboratorium., atau lokasi,"
    )

print("======================================")
print(" CHATBOT SMK INFORMATIKA UTAMA")
print("======================================")
print("Selamat datang di layanan informasi sekolah!")
print("Ketik 'halo' atau 'hai' untuk memulai.")
print("Ketik 'keluar' untuk mengakhiri percakapan.")

while True:
    pengguna = input("Anda: ")

    if pengguna.lower() == "keluar":
        print("Bot: Terima kasih telah menghubungi SMK Informatika Utama!")
        print("Sampai jumpa!")
        break

    jawaban = proses_pesan(pengguna)
    print("Bot:", jawaban)
