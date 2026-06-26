#sistem atm

#tarik tunai
def tarik_tunai (saldo_skrg):
    print("\n---Tarik Tunai---")
    jml = int(input("Masukkan Jumlah Penarikan: Rp. "))

    #syarat: saldo > jumlah penarikan + limit Rp. 10.000
    if saldo_skrg >= (jml + 10000):
        saldo_skrg -= jml
        print(f"Penarikan Berhasil! Sisa saldo: Rp {saldo_skrg}")
    else:
        print("Maaf saldo anda tidak mencukupi")
    return saldo_skrg

#setor tunai
def setor_tunai (saldo_skrg):
    print("\n--Setor Tunai--")
    jml = int(input("Masukkan Jumlah Setor: Rp. "))
    saldo_skrg += jml
    print(f"Setoran Berhasil! Saldo sekarang: Rp. {saldo_skrg}")
    return saldo_skrg

#jalan
def proses_atm():

    pinku = "11111"
    saldoku = 35000000

    print("===Selamat Datang di ATM")
    pin_nana = input("Masukkan PIN anda: ")
    if pin_nana == pinku:
        print("Login Berhasil!")

    #bikin perulangan pake while
    while True:
        print("\n---Menu ATM---")
        print("1. Cek Saldo")
        print("2. Tarik Tunai")
        print("3. Setor Tunai")
        print("4. Keluar")

        pil = input("Pilih Menu (1/2/3/4): ")
        
        #percabangan buar respon menu
        if pil == "1":
            print(f"Saldo anda saat ini: Rp. {saldoku}")
        elif pil == "2":
            saldoku = tarik_tunai (saldoku)
        elif pil == "3":
            saldoku = setor_tunai (saldoku)
        elif pil == "4":
            print("Terima kasih telah menggunakan ATM. Sampai jumpa!")
            break  #buat berhenti
        else:
                print("Pilihan tidak valid, silakan coba lagi.")
    else:
        print("PIN salah. Transaksi dibatalkan.")
proses_atm()