#kasir

def ksr_kopi():
    print("===SELAMAT DATANG DI KEDAI KOPI NANA===")
    print("Menu Hari Ini: ")
    print("1. Kopi Susu Gula Aren : Rp. 20.000")
    print("2. Americano           : Rp. 12.000")
    print("3. Matcha Latte        : Rp. 25.000")
    print("=======================================")

    #input pesanan
    pil_kopi = input("Pilih nomor menu (1/2/3): ")
    jml = int(input("Mau beli berapa gelas? :"))

    price = 0

    #nentuin harga
    if pil_kopi == "1":
        price = 20000
        menu = "Kopi Susu Gula Aren"
    elif pil_kopi == "2":
        price = 12000
        menu = "Americano"
    elif pil_kopi == "3":
        price = 25000
        menu = "Matcha Latte"
    else:
        print("Menu tidak sesuai! Transaksi dibatalkan")
        return #keluar dan balik lg ke awal
    
    total_hrg = price*jml
    print(f"\nSubtotal ({jml}x{menu}): Rp. {total_hrg}")
    
    #total belanja di atas Rp.50.000 dapat diskon 10%
    if total_hrg >= 50000:
        diskon = total_hrg * 0.10
        total_hrg -= diskon
        print(f"Selamat! Kamu dapat diskon 10% Rp. {int(diskon)}")
    else:
        diskon = 0
    print(f"Total yang harus dibayar: Rp. {int(total_hrg)}")
    print("===============================================")

    #proses bayar
    byr_kopi = int(input("Masukkan nominal uang pembayaran: Rp. "))

    if byr_kopi >= total_hrg:
        kembalian = byr_kopi - total_hrg
        print(f"Pembayaran berhasil! Kembalian Anda : Rp. {int(kembalian)}")
    else:
        print("Maaf, uang Anda kurang! Transaksi dibatalkan")

ksr_kopi()