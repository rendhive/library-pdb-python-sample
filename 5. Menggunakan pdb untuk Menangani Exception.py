import pdb

def divide(x, y):
    pdb.set_trace()  # Mengatur breakpoint
    return x / y

try:
    divide(5, 0)
except ZeroDivisionError:
    print("Dibagi dengan nol!")
# Fungsi: Menangkap exception dalam fungsi dan memeriksa call stack.
# Kondisi: Ketika Anda ingin memeriksa alasan mengapa exception terjadi.