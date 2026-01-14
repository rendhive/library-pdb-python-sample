import pdb

def calculate_area(radius):
    area = 3.14 * radius**2
    pdb.set_trace()  # Mengatur breakpoint
    return area

print(calculate_area(5))
# Fungsi: Memeriksa nilai area sebelum dikembalikan.
# Kondisi: Ketika Anda ingin memverifikasi hasil sebelum fungsi selesai.