#pesan tiket konser

def tkt_konser():
    #dict utk simpan kategori tiket
    dft_tiket = {
        "VIP": 3000000,
        "FESTIVAL": 850000,
        "CAT 1": 400000
    }

    #list kosong utk nampung nama-nama pembeli
    dft_cust = []
    print("====SISTEM PEMESANAN TIKET KONSER NANA FAIR====")

    #pakai loop while utk melayani byk pembeli
    while True:
        print("\n--- Kategori Tiket yang Tersedia ----")
        print("VIP      : 3000000")
        print("FESTIVAL : 850000")
        print("CAT 1    : 400000")
        print("=======================================")

        nm = input("Masukkan nama pembeli: ")
        kategori = input("Pilih kategori (VIP/FESTIVAL/CAT 1): ") .upper()

        #harga dikalikan jml tiket
        if kategori in dft_tiket:
            jml_tiket = int(input("Mau beli berapa tiket?: "))

            total_byr = dft_tiket[kategori] * jml_tiket
            print (f"Total yang harus dibayar oleh {nm}: Rp. {total_byr}")

            #masukkin nama pembeli ke list pakai .append()
            dft_cust.append(nm)
            print(f"Berhasil! Tiket {kategori} atas nama {nm} sudah dipesan")
        else: 
            print("Kategori tiket tidak valid")
        print("======================================")

        #tanya ada pembali lain atau tdk
        ask = input("Apakah ada pembeli lain? (y/n): ").lower
        if ask == "n":
            break #berhenti kalo ga ada pembeli lagi

    #bikin struk, .len() = menghitung total
    print("\n=== DAFTAR PEMBELI HARI INI===")
    print(f"Total pembeli sukses: {len(dft_cust)} orang")

    #tampilkan semua nama, enumarate utk auto numbering
    for i, nm in enumerate(dft_cust, start=1):
        print(f"{i}. {nm}")

tkt_konser()