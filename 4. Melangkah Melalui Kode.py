import pdb

def compute():
    a = 10
    b = 20
    pdb.set_trace()  # Mengatur breakpoint
    c = a + b
    return c

result = compute()
print(result)
# Fungsi: Menggunakan pdb untuk melangkah melalui setiap baris kode dan memeriksa.
# Kondisi: Ketika Anda ingin melihat bagaimana nilai berubah saat baris dieksekusi.