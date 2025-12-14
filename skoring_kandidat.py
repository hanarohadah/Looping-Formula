# membuat alat sederhana untuk memproses aplikasi kandidat. Anda akan memberikan skor kualifikasi kepada kandidat berdasarkan kriteria pendidikan dan pengalaman kerja.

def analisis_kandidat():
    kandidat_lain = True
    total_skor_kandidat = 0

    while kandidat_lain:
        
        print("=====Analisis Kandidat====")
        nama_kandidat = input("Masukkan nama Kandidat: ")
        education = str(input("Masukkan pendidikan terakhir kandidat (SMP, SMA, D1, D2, D3, D4, S1, S2, S3):  ")).upper()
        experience = int(input("Berapa tahun pengalaman kandidat?: "))

        skor_kandidat = 0

        if education in ["SMP", "SMA", "D1", "D2", "D3"]:
            skor_kandidat += 5
        elif education in ["D4", "S1"]:
            skor_kandidat +=  10
        elif education in ["S2", "S3"]:
            skor_kandidat += 20
        else:
            skor_kandidat += 0
            print("Tingkat pendidikan tidak sesuai")

        experience_skor = experience*3
        skor_kandidat += experience_skor

        total_skor_kandidat += skor_kandidat

        print(f"Total Skor untuk {nama_kandidat} adalah {skor_kandidat}")

        if skor_kandidat >= 35:
            rekomendasi = "Sangat direkomendasikan (Panggil Wawancara)"
        elif 25 <= skor_kandidat >= 34:
            rekomendasi = "Direkomendasikan (Simpan di Daftar Tunggu)"
        else:
            rekomendasi = "Kurang Direkomendasikan (Tolak)"
        
        print(f"Rekomendasi final: {rekomendasi}")

        lanjut = input("Lanjutkan analisis untuk kandidat lain? (Y/T): ").upper()
        if lanjut == "T":
            kandidat_lain = False
    return total_skor_kandidat
final_skor = analisis_kandidat()
print("\n=============================================")
print(f"ANALISIS SELESAI. Total Skor Kumulatif Semua Kandidat: {final_skor}")
print("=============================================")