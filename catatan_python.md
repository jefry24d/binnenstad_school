📚 CATATAN BELAJAR PYTHON
Dasar Database JSON, Variabel, Fungsi, dan Hashing
1. VARIABEL DAN LOKASI DATABASE
python
FOLDER_DATABASE = "data_kambing"
FILE_BOLO = os.path.join(FOLDER_DATABASE, "users.json")
FILE_LOG_GLOBAL = os.path.join(FOLDER_DATABASE, "log_kambing.json")

Penjelasan
FOLDER_DATABASE = variabel untuk menyimpan nama folder database.
FILE_BOLO = variabel untuk menyimpan lokasi file users.json.
FILE_LOG_GLOBAL = variabel untuk menyimpan lokasi file log_kambing.json.
Apa itu os.path.join()?

Fungsi untuk menggabungkan nama folder dan nama file menjadi satu alamat.

Contoh:

python
os.path.join("data_kambing", "users.json")


Hasil:

text
data_kambing/users.json


Ingat: os.path.join() membantu menyusun alamat file dengan format yang sesuai sistem operasi.

2. HASHING PASSWORD
python
def enkripsi_hatimu(password):
    return hashlib.sha256(password.encode()).hexdigest()

Penjelasan per bagian
Kode	Artinya
def	Membuat fungsi
enkripsi_hatimu	Nama fungsi
password	Parameter atau data masukan
return	Mengembalikan hasil
hashlib.sha256()	Menghasilkan hash SHA-256
.encode()	Mengubah string menjadi bytes
.hexdigest()	Mengubah hasil hash menjadi teks hexadecimal
Contoh penggunaan
python
hasil = enkripsi_hatimu("kambing123")
print(hasil)


Hasilnya berupa teks hash sepanjang 64 karakter hexadecimal.

PENTING: SHA-256 merupakan hashing, bukan enkripsi biasa. Hashing tidak dirancang untuk dikembalikan menjadi password awal.

Untuk aplikasi sungguhan, gunakan Argon2id atau bcrypt untuk penyimpanan password.

3. MEMBACA FILE JSON (READ)
python
def baca_json(alamat_kambing):
    if not os.path.exists(FOLDER_DATABASE):
        os.makedirs(FOLDER_DATABASE)

    if not os.path.exists(alamat_kambing):
        with open(alamat_kambing, "w") as f:
            json.dump({}, f)
        return {}

    with open(alamat_kambing, "r") as f:
        return json.load(f)

Fungsi utamanya

Membaca file JSON. Jika folder atau file belum tersedia, fungsi akan membuatnya.

Penjelasan per bagian

A. Membuat fungsi

python
def baca_json(alamat_kambing):

def = membuat fungsi.
baca_json = nama fungsi.
alamat_kambing = parameter berisi lokasi file.

B. Memeriksa folder

python
if not os.path.exists(FOLDER_DATABASE):
    os.makedirs(FOLDER_DATABASE)

if = jika.
not = tidak.
os.path.exists() = memeriksa keberadaan folder atau file.
os.makedirs() = membuat folder.

Artinya: jika folder database belum ada, buat folder tersebut.

C. Memeriksa file

python
if not os.path.exists(alamat_kambing):


Artinya: jika file JSON belum ada, jalankan perintah di bawahnya.

D. Membuat file JSON

python
with open(alamat_kambing, "w") as f:
    json.dump({}, f)

open() = membuka file.
"w" = mode write atau menulis.
as f = memberi nama f untuk file yang dibuka.
json.dump() = menulis data Python ke file JSON.
{} = dictionary kosong.

Hasil file:

json
{}


E. Mengembalikan dictionary kosong

python
return {}


Mengembalikan dictionary kosong kepada bagian program yang memanggil fungsi.

F. Membaca file JSON

python
with open(alamat_kambing, "r") as f:
    return json.load(f)

"r" = mode read atau membaca.
json.load(f) = membaca isi file JSON dan mengubahnya menjadi objek Python.
return = mengembalikan hasil pembacaan.
4. MENYIMPAN FILE JSON (WRITE)
python
def simpan_json(alamat_kambing, data):
    with open(alamat_kambing, "w") as f:
        json.dump(data, f, indent=4)

Fungsi utamanya

Menyimpan data Python ke dalam file JSON.

Penjelasan

A. Membuat fungsi

python
def simpan_json(alamat_kambing, data):


Memiliki dua parameter:

alamat_kambing = lokasi file yang ingin ditulis.
data = data yang ingin disimpan.

B. Membuka file

python
with open(alamat_kambing, "w") as f:


Membuka file menggunakan mode "w".

PERHATIAN: mode "w" akan menghapus isi lama file sebelum menulis data baru.

C. Menulis data

python
json.dump(data, f, indent=4)

data = data yang akan disimpan.
f = file tujuan.
indent=4 = membuat format JSON lebih rapi dengan indentasi 4 spasi.

Contoh data:

python
data = {
    "budi": "12345",
    "andi": "67890"
}


Hasil JSON:

json
{
    "budi": "12345",
    "andi": "67890"
}

5. CONTOH PENGGUNAAN KEDUA FUNGSI
python
users = baca_json(FILE_BOLO)

users["budi"] = "12345"

simpan_json(FILE_BOLO, users)

Urutan proses
baca_json(FILE_BOLO) membaca data dari users.json.
users["budi"] = "12345" menambahkan data pengguna bernama budi.
simpan_json(FILE_BOLO, users) menyimpan data terbaru ke file JSON.
6. KAMUS ISTILAH PYTHON
Istilah	Arti sederhana
def	Membuat fungsi
if	Jika
not	Tidak / membalik kondisi
return	Mengembalikan hasil
with	Mengelola penggunaan resource
as	Memberikan nama alias
open()	Membuka file
"r"	Mode membaca
"w"	Mode menulis
os.path.exists()	Memeriksa keberadaan
os.makedirs()	Membuat folder
os.path.join()	Menggabungkan alamat
json.dump()	Menulis data Python ke JSON
json.load()	Membaca JSON menjadi data Python
indent=4	Merapikan format JSON
encode()	Mengubah string menjadi bytes
hexdigest()	Menghasilkan representasi hexadecimal
7. RINGKASAN PALING PENTING

Ada empat konsep yang harus diingat:

READ: membaca data dari file.
WRITE: menulis data ke file.
HASHING: menghasilkan representasi hash dari data.
PATH: menentukan lokasi folder dan file.
Perbedaan json.load() dan json.dump()
python
json.load(f)       # Membaca JSON
json.dump(data, f) # Menulis JSON


Jangan sampai tertukar!

Catatan tambahan
simpan_json() belum membuat folder otomatis.
File JSON yang rusak bisa menyebabkan json.load() error.
SHA-256 bukan algoritma penyimpanan password yang ideal.
open(..., "w") menimpa isi file lama.

AKHIR CATATAN 🐼

Belajar sedikit demi sedikit. Pahami fungsi setiap baris, jangan cuma menghafal kodenya.

Kalau sudah paham READ, WRITE, FUNCTION, dan VARIABLE, fondasi Python untuk mengelola database JSON sudah mulai terbentuk!

WKWKWK SSSSSS 🐍