kode = input("Masukkan kode barcode EAN-13: ")

if len(kode) != 13 or not kode.isdigit():
    print("Harus 13 digit angka")
else:
    total = 0
    for i in range(13):
        digit = int(kode[i])
        if i % 2 == 0:
            bobot = 1
        else:
            bobot = 3
        total = total + bobot * digit

    print("Total =", total)
    print("Sisa bagi 10 =", total % 10)

    if total % 10 == 0:
        print("BARCODE VALID")
    else:
        print("BARCODE TIDAK VALID")
