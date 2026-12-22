nama = input("masukkan nama:")
nim = input("masukkan nim:")

print("====== ANALISIS NIM ======")

dua_digit = nim [-2:]
angka = int(dua_digit)

print("nama:",nama.title())
print("nim :",nim)
print("dua digit akhir:",dua_digit)

#TODO 1 : if-else untuk genap / ganjil
if angka % 2 == 0:
    print("genap")
else:
    print("ganjil")

#TODO 2 : if-else untuk angka >= 50    
if angka >= 50 :
    print("50 atau lebih")
else:
    print("kurang dari 50")

print("===========================")    
