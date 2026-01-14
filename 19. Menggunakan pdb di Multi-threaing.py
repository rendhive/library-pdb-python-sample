import pdb
import threading

def worker():
    pdb.set_trace()  # Mengatur breakpoint di dalam thread
    print("Worker thread is running")

thread = threading.Thread(target=worker)
thread.start()
thread.join()
# Fungsi: Menggunakan pdb dalam skenario threading.
# Kondisi: Ketika Anda ingin memeriksa keadaan thread aktif dalam debugging.