isbn = input("Masukkan ISBN-10 (tanpa strip): ").upper()

if len(isbn) != 10 or not isbn[:9].isdigit() or not (isbn[9].isdigit() or isbn[9] == "X"):
    print("Format salah: 9 digit angka, digit ke-10 angka atau X")
else:
    total = 0
    for i in range(10):
        if isbn[i] == "X":
            digit = 10
        else:
            digit = int(isbn[i])
        bobot = 10 - i
        total = total + bobot * digit

    print("Total =", total)
    print("Sisa bagi 11 =", total % 11)

    if total % 11 == 0:
        print("ISBN VALID")
    else:
        print("ISBN TIDAK VALID")
