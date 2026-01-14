import pdb

def factorial(n):
    if n == 0:
        return 1
    else:
        pdb.set_trace()  # Mengatur breakpoint
        return n * factorial(n - 1)

print(factorial(5))
# Fungsi: Memeriksa nilai selama rekursi dalam menghitung faktorial.
# Kondisi: Ketika Anda ingin melihat alur dari fungsi rekursif selama eksekusi.