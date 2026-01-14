import pdb

for i in range(10):
    if i == 5:
        pdb.set_trace()  # Hijau breakpoint saat i sama dengan 5
    print(i)
# Fungsi: Menghentikan eksekusi saat kondisi tertentu terpenuhi dalam loop.
# Kondisi: Ketika Anda ingin mengecek kondisi dalam iterasi loop.