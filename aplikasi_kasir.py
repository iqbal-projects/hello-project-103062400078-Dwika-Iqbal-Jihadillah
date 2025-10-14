print("=============WARTEG SEJAHTERA=============")
Pembeli = input("Nama Pembeli : ")
print("Nama pembeli :", Pembeli)

def makanan():
    print("\n=============MENU MAKANAN=============")
    print("1. Nasi telor - Rp.10,000")
    print("2. Nasi ayam - Rp.12,000")
    print("3. Nasi rendang - Rp.15,000")
    nomor = int(input("Masukkan pilihan 1/2/3 : "))
    porsi = int(input("Berapa porsi : "))

    if nomor == 1:
        totalmakanan = porsi * 10000
        makan = "Nasi telor"
    elif nomor == 2:
        totalmakanan = porsi * 12000
        makan = "Nasi ayam"
    elif nomor == 3:
        totalmakanan = porsi * 15000
        makan = "Nasi rendang"
    else:
        print("Pilihan tidak ada di daftar menu\nSilahkan pilih kembali!")
        return makanan()
    print(f"{porsi} {mkan} = Rp.{totalmakanan}")
    return totalmakanan, porsi, makan

def minuman():
    print("\n=============MENU MINUMAN=============")
    print("1. Air mineral - Rp.5,000")
    print("2. Es teh - Rp.6,000")
    print("3. Es jeruk - Rp.8,000")
    nomor = int(input("Masukkan pilihan 1/2/3 : "))
    gelas = int(input("Berapa gelas : "))

    if nomor == 1:
        totalminuman = gelas * 5000
        minum = "Air mineral"
    elif nomor == 2:
        totalminuman = gelas * 6000
        minum = "Es teh"
    elif nomor == 3:
        totalminuman = gelas * 8000
        minum = "Es jeruk"
    else:
        print("Pilihan tidak ada di daftar menu\nSilahkan pilih kembali!")
        return minuman()
    print(f"{gelas} {minum} = Rp.{totalminuman}")
    return totalminuman, gelas, minum

# Main Program
total_makanan, porsi, makanan_dipesan = makanan()
total_minuman, gelas, minuman_dipesan = minuman()
total_semua = total_makanan + total_minuman

print(f"\nTotal yang harus dibayar: Rp.{total_semua}")
uang = int(input("Uang tunai pembeli: Rp."))
kembalian = uang - total_semua

print("\n=============S T R U K B E L I=============")
print("Nama\t\t:", Pembeli)
print("Beli\t\t:", porsi, makanan_dipesan, f"(Rp.{total_makanan})")
print("\t\t:", gelas, minuman_dipesan, f"(Rp.{total_minuman})")
print("Tagihan\t\t: Rp.", total_semua)
print("Dibayar\t\t: Rp.", uang)
print("Kembalian\t: Rp.", kembalian)
print("===========================================")