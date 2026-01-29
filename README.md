# Sistem Manajemen Produk (Django Backend Test)

Project ini adalah aplikasi web berbasis **Django** untuk mengelola data produk. Aplikasi ini memiliki fitur untuk mengimpor data mentah dari simulasi API, menyimpannya ke database MySQL dengan skema relasional (Produk, Kategori, Status), dan menyediakan antarmuka (CRUD) untuk memanipulasi data tersebut.

Project ini dibuat sebagai bagian dari tes teknis Backend Developer.

## 🚀 Fitur Utama

1.  **Custom Command Import**: Script khusus untuk mengimpor data mentah dan mendistribusikannya secara otomatis ke tabel yang berelasi (`Produk`, `Kategori`, `Status`).
2.  **Filter Status**: Halaman utama hanya menampilkan produk dengan status "bisa dijual".
3.  **CRUD Lengkap**:
    * **Create**: Menambah produk baru dengan validasi input.
    * **Read**: Menampilkan daftar produk dengan format harga Rupiah.
    * **Update**: Mengedit data produk yang sudah ada.
    * **Delete**: Menghapus produk dengan konfirmasi (alert) keamanan.
4.  **Validasi Data**: Memastikan harga berupa angka dan input wajib terisi.
5.  **Desain Responsif**: Menggunakan Bootstrap 5 untuk tampilan yang rapi.

## 🛠️ Teknologi yang Digunakan

* **Backend Framework**: Django 4.2.11
* **Database**: MySQL
* **Library Tambahan**: `mysqlclient`, `requests`
* **Frontend**: HTML5, Bootstrap 5

---

## 💻 Panduan Instalasi (Cara Menjalankan Project)

Jika Anda ingin menjalankan project ini di komputer lokal Anda, ikuti langkah-langkah berikut:

### 1. Prasyarat
Pastikan Anda sudah menginstal:
* Python (versi 3.8 ke atas)
* XAMPP (atau MySQL Server lainnya)
* Git

### 2. Clone Repository
Buka terminal/CMD dan clone repository ini:
```bash
git clone [https://github.com/akakpuny4/system_product_manage_djanggo](https://github.com/akakpuny4/system_product_manage_djanggo)
cd system_product_manage_djanggo# system_product_manage_djanggo
