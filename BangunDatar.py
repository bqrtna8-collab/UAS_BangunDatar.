#Daftar Nama Bangun
Daftar_Bangun = ["Segitiga","Lingkaran","Persegi","Persegi panjang","Jajar genjang","Belah ketupat"]

#Bagian Rumus
def luas_segitiga():
    a = int(input("alas:"))
    t = int(input("tinggi:"))
    print("Luasnya adalah =", 0.5 * a * t)
def luas_lingkaran():
    r = int(input("jari-jari:"))
    print("Luasnya adalah =", 3.14 * r * r)
def luas_persegi():
    s = int(input("sisi:"))
    print("Luasnya adalah =", s * s)
def luas_persegi_panjang():
    p = int(input("panjang:"))
    l = int(input("lebar:"))
    print("Luasnya adalah =", p * l)
def luas_jajar_genjang():
    a = int(input("alas:"))
    t = int(input("tinggi:"))
    print("Luasnya adalah =", a * t)
def luas_belah_ketupat():
    d1 = int(input("Diagonal 1:"))
    d2 = int(input("diagonal 2:"))
    print("Luasnya adalah =", 0.5 * d1 * d2)

#Program Mulai
nama = input("nama :")
ulang = "ya"

while ulang == "ya":
    print("\n--- Pilih bangun datar ---")
    print("1.", Daftar_Bangun[0])
    print("2.", Daftar_Bangun[1])
    print("3.", Daftar_Bangun[2])
    print("4.", Daftar_Bangun[3])
    print("5.", Daftar_Bangun[4])
    print("6.", Daftar_Bangun[5])

    pilih = input ("pilih nomor (1-6):")

    if pilih == "1":
        luas_segitiga()
    elif pilih == "2":
        luas_lingkaran()
    elif pilih == "3":
        luas_persegi()
    elif pilih == "4":
        luas_persegi_panjang()
    elif pilih == "5":
        luas_jajar_genjang()
    elif pilih == "6":
        luas_belah_ketupat()
    else:
        print("pilihan salah")

    #Konfirmasi buat stop atau lanjut
    ulang = input("mau dihitung lanjut yang lain? (ya/tidak):")
    print("selesai, terimakasihya" + nama)

