#1 a. Buat 3 variabel bertipe data: int, float, str, dan list.
#  b. Tampilkan tipe datanya dengan fungsi type().
#type data int
umur = 20
tahun = 2008
no = 8888888888
#type data float
tinggi = 17,5
lebar = 6,5
#type data string
nama = "bryan"
asal = "kotabaru"
tinggal = "malang"
#type data list
angka = 1,2,3,4,5
buah = "MANGGIS","pepaya","semangka"
campuran = [10, "Python", 3.14, True]
#  b. Tampilkan tipe datanya dengan fungsi type().
print(type(umur)), (type(tahun)), (type(no))
print(type(tinggi)),(type(lebar))
print(type(nama)), (type(asal)), (type(tinggal))
print(type(angka)), (type(buah)), (type(campuran))

#2. List dan Manipulasi
#a. Buat list belanja (beras, minyak, dan telur).
#b. Kemudian tambahkan item gula dan kopi menggunakan
#fungsi.
#c. Tampilkan semua item dengan perulangan.
# a. Buat list belanja
belanja = ["beras", "minyak", "telur"]

# b. Tambahkan item gula dan kopi
belanja.append("gula")   
belanja.append("kopi")  
# c. Tampilkan semua item dengan perulangan
print("Daftar belanja:")
for item in belanja:
    print("-", item)
   
#3 Dictionary
#a. Buat dictionary harga belanjaan:
#i. beras: 12.000
#ii. minyak: 17.000
#iii. telur: 24.000
#iv. gula:15.000
#v. kopi:20.000
#b. Hitung dan tampilkan total harga semua belanjaan. 

harga_belanjaan = {
    "beras": 12000,
    "minyak": 17000,
    "telur": 24000,
    "gula": 15000,
    "kopi": 20000
} 
total = sum(harga_belanjaan.values())
print("Daftar harga belanjaan:", harga_belanjaan)
print("Total harga semua belanjaan:", total)

#4. Fungsi
#a. Buat fungsi untuk menghitung luas persegi panjang yang
#mengembalikan nilai luas dan keliling dari persegi panjang..
def persegi_panjang(panjang, lebar):
    luas = panjang * lebar
    keliling = 2 * (panjang + lebar)
    return luas, keliling

luas, keliling = persegi_panjang(10, 5)

print("Luas persegi panjang:", luas)
print("Keliling persegi panjang:", keliling)

#5. Percabangan
#a. Minta pengguna memasukkan usia, tampilkan:
#i. “Anak” jika usia 0-13
#ii. “Remaja” jika usia 14-24
#iii. “Dewasa” jika usia 25-49
#iv. “Lansia” jika usia >50

usia = int(input("Masukkan usia Anda: "))

if 0 <= usia <= 13:
    kategori = "Anak"
elif 14 <= usia <= 24:
    kategori = "Remaja"
elif 25 <= usia <= 49:
    kategori = "Dewasa"
elif usia >= 50:
    kategori = "Lansia"
else:
    kategori = "Usia tidak valid"

print("Kategori usia:", kategori)




      
 