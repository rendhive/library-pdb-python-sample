import pdb

def data_processing(data):
    if not data:
        raise ValueError("Data tidak boleh kosong!")
    
    # Lakukan pemrosesan...
    return data.upper()

try:
    data_processing("")
except ValueError:
    pdb.post_mortem()  # Debugging setelah terjadi exception
# Fungsi: Menelusuri kesalahan dalam pengolahan data ketika data tidak valid.
# Kondisi: Ketika Anda ingin menangkap permasalahan umum yang sering terjadi.