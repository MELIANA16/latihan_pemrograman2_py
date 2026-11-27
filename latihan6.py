hari_pertama = {"keju","tepung","garam","gula","coklat"}
hari_kedua = {"garam","gula","coklat","kecap"}
print("a. hari pertama:",hari_pertama)
print("a. hari kedua:",hari_kedua)

hari_kedua.add("keju")
print("\nc.setelah tambah keju di hari kedua:",hari_kedua)

sama = hari_pertama.intersection(hari_kedua)
print("\nc.barang yang sama hari pertama & kedua:",hari_kedua)

hanya_hari_pertama = hari_pertama.difference(hari_kedua)
print("d. hanya di hari pertama:",hanya_hari_pertama)

hari_pertama.remove("garam")
print("\ne. setelah hapus garam di hari pertama:",hari_pertama)

hanya_hari_kedua = hari_kedua.difference(hari_pertama)
print("f. hanya di hari kedua:", hanya_hari_kedua)

tidak_sama = hari_pertama.symmetric_difference(hari_kedua)
print("g.barang yang tidak sama:",tidak_sama)

semua = hari_pertama.union(hari_kedua)
print("\nh. semua keperluan:",semua)

print("i. hari pertama(akhir):",hari_pertama)
print("i. hari kedua (akhir):",hari_kedua)
