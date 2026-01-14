import pdb

def incorrect_function():
    result = 1 + "2"  # Ini akan menimbulkan TypeError
    return result

try:
    incorrect_function()
except Exception:
    pdb.post_mortem()  # Debugging setelah terjadi error
# Fungsi: Memperbaiki fungsi yang memiliki kesalahan tipe.
# Kondisi: Ketika Anda ingin memperbaiki error yang telah terjadi.