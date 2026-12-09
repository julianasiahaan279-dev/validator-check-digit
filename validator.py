def cek_isbn10(kode):
    kode = kode.upper()
    if len(kode) != 10 or not kode[:9].isdigit() or not (kode[9].isdigit() or kode[9] == "X"):
        return None
    total = 0
    for i in range(10):
        digit = 10 if kode[i] == "X" else int(kode[i])
        total = total + (10 - i) * digit
    return total, total % 11

def cek_luhn(kode):
    if not kode.isdigit():
        return None
    total = 0
    posisi = 0
    for ch in reversed(kode):
        d = int(ch)
        if posisi % 2 == 1:
            d = d * 2
            if d > 9:
                d = d - 9
        total = total + d
        posisi = posisi + 1
    return total, total % 10

def cek_ean13(kode):
    if len(kode) != 13 or not kode.isdigit():
        return None
    total = 0
    for i in range(13):
        bobot = 1 if i % 2 == 0 else 3
        total = total + bobot * int(kode[i])
    return total, total % 10

print("Pilih jenis kode:")
print("1. ISBN-10")
print("2. Kartu (Luhn)")
print("3. Barcode EAN-13")
pilihan = input("Pilihan (1/2/3): ")
kode = input("Masukkan kode (tanpa strip/spasi): ")

if pilihan == "1":
    hasil = cek_isbn10(kode)
elif pilihan == "2":
    hasil = cek_luhn(kode)
elif pilihan == "3":
    hasil = cek_ean13(kode)
else:
    hasil = None
    print("Pilihan tidak ada")

if hasil is None:
    print("Format kode salah")
else:
    total, sisa = hasil
    print("Total =", total)
    print("Sisa =", sisa)
    if sisa == 0:
        print("VALID")
    else:
        print("TIDAK VALID")
