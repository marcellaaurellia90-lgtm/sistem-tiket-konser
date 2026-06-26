import csv

FILE_CSV = "tiket_konser.csv"

# =========================
# QUEUE
# =========================
antrian = []


# =========================
# LINKED LIST
# =========================
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def tambah(self, data):
        node_baru = Node(data)

        if self.head is None:
            self.head = node_baru
        else:
            current = self.head

            while current.next:
                current = current.next

            current.next = node_baru


daftar_pemesanan = LinkedList()


# =========================
# PROGRAM UTAMA
# =========================
while True:

    print("\n" + "=" * 40)
    print(" SISTEM PEMESANAN TIKET KONSER ")
    print("=" * 40)
    print("1. Tambah Pemesanan")
    print("2. Lihat Semua Pemesanan")
    print("3. Cari Pemesanan")
    print("4. Update Pemesanan")
    print("5. Hapus Pemesanan")
    print("6. Urutkan Data")
    print("7. Lihat Antrian")
    print("8. Keluar")

    pilihan = input("\nPilih Menu (1-8): ")

    # =========================
    # CREATE
    # =========================
    if pilihan == "1":

        id_tiket = input("ID Tiket: ")
        nama = input("Nama Pembeli: ")
        konser = input("Nama Konser: ")
        kategori = input("Kategori Tiket: ")
        jumlah = input("Jumlah Tiket: ")
        total = input("Total Harga: ")

        with open(FILE_CSV, "a", newline="") as file:
            writer = csv.writer(file)

            writer.writerow([
                id_tiket,
                nama,
                konser,
                kategori,
                jumlah,
                total
            ])

        # Queue
        antrian.append(nama)

        # Linked List
        daftar_pemesanan.tambah(nama)

        print("Data berhasil ditambahkan!")

    # =========================
    # READ
    # =========================
    elif pilihan == "2":

        try:
            with open(FILE_CSV, "r") as file:
                reader = csv.reader(file)

                print("\n===== DATA PEMESANAN =====")

                for row in reader:
                    print(row)

        except FileNotFoundError:
            print("File CSV belum ada!")

    # =========================
    # SEARCH
    # =========================
    elif pilihan == "3":

        cari_id = input("Masukkan ID Tiket: ")
        ditemukan = False

        try:
            with open(FILE_CSV, "r") as file:
                reader = csv.reader(file)

                for row in reader:

                    if len(row) > 0 and row[0] == cari_id:
                        print("\n===== DATA DITEMUKAN =====")
                        print(row)

                        ditemukan = True
                        break

            if not ditemukan:
                print("Data tidak ditemukan!")

        except FileNotFoundError:
            print("File CSV belum ada!")

    # =========================
    # UPDATE
    # =========================
    elif pilihan == "4":

        id_cari = input("Masukkan ID Tiket yang akan diupdate: ")

        data_baru = []
        ditemukan = False

        with open(FILE_CSV, "r") as file:
            reader = csv.reader(file)

            for row in reader:

                if len(row) > 0 and row[0] == id_cari:

                    ditemukan = True

                    nama = input("Nama Pembeli Baru: ")
                    konser = input("Nama Konser Baru: ")
                    kategori = input("Kategori Baru: ")
                    jumlah = input("Jumlah Tiket Baru: ")
                    total = input("Total Harga Baru: ")

                    row = [
                        id_cari,
                        nama,
                        konser,
                        kategori,
                        jumlah,
                        total
                    ]

                data_baru.append(row)

        if ditemukan:

            with open(FILE_CSV, "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerows(data_baru)

            print("Data berhasil diupdate!")

        else:
            print("Data tidak ditemukan!")

    # =========================
    # DELETE
    # =========================
    elif pilihan == "5":

        id_hapus = input("Masukkan ID Tiket yang akan dihapus: ")

        data_baru = []
        ditemukan = False

        with open(FILE_CSV, "r") as file:
            reader = csv.reader(file)

            for row in reader:

                if len(row) > 0 and row[0] == id_hapus:
                    ditemukan = True
                    continue

                data_baru.append(row)

        if ditemukan:

            with open(FILE_CSV, "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerows(data_baru)

            print("Data berhasil dihapus!")

        else:
            print("Data tidak ditemukan!")

    # =========================
    # SORTING (BUBBLE SORT)
    # =========================
    elif pilihan == "6":

        data = []

        with open(FILE_CSV, "r") as file:
            reader = csv.reader(file)

            for row in reader:
                data.append(row)

        n = len(data)

        for i in range(n):
            for j in range(0, n - i - 1):

                if data[j][1] > data[j + 1][1]:
                    data[j], data[j + 1] = data[j + 1], data[j]

        print("\n===== DATA TERURUT =====")

        for row in data:
            print(row)

    # =========================
    # QUEUE
    # =========================
    elif pilihan == "7":

        print("\n===== ANTRIAN PEMESANAN =====")

        if len(antrian) == 0:
            print("Belum ada antrian.")
        else:

            nomor = 1

            for nama in antrian:
                print(f"{nomor}. {nama}")
                nomor += 1

    # =========================
    # EXIT
    # =========================
    elif pilihan == "8":

        print("Program selesai.")
        break

    else:
        print("Pilihan tidak valid!")