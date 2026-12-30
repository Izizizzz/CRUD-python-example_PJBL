#file tidak tersimpan sebagai file, tambahkan file writing pada dftr()
item = []

def tmbh():
  judul = input("Masukkan judul buku : ")
  penulis = input("Masukkan penulis buku : ")
  tahun = input("Masukkan tahun terbit buku : ")
  buku = (judul, penulis, tahun)
  item.append(buku)
  print("Buku telah dimasukkan ke daftar")

def dftr():
  if len(item) == 0:
    print("Belum ada buku ditambahkan")
  else:
    for idx, data in enumerate(item, start=1):
      print(f"{idx}. {data[0]} | {data[1]} | {data[2]}")

def gnti():
  dftr()
  if len(item) > 0:
    i = int(input("Masukkan nomor buku yang ingin diganti : ")) - 1
    p = input("Apa yang ingin diubah (judul/penulis/tahun)? : ")
    y = input("Masukkan data baru : ")
    lama = item[i]
  if p == "judul":
    baru = (y, lama[1], lama[2])
  elif p == "penulis":
    baru = (lama[0], y, lama[2])
  elif p == "tahun":
    baru = (lama[0], lama[1], y)
    item[i] = baru
    print("Data buku telah diperbarui")

def hpus():
  dftr()
  if len(item) > 0:
    nmr = int(input("Masukkan nomor buku yang ingin dihapus : ")) - 1
    terhapus = item.pop(nmr)
    print(f"Buku {terhapus[0]} telah dihapus")

def main():
  while True:
    print("\n=== Menu Perpustakaan ===")
    print("1. Tambah Buku")
    print("2. Daftar Buku")
    print("3. Ganti Buku")
    print("4. Hapus Buku")
    print("5. Keluar")
    menu = int(input(" MASUKKAN KODE MENU :"))

    if menu == 1:
      tmbh()
    elif menu == 2:
      dftr()
    elif menu == 3:
      gnti()
    elif menu == 4:
      hpus()
    elif menu == 5:
      quit()
    else:
      print("\n!!! Kode menu tidak valid !!!")

while (True):
  main()