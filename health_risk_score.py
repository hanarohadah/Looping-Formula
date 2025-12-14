#Menghitung SKor Risiko Kesehatan berdasarkan jawaban boolean
def health_risk_score():
    """Fungsi untuk menghitung total skor risiko kesehatan""",
    pertanyaan = [
        "Apakah Anda merokok setiap hari? (Y/T:)",
        "Apakah Anda berolahraga kurang dari 1 jam per minggu? (Y/T):",
        "Apakah Anda sering makan makanan cepat saji (>3x seminggu)? (Y/T):",
        "Apakah jam tidur Anda kurang dari 6 jam per malam? (Y/T):"
    ]

    skor = 0

    #bikin logika jawaban

    for teks_pertanyaan in pertanyaan:
        jawaban = str(input(teks_pertanyaan))

        jawaban = jawaban.upper() 

        if jawaban == "Y":
            skor = skor+5
        elif jawaban == "YA":
            skor = skor+5
        elif jawaban == "T":
            skor = skor+0
        elif jawaban == "TIDAK":
            skor = skor+0
        else:
            print ("Jawaban tidak valid")
    return skor

final_score = health_risk_score()

print(f"\n--- Hasil Analisis Risiko Kesehatan ---")
print(f"Total Skor Risiko Anda : {final_score}")

#Kesimpulan
if final_score <= 5:
    print("Kesimpulan: Risiko Rendah. Pertahankan gaya hidup sehat Anda!") 
elif final_skor <= 15:
    print("Kesimpulan: Risiko Sedang. Ada beberapa area yang perlu ditingkatkan.")
else:
    print("Kesimpulan: Risiko Tinggi. Harap segera konsultasi dengan profesional kesehatan.")  