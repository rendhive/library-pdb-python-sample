import pdb

def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            pdb.set_trace()  # Mengatur breakpoint
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

bubble_sort([64, 34, 25, 12, 22, 11, 90])
# Fungsi: Memeriksa kondisi pengurutan dan nilai array saat iterasi.
# Kondisi: Ketika Anda ingin mendebug algoritma pengurutan.