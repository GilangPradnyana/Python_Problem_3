# Input data
X = int(input("Biaya produksi per ganci (X): "))
Y = int(input("Biaya produksi 10 ganci sekaligus (Y): "))
Z = int(input("Harga mesin produksi (Z): "))
W = int(input("Harga jual per ganci (W): "))

# Hitung profit per batch 10 ganci
profit_batch = 10 * W - Y

# Hitung jumlah batch penuh yang bisa menutup modal
jumlah_batch = Z // profit_batch

# Hitung sisa modal yang belum tertutup
sisa_modal = Z - (jumlah_batch * profit_batch)

# Hitung profit per ganci satuan
profit_satuan = W - X

# Hitung tambahan ganci satuan yang dibutuhkan
tambahan_ganci = (sisa_modal + profit_satuan - 1) // profit_satuan   # trik agar membulatkan ke atas

# Total ganci = batch penuh + tambahan
total_ganci = jumlah_batch * 10 + tambahan_ganci

print("BEP tercapai setelah menjual", total_ganci, "ganci")
