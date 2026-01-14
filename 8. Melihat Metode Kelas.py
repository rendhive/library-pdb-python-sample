import pdb

class Calculator:
    def add(self, x, y):
        pdb.set_trace() # Mengatur breakpoint
        return x + y

calc = Calculator()
result = calc.add(3, 4)
print(result)
# Fungsi: Menggunakan pdb untuk memeriksa metode dalam kelas saat dieksekusi.
# Kondisi: Ketika Anda ingin memeriksa state objek di dalam metode.