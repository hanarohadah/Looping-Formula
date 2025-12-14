# Kalkulator dampak diskon terhadap keuntungan

def analisis_diskon_profit():
    transaksi = True
    total_profit_transaksi = 0

    cogs_rate = 0.70

    while transaksi:
        price = float(input("Masukkan harga satuan produk: "))
        qty = int(input("Jumlah Unit yang dibeli adalah: "))

        diskon = 0.0

        if qty >= 10:
            diskon += 0.15
        elif 5 <= qty <= 9:
            diskon += 0.10
        else:
            diskon += 0.0

        print(f"Diskon diterapkan : {diskon * 100}%")

        # Perhitungan profit
        harga_Awal = price * qty
        diskon_jumlah = harga_Awal * diskon
        harga_akhir = harga_Awal - diskon_jumlah

        total_cogs_transaksi = (price * cogs_rate) * qty

        profit = harga_akhir - total_cogs_transaksi

        total_profit_transaksi += profit

        print("\n--- Hasil Perhitungan Transaksi ---")
        print(f"Harga Awal: IDR {harga_Awal:,.0f}")
        print(f"Diskon: IDR {diskon_jumlah:,.0f}")
        print(f"Harga Akhir (Pemasukan): IDR {harga_akhir:,.0f}")
        print(f"Biaya Pokok (COGS): IDR {total_cogs_transaksi:,.0f}")
        print(f"PROFIT BERSIH Transaksi Ini: IDR {profit:,.0f}")
        
        print(f"\nTotal Profit Sesi Kumulatif: IDR {total_profit_transaksi:,.0f}")

        lanjut = input("Analisis transaksi lain? (Y/T): ").upper()
        if lanjut == "T":
            transaksi == False
    return total_profit_transaksi

total_profit = analisis_diskon_profit()
print("\n====== Terimakasih Sudah Berbelanja! ======")
print("=======================================================")
print(f"TOTAL PROFIT BERSIH AKHIR SESI: IDR {total_profit:,.0f}")
print("=======================================================")