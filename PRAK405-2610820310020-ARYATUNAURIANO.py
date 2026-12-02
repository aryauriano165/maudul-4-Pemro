a = int(input("Masukkan a: "))
b = int(input("Masukkan b: "))

total = 0

for i in range(1, a + 1):
    suku = []
    jumlah = 0

    for k in range(i, 0, -1):
        suku.append(f"({k} * {b})")
        jumlah += k * b

    print(" + ".join(suku), "=", jumlah)
    total += jumlah

print(total)