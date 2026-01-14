import pdb

def fast_compute(n):
    pdb.set_trace()  # Mengatur breakpoint
    if n == 0:
        return 1
    return n * fast_compute(n - 1)

print(fast_compute(3))
# Fungsi: Memastikan kecepatan eksekusi tanpa kehilangan konteks.
# Kondisi: Ketika Anda ingin memantau kecepatan fungsi recursif.