# Sistem Manajemen Produk (Django Backend Test)

Sistem Manajemen Produk adalah aplikasi backend berbasis **Django** yang digunakan untuk mengelola data produk dengan skema database relasional.  
Aplikasi ini mendukung proses **import data dari simulasi API**, penyimpanan data ke database **MySQL**, serta menyediakan fitur **CRUD (Create, Read, Update, Delete)** melalui antarmuka web.

Project ini dibuat sebagai bagian dari **tes teknis Backend Developer**.

---

## 🚀 Fitur Utama

- **Custom Management Command**
  - Mengimpor data mentah dan mendistribusikannya ke tabel `Produk`, `Kategori`, dan `Status`.

- **Filter Status Produk**
  - Hanya menampilkan produk dengan status **"bisa dijual"** pada halaman utama.

- **CRUD Produk**
  - Create: Menambahkan data produk baru
  - Read: Menampilkan daftar produk dengan format harga Rupiah
  - Update: Mengubah data produk
  - Delete: Menghapus produk dengan konfirmasi keamanan

- **Validasi Data**
  - Harga harus berupa angka
  - Field wajib tidak boleh kosong

- **Tampilan Responsif**
  - Menggunakan **Bootstrap 5**

---

## 🛠️ Teknologi yang Digunakan

- **Backend**: Django 4.2.11  
- **Database**: MySQL  
- **Library Tambahan**:
  - `mysqlclient`
  - `requests`
- **Frontend**: HTML5, Bootstrap 5  

---

## 💻 Cara Menjalankan Project

Ikuti langkah-langkah berikut untuk menjalankan project di lingkungan lokal.

---

### Prasyarat

Pastikan sudah terpasang:
- Python 3.8 atau lebih baru
- XAMPP / MySQL Server
- Git

---

### Langkah

```bash
1. Clone Repository

git clone https://github.com/akakpuny4/system_product_manage_djanggo
cd system_product_manage_djanggo

2. Buat dan Aktifkan Virtual Environment

Disarankan menggunakan virtual environment agar dependency tidak bentrok.

Windows

python -m venv venv
venv\Scripts\activate


Mac / Linux

python3 -m venv venv
source venv/bin/activate

3. Install Dependencies
pip install -r requirements.txt

4. Konfigurasi Database

Jalankan Apache dan MySQL melalui XAMPP

Buka http://localhost/phpmyadmin

Buat database dengan nama:

db_backend_produk


Jika MySQL menggunakan password, sesuaikan konfigurasi database pada file:

tes_backend/settings.py


di bagian DATABASES.

5. Migrasi Database
python manage.py migrate

6. Import Data Dummy

Project ini menyediakan custom command untuk mengisi data awal.

python manage.py import_data


Jika berhasil, akan muncul pesan:

Selesai! Semua data berhasil diimport.

Menjalankan Server
python manage.py runserver


7. Akses aplikasi melalui browser:

http://127.0.0.1:8000/

📂 Struktur Project
system_product_manage_djanggo/
│
├── manage.py
├── tes_backend/
│   ├── settings.py
│   ├── urls.py
│   └── ...
│
├── produk/
│   ├── models.py        # Model Produk, Kategori, Status
│   ├── views.py         # Logika CRUD
│   ├── forms.py         # Validasi form
│   ├── templates/
│   │   └── produk/      # File HTML
│   └── management/
│       └── commands/
│           └── import_data.py  # Custom command import data
│
└── requirements.txt
