import pdb

def inner_function():
    return 1 / 0

def outer_function():
    return inner_function()

try:
    outer_function()
except ZeroDivisionError:
    pdb.post_mortem()  # Masuk ke debugger setelah exception
# Fungsi: Menggunakan post_mortem untuk menjelajahi call stack setelah exception.
# Kondisi: Ketika Anda ingin melihat riwayat panggilan fungsi yang menyebabkan kesalahan.