from django.core.management.base import BaseCommand
from produk.models import Produk, Kategori, Status

class Command(BaseCommand):
    help = 'Mengimport data produk dari data mentah ke database'

    def handle(self, *args, **kwargs):
        # 1. Ini Data Mentah dari API Anda (Sudah saya rapikan jadi list Python)
        data_api = [
            {"nama_produk": "ALCOHOL GEL POLISH CLEANSER GP-CLN01", "kategori": "L QUEENLY", "harga": "12500", "status": "bisa dijual"},
            {"nama_produk": "ALUMUNIUM FOIL ALL IN ONE BULAT 23mm IM", "kategori": "L MTH AKSESORIS (IM)", "harga": "1000", "status": "bisa dijual"},
            {"nama_produk": "ALUMUNIUM FOIL ALL IN ONE BULAT 30mm IM", "kategori": "L MTH AKSESORIS (IM)", "harga": "1000", "status": "bisa dijual"},
            {"nama_produk": "ALUMUNIUM FOIL ALL IN ONE SHEET 250mm IM", "kategori": "L MTH AKSESORIS (IM)", "harga": "12500", "status": "tidak bisa dijual"},
            {"nama_produk": "ALUMUNIUM FOIL HDPE/PE BULAT 23mm IM", "kategori": "L MTH AKSESORIS (IM)", "harga": "12500", "status": "bisa dijual"},
            {"nama_produk": "ALUMUNIUM FOIL HDPE/PE BULAT 30mm IM", "kategori": "L MTH AKSESORIS (IM)", "harga": "1000", "status": "bisa dijual"},
            {"nama_produk": "ALUMUNIUM FOIL HDPE/PE SHEET 250mm IM", "kategori": "L MTH AKSESORIS (IM)", "harga": "13000", "status": "tidak bisa dijual"},
            {"nama_produk": "ALUMUNIUM FOIL PET SHEET 250mm IM", "kategori": "L MTH AKSESORIS (IM)", "harga": "1000", "status": "tidak bisa dijual"},
            {"nama_produk": "ARM PENDEK MODEL U", "kategori": "L MTH AKSESORIS (IM)", "harga": "13000", "status": "bisa dijual"},
            {"nama_produk": "ARM SUPPORT KECIL", "kategori": "L MTH TABUNG (LK)", "harga": "13000", "status": "tidak bisa dijual"},
            {"nama_produk": "ARM SUPPORT KOTAK PUTIH", "kategori": "L MTH AKSESORIS (IM)", "harga": "13000", "status": "tidak bisa dijual"},
            {"nama_produk": "ARM SUPPORT PENDEK POLOS", "kategori": "L MTH TABUNG (LK)", "harga": "13000", "status": "bisa dijual"},
            {"nama_produk": "ARM SUPPORT S IM", "kategori": "L MTH AKSESORIS (IM)", "harga": "1000", "status": "tidak bisa dijual"},
            {"nama_produk": "ARM SUPPORT T (IMPORT)", "kategori": "L MTH AKSESORIS (IM)", "harga": "13000", "status": "bisa dijual"},
            {"nama_produk": "ARM SUPPORT T - MODEL 1 ( LOKAL )", "kategori": "L MTH TABUNG (LK)", "harga": "10000", "status": "bisa dijual"},
            {"nama_produk": "BLACK LASER TONER FP-T3 (100gr)", "kategori": "L MTH AKSESORIS (IM)", "harga": "13000", "status": "tidak bisa dijual"},
            {"nama_produk": "BODY PRINTER CANON IP2770", "kategori": "SP MTH SPAREPART (LK)", "harga": "500", "status": "bisa dijual"},
            {"nama_produk": "BODY PRINTER T13X", "kategori": "SP MTH SPAREPART (LK)", "harga": "15000", "status": "bisa dijual"},
            {"nama_produk": "BOTOL 1000ML BLUE KHUSUS UNTUK EPSON R1800/R800 - 4180 IM (T054920)", "kategori": "CI MTH TINTA LAIN (IM)", "harga": "10000", "status": "bisa dijual"},
            {"nama_produk": "BOTOL 1000ML CYAN KHUSUS UNTUK EPSON R1800/R800/R1900/R2000 - 4120 IM (T054220)", "kategori": "CI MTH TINTA LAIN (IM)", "harga": "10000", "status": "tidak bisa dijual"},
            {"nama_produk": "BOTOL 1000ML GLOSS OPTIMIZER KHUSUS UNTUK EPSON R1800/R800/R1900/R2000/IX7000/MG6170 - 4100 IM (T054020)", "kategori": "CI MTH TINTA LAIN (IM)", "harga": "1500", "status": "bisa dijual"}
        ]

        self.stdout.write("Mulai proses import data...")

        # 2. Looping (Perulangan) untuk setiap barang
        for item in data_api:
            
            # --- LOGIKA KATEGORI ---
            # Kita pakai get_or_create. 
            # Artinya: "Cari kategori X. Kalau ada, ambil ID-nya. Kalau belum ada, buat baru lalu ambil ID-nya."
            # Ini mencegah kategori duplikat (misal 'L MTH AKSESORIS (IM)' muncul berkali-kali).
            kategori_obj, created = Kategori.objects.get_or_create(
                nama_kategori=item['kategori']
            )

            # --- LOGIKA STATUS ---
            # Sama seperti kategori, kita cek dulu apakah status 'bisa dijual' sudah ada di DB.
            status_obj, created = Status.objects.get_or_create(
                nama_status=item['status']
            )

            # --- LOGIKA PRODUK ---
            # Data harga dari API berbentuk String ("10000"), harus diubah ke Integer (10000)
            harga_angka = int(item['harga'])

            # Simpan Produk Baru
            # Kita gunakan update_or_create agar jika script dijalankan 2x, datanya tidak dobel (diupdate saja)
            Produk.objects.update_or_create(
                nama_produk=item['nama_produk'],
                defaults={
                    'harga': harga_angka,
                    'kategori': kategori_obj,
                    'status': status_obj,
                }
            )

            self.stdout.write(f"Berhasil memproses: {item['nama_produk']}")

        self.stdout.write(self.style.SUCCESS('Selesai! Semua data berhasil diimport.'))