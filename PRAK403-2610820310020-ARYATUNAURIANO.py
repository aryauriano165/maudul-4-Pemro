a = int(input("Masukkan angka pertama (a): "))
b = int(input("Masukkan angka kedua (b): "))

langkah = 1 if a < b else -1

hasil = []
for i in range(abs(a - b) + 1):
    hasil.append(f"{a + i * langkah} {b - i * langkah}")

print(" - ".join(hasil))