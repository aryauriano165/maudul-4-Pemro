NAMA = "Arya Tuna Uriano" 

while True:
    print("Pilih program")
    print("1. Penjumlahan")
    print("2. Pengurangan")
    print("3. Perkalian")
    print("4. Pembagian")
    print("5. Exit")

    try:
        pilihan = int(input("Masukkan Pilihan : "))
    except ValueError:
        print("Input anda salah, silahkan coba lagi")
        continue
    except EOFError:
        break

    if pilihan == 5:
        print(f"Terimakasih, telah menggunakan kalkulator {NAMA}")
        break

    if pilihan not in (1, 2, 3, 4):
        print("Input anda salah, silahkan coba lagi")
        continue

    a = float(input("Masukkan nilai pertama : "))
    b = float(input("Masukkan nilai kedua : "))

    if pilihan == 1:
        operasi, hasil = "penjumlahan", a + b
    elif pilihan == 2:
        operasi, hasil = "pengurangan", a - b
    elif pilihan == 3:
        operasi, hasil = "perkalian", a * b
    else:
        if b == 0:
            print("Pembagian dengan nol tidak dapat dilakukan")
            continue
        operasi, hasil = "pembagian", a / b

    print(f"Hasil {operasi} antara {a:.2f} dengan {b:.2f} adalah {hasil:.2f}")
