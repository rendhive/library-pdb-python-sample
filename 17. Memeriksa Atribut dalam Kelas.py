import pdb

class Vehicle:
    def __init__(self, type_of_vehicle):
        self.type_of_vehicle = type_of_vehicle
        pdb.set_trace()  # Mengatur breakpoint

car = Vehicle("Car")
print(car.type_of_vehicle)
# Fungsi: Memeriksa atribut objek saat diinisialisasi.
# Kondisi: Ketika Anda ingin memahami bagaimana atribut diatur dalam objek kelas.