Angka = int(input("Masukkan angka: "))
Penanda = input("Masukkan penanda: ")

for i in range(1, 51):
    if i % Angka == 0:
        print(Penanda, end=" ")
    else:
        print(i, end=" ")
