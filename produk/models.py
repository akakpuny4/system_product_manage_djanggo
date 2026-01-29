# produk/models.py
from django.db import models

class Kategori(models.Model):
    # Kita gunakan AutoField untuk ID agar otomatis bertambah
    id_kategori = models.AutoField(primary_key=True)
    nama_kategori = models.CharField(max_length=100)

    def __str__(self):
        return self.nama_kategori

class Status(models.Model):
    id_status = models.AutoField(primary_key=True)
    nama_status = models.CharField(max_length=100)

    def __str__(self):
        return self.nama_status

class Produk(models.Model):
    id_produk = models.AutoField(primary_key=True)
    nama_produk = models.CharField(max_length=255)
    harga = models.DecimalField(max_digits=15, decimal_places=0) # Harga angka, tanpa koma desimal
    
    # Menghubungkan Produk ke Kategori (Relasi)
    # on_delete=models.CASCADE artinya jika Kategori dihapus, produk di dalamnya ikut terhapus
    kategori = models.ForeignKey(Kategori, on_delete=models.CASCADE, related_name='produk')
    
    # Menghubungkan Produk ke Status (Relasi)
    status = models.ForeignKey(Status, on_delete=models.CASCADE, related_name='produk')

    def __str__(self):
        return self.nama_produk