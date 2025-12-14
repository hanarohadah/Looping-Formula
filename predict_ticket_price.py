# program kalkulator harga tiket yang dinamis, karena harga tiket di bioskop dipengaruhi oleh hari dan usia penonton.
def hitung_harga_tiket():
 
    total_harga = 0
    tambah_penonton = True
    while tambah_penonton:

        usia = int(input("Berapa Usia Penonton?:   "))
        hari = str(input("Hari apa yang kamu pilih?:   ")).lower()
        harga_tiket = 0

        if hari in ["jumat", "sabtu", "minggu"]:
            if usia <= 12:
                harga_tiket = 45000
            elif 13 <= usia <=60:
                harga_tiket = 75000
            else:
                harga_tiket = 55000
        elif hari in ["senin", "selasa", "rabu", "kamis"]:
            if usia <= 12:
                harga_tiket = 35000
            elif 13 <= usia <=60:
                harga_tiket = 50000
            else:
                harga_tiket = 40000
        else:
            print(f"Hari {hari} tidak valid, apabila menuliskan hari Jum'at, hilangkan petik atas menjadi Jumat")
            harga_tiket = 0
        total_harga += harga_tiket

        print(f"Harga tiket penonton ini: IDR {harga_tiket}")
        print(f"Total Harga sementara seluruh penonton adalah : IDR {total_harga}")
        
        lanjut = input("Hitung penonton lain? (Y/T): ").upper()
        if lanjut == "T":
            tambah_penonton = False
    return total_harga
final_price = hitung_harga_tiket()
print("="*40)
print(f"Total Biaya Akhir Tiket: IDR {final_price}")
