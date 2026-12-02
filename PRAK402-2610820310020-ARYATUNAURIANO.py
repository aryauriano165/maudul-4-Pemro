Angka = int(input("Masukkan angka: "))

for i in range(1, Angka + 1):
    if i % 2 != 0:
        print(i, end=" ")
print()    
for i in range(Angka, 0, -1):
    if i % 2 == 0:
        print(i, end=" ")
print()