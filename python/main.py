import math

print("PROGRAM DISTRIBUSI FREKUENSI")
print("-" * 35)

# Input data
data_input = input("Masukkan data numerik (pisahkan dengan spasi): ")
data = list(map(int, data_input.split()))

# Validasi jumlah data
if len(data) < 10:
    print("Jumlah data harus minimal 30!")
else:
    # Mengurutkan data
    data.sort()

    # Banyak data
    n = len(data)

    # Menentukan jumlah kelas (Rumus Sturges)
    k = round(1 + 3.3 * math.log10(n))

    # Menentukan nilai minimum dan maksimum
    data_min = min(data)
    data_max = max(data)

    # Menghitung jangkauan dan panjang kelas
    jangkauan = data_max - data_min
    panjang_kelas = math.ceil(jangkauan / k)

    print("\nJumlah data        :", n)
    print("Jumlah kelas       :", k)
    print("Panjang kelas      :", panjang_kelas)

    # Membuat tabel distribusi frekuensi
    print("\nTABEL DISTRIBUSI FREKUENSI")
    print("-" * 40)
    print("No\tInterval Kelas\tFrekuensi")

    batas_bawah = data_min
    total_frekuensi = 0

    for i in range(k):
        batas_atas = batas_bawah + panjang_kelas - 1
        frekuensi = 0

        for nilai in data:
            if batas_bawah <= nilai <= batas_atas:
                frekuensi += 1

        total_frekuensi += frekuensi
        print(f"{i+1}\t{batas_bawah} - {batas_atas}\t{frekuensi}")
        batas_bawah = batas_atas + 1

    print("-" * 40)
    print("Total Frekuensi :", total_frekuensi)

    # Menentukan kelas dengan frekuensi tertinggi
    batas_bawah = data_min
    frek_tertinggi = 0
    kelas_tertinggi = ""

    for i in range(k):
        batas_atas = batas_bawah + panjang_kelas - 1
        frekuensi = 0

        for nilai in data:
            if batas_bawah <= nilai <= batas_atas:
                frekuensi += 1

        if frekuensi > frek_tertinggi:
            frek_tertinggi = frekuensi
            kelas_tertinggi = f"{batas_bawah} - {batas_atas}"

        batas_bawah = batas_atas + 1

    print("\nKelas dengan frekuensi tertinggi:", kelas_tertinggi)
    print("Frekuensi tertinggi             :", frek_tertinggi)