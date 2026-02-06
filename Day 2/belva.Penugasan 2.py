# Definisikan kelas Contact
class Contact:
    def __init__(self, nama, nomor_telepon, email):
        self.nama = nama
        self.nomor_telepon = nomor_telepon
        self.email = email

    def tampilkan_info(self):
        print(f"Nama: {self.nama}")
        print(f"Nomor Telepon: {self.nomor_telepon}")
        print(f"Email: {self.email}")
        print()

# Definisikan kelas AddressBook untuk mengelola daftar kontak
class AddressBook:
    def __init__(self):
        self.daftar_kontak = []

    def tambah_kontak(self, kontak):
        self.daftar_kontak.append(kontak)

    def tampilkan_semua_kontak(self):
        print("Daftar Kontak:")
        for kontak in self.daftar_kontak:
            kontak.tampilkan_info()

# Program utama
if __name__ == "__main__":
    # Membuat objek AddressBook
    address_book = AddressBook()

    # Membuat objek Contact
    kontak1 = Contact("John Doe", "123456789", "johndoe@example.com")
    kontak2 = Contact("Jane Smith", "987654321", "janesmith@example.com")

    # Menambahkan kontak ke address book
    address_book.tambah_kontak(kontak1)
    address_book.tambah_kontak(kontak2)

    # Menampilkan semua kontak yang ada
    address_book.tampilkan_semua_kontak()

