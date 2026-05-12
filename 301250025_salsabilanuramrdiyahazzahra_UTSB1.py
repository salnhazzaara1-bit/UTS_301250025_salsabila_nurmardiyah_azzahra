import os
def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

clear()

def menghitung_jumlah_angka (n):
     # Pastikan angka menjadi positif agar logika modulus & pembagian benar
    n = abs(n)
# base case supaya program tidak berjalan selamanya  dam berfungsi utuk memanggil dirinya sendiri hingga angka sudah menjadi 0 program akan berhenti
    if n == 0:
        return 0
    else:
        #recursive case
        # menggunakan operator modulus (%) yang mana berfungsi  sebagai mengambil bilangan terakhir
        # menggunakan operator pembagian (//) operator ini berfungsi untuk mengambil sisa angka sampai angkanya itu habis
        return(n % 10) + menghitung_jumlah_angka(n // 10)
# memasukan bilangan disini apa yang di masukan akan dianggap menjadi str atau string    
bilangan = input("masukan bilangan: ")
# ini berfungsi untuk mengubah bilangan yang mana ingin dimasukan yang awalnya string menjadi integer 
angka = int(bilangan)
# baris ini berfungsi untuk menjalankan fungsi rekrusif yang sudah di buat sebelumnya menggunakan angka yang dimasukan maka hasinya akan disimpan di variabel (hasil)
hasil = menghitung_jumlah_angka(angka)


print(f"Bilangan: {angka}")
# str(abs(angka)) digunakan agar tanda minus tidak ikut dipisah oleh .join
#' + '.join(...): Mengambil setiap karakter dalam teks dan menggabungkannya dengan tanda tambah.
print(f"Jumlah digit ({' + '.join(str(abs(angka)))}): {hasil}")

