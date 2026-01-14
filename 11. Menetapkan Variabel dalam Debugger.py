import pdb

def update_value(val):
    val += 5
    pdb.set_trace()  # Mengatur breakpoint
    return val

result = update_value(10)
print(result)
# Fungsi: Menetapkan dan memeriksa nilai variabel dalam fungsi.
# Kondisi: Ketika Anda ingin memverifikasi perubahan nilai selama eksekusi.