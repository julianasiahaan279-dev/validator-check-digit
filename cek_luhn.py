nomor = input("Masukkan nomor kartu: ")

if not nomor.isdigit():
    print("Hanya boleh angka")
else:
    total = 0
    posisi = 0
    for ch in reversed(nomor):
        d = int(ch)
        if posisi % 2 == 1:
            d = d * 2
            if d > 9:
                d = d - 9
        total = total + d
        posisi = posisi + 1

    print("Total =", total)
    print("Sisa bagi 10 =", total % 10)

    if total % 10 == 0:
        print("NOMOR VALID")
    else:
        print("NOMOR TIDAK VALID")
