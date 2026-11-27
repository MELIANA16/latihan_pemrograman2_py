# a. buat list sesuai tempat duduk
penumpang = ["wiliam","kate","anderson","jame","mady"]
print(penumpang)

# b. jones ikut,tambah di posisi terakhir (nomor 6)
penumpang.append("jones")
print(penumpang)

# c. anderson turun di ciamis, diganti grace
penumpang[2] = "grace"
print(penumpang)

# d. cek apakah ada "thompson"
print("thompson" in penumpang)

# e. urutkan sesuai abjad
penumpang.sort()
print(penumpang)

# f. tampilan 6 orang pakai perulangan
for orang in penumpang:
    print(orang)

# g. kereta balik, kosongkan list
penumpang.clear()
print(penumpang)