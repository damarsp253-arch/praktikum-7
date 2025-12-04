class DaftarNilaiMahasiswa:
    def __init__(self):
        self.data = {}

    def tambah(self, nama, nilai):
        """Menambah data mahasiswa."""
        if nama in self.data:
            print(f"Data atas nama {nama} sudah ada.")
        else:
            self.data[nama] = nilai
            print(f"Data mahasiswa {nama} berhasil ditambahkan.")

    def tampilkan(self):
        """Menampilkan seluruh data mahasiswa."""
        if not self.data:
            print("Belum ada data.")
        else:
            print("\nDaftar Nilai Mahasiswa:")
            for nama, nilai in self.data.items():
                print(f"- {nama}: {nilai}")

    def hapus(self, nama):
        """Menghapus data berdasarkan nama."""
        if nama in self.data:
            del self.data[nama]
            print(f"Data mahasiswa {nama} telah dihapus.")
        else:
            print(f"Data mahasiswa {nama} tidak ditemukan.")

    def ubah(self, nama, nilai_baru):
        """Mengubah data nilai mahasiswa berdasarkan nama."""
        if nama in self.data:
            self.data[nama] = nilai_baru
            print(f"Nilai mahasiswa {nama} berhasil diubah.")
        else:
            print(f"Data mahasiswa {nama} tidak ditemukan.")


# Contoh penggunaan
if __name__ == "__main__":
    daftar = DaftarNilaiMahasiswa()

    daftar.tambah("Andi", 85)
    daftar.tambah("Budi", 90)
    daftar.tampilkan()

    daftar.ubah("Andi", 95)
    daftar.hapus("Budi")
    daftar.tampilkan()