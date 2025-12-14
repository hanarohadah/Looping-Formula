import pandas as pd
import numpy as np
import os
from datetime import datetime # Import ini agar ekspor_to_csv berfungsi

data_karyawan_list = []
# ... (fungsi analisa_bonus_karyawan, show_data_karyawan, dan ekspor_to_csv dimodifikasi)

def analisa_bonus_karyawan():
    global data_karyawan_list
    total_bonus_karyawan = 0.0
    karyawan_lain = True

    print("\n=============================================")
    print("      SISTEM ANALISIS BONUS KARYAWAN v2.0    ")
    print("=============================================")

    while karyawan_lain:
        print("===== Input Data Baru ====")
        nama_input = input("Masukkan Nama Lengkap Karyawan: ")
        nama = nama_input.upper() # Perbaikan: Gunakan UPPER untuk konsistensi
        
        try:
            # Perbaikan: Menggunakan f-string di input
            skor_kpi = float(input(f"Masukkan Skor KPI {nama} (1.0-5.0): "))
            skor_asesmen = float(input(f"Masukkan Skor Asesmen {nama} (1.0-5.0): "))
            gaji = int(input(f"Masukkan Gaji Bulanan {nama} (Rp): "))

            if not (1 <= skor_kpi <= 5 and 1 <= skor_asesmen <= 5):
                print("❌ Eror: Skor KPI atau Asesmen harus antara 1.0 sampai 5.0. Data ini dilewati.")
                continue
                
        except ValueError:
            print("❌ Input tidak valid. Silakan masukkan angka yang benar.")
            continue
            
        bonus = 0.0
        kategori_bonus = "Bronze" # Default kategori

        if skor_kpi == 5 and skor_asesmen >= 4:
            bonus = gaji * 0.20
            kategori_bonus = "Platinum 20%"
        elif skor_kpi >= 4 and skor_asesmen >= 3:
            bonus = gaji * 0.10
            kategori_bonus = "Gold 10%"
        elif skor_kpi >= 3 and skor_asesmen >= 3:
            bonus = gaji * 0.05
            kategori_bonus = "Silver 5%"
        else:
            bonus = 0.0
            kategori_bonus = "Bronze 0%"

        total_bonus_karyawan += bonus
        print(f"Total bonus karyawan {nama} adalah : {bonus:,.2f}")

        data_karyawan = {
            "Nama": nama,
            "Skor_KPI": skor_kpi,
            "Skor_Asesmen": skor_asesmen,
            "Gaji": gaji,
            "Kategori_Bonus": kategori_bonus,
            "Bonus": bonus
        }
        data_karyawan_list.append(data_karyawan)
        print(f"✅ Data {nama} telah disimpan.")

        lanjut = input("Lanjutkan analisis bonus untuk karyawan lain? Ya/Tidak (Y/T): ").upper()

        if lanjut == "TIDAK" or lanjut =="T":
            karyawan_lain = False
            
    return total_bonus_karyawan, data_karyawan_list

def show_data_karyawan(df):
    if df.empty:
        print("\n Database masih kosong. Tidak ada data untuk ditampilkan.")
        return pd.DataFrame()
    
    # ... (logika show_data_karyawan lainnya)
    print("\n=============================================")
    print("         DATA KARYAWAN DAN BONUS          ")
    print("=============================================")
    
    df_copy = df.copy()
    # Pastikan data yang diformat adalah data numerik sebelum diubah ke string
    df_copy['Gaji'] = df_copy['Gaji'].apply(lambda x: f"Rp {x:,.0f}")
    df_copy['Bonus'] = df_copy['Bonus'].apply(lambda x: f"Rp {x:,.0f}")

    print(df_copy)
    print("=============================================")

    # ... (logika edit)
    while True:
        edit_choice = input("Apakah anda ingin mengedit data karyawan? Ya/Tidak (Y/T): ").upper()
        if edit_choice == "T" or edit_choice == "TIDAK":
           return df
        elif edit_choice == "Y" or edit_choice == "YA":
            try:
                idx_edit = int(input("Masukkan nomor indeks data karyawan yang ingin diedit (mulai dari 0): "))
                if idx_edit not in df.index:
                    print("Indeks tidak valid. Silakan coba lagi.")
                    continue

                # Mendapatkan nilai lama (Pastikan data di df diubah kembali ke numerik untuk perhitungan)
                data_lama_gaji = int(df.loc[idx_edit, "Gaji"].replace('Rp ', '').replace('.', '').replace(',', ''))
                
                print(f"\n---Data saat ini untuk indeks {idx_edit} ({df.loc[idx_edit, "Nama"]})---")
                
                new_gaji_str = input(f"Gaji baru (Rp {data_lama_gaji:,.0f}): ")
                new_skor_kpi_str = input(f"Skor KPI baru ({df.loc[idx_edit, "Skor_KPI"]}): ")
                new_skor_asesmen_str = input(f"Skor Asesmen baru ({df.loc[idx_edit, "Skor_Asesmen"]}): ")

                # Konversi input user atau gunakan nilai lama
                new_gaji = int(new_gaji_str) if new_gaji_str else data_lama_gaji
                new_kpi = float(new_skor_kpi_str) if new_skor_kpi_str else df.loc[idx_edit, 'Skor_KPI']
                new_asesmen = float(new_skor_asesmen_str) if new_skor_asesmen_str else df.loc[idx_edit, 'Skor_Asesmen']

                # recalculate bonus
                if 1 <= new_kpi <= 5 and 1 <= new_asesmen <= 5:
                    if new_kpi == 5 and new_asesmen >= 4:
                        new_bonus = new_gaji * 0.20
                        new_kategori = "Platinum 20%"
                    elif new_kpi >= 4 and new_asesmen >= 3:
                        new_bonus = new_gaji * 0.10
                        new_kategori = "Gold 10%"
                    elif new_kpi >= 3 and new_asesmen >= 3:
                        new_bonus = new_gaji * 0.05
                        new_kategori = "Silver 5%"
                    else:
                        new_bonus = 0.0
                        new_kategori = "Bronze 0%"

                    # update dataframe
                    df.loc[idx_edit, "Gaji"] = new_gaji # Update dengan nilai integer bersih
                    df.loc[idx_edit, "Skor_KPI"] = new_kpi
                    df.loc[idx_edit, "Skor_Asesmen"] = new_asesmen
                    df.loc[idx_edit, "Bonus"] = new_bonus
                    df.loc[idx_edit, "Kategori_Bonus"] = new_kategori
                    
                    print(f"✅ Data untuk indeks {idx_edit} telah diperbarui. Bonus baru: Rp {new_bonus:,.0f}")
                    # Tampilkan ulang data setelah edit
                    # Kita harus panggil fungsi show_data_karyawan(df) secara manual
                else:
                    print("❌ Error: Skor baru harus antara 1.0 sampai 5.0. Pembatalan edit")

            except ValueError:
                print("❌ Input tidak valid. Silakan masukkan angka yang benar.")
        else:
            print("Pilihan tidak dikenal.")
    return df

# Ekspor ke CSV
def ekspor_to_csv(df):
    if df.empty:
        print("\n Database masih kosong. Tidak ada yang bisa diekspor.")
        return # SOLUSI 2: Pastikan return di sini

    # SOLUSI 2: Pindahkan kode ekspor ke luar blok if empty
    filename = f"Laporan_Bonus_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    
    # Kolom yang diminta
    kolom_ekspor = ["Nama", "Skor_KPI", "Skor_Asesmen", "Gaji", "Kategori_Bonus", "Bonus"]
    # SOLUSI 3: Gunakan double bracket untuk memilih kolom
    df_ekspor = df[kolom_ekspor].copy()

    # Pastikan data berupa numerik murni untuk CSV
    df_ekspor['Gaji'] = pd.to_numeric(df_ekspor['Gaji'], errors='coerce')
    df_ekspor['Bonus'] = pd.to_numeric(df_ekspor['Bonus'], errors='coerce')

    try:
        df_ekspor.to_csv(filename, index=False)  

        total_bonus_semua = np.sum(df_ekspor['Bonus'].values)
        print(f"\n✅ Data berhasil diekspor ke file {filename}.")
        print(f"Total budget bonus yang diberikan: Rp {total_bonus_semua:,.2f}")

    except Exception as e:
        print(f"❌ Gagal mengekspor data ke CSV. Error: {e}")
        return

# === MAIN PROGRAM (Perbaikan Eksekusi Utama) ===
total_bonus, data_karyawan_list = analisa_bonus_karyawan()
df_karyawan = pd.DataFrame(data_karyawan_list)

print(f"\n💰 Total bonus yang diberikan kepada semua karyawan (Saat Input): Rp {total_bonus:,.2f}")
print("\n📊 Menampilkan data karyawan dan bonus mereka:")

# SOLUSI 1: Panggil fungsi dengan kurung () dan passing DataFrame
if not df_karyawan.empty:
    df_karyawan = show_data_karyawan(df_karyawan)

# Ekspor ke CSV
ekspor_to_csv(df_karyawan)