import pdb

def check_context():
    a = 2
    b = 3
    pdb.set_trace()  # Mengatur breakpoint
    return a + b

check_context()
# Fungsi: Memeriksa context dalam fungsi untuk memahami eksekusi.
# Kondisi: Ketika Anda ingin menyelidiki konteks di mana kode dijalankan.