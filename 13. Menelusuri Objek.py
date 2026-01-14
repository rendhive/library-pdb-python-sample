import pdb

class Person:
    def __init__(self, name):
        self.name = name
        pdb.set_trace()  # Mengatur breakpoint

    def greet(self):
        return f"Hello, {self.name}!"

person = Person("Alice")
print(person.greet())
# Fungsi: Memeriksa nilai atribut objek saat membuat instansi objek.
# Kondisi: Ketika Anda ingin melihat nilai yang terkait dengan instansi objek.