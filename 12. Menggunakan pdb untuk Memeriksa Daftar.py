import pdb

def process_list(numbers):
    result = []
    for number in numbers:
        pdb.set_trace()  # Mengatur breakpoint
        result.append(number * 2)
    return result

process_list([1, 2, 3])
# Fungsi: Memeriksa elemen saat proses iterasi dalam daftar.
# Kondisi: Ketika Anda ingin memverifikasi nilai elemen dalam operasi daftar.