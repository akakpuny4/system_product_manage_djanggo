# produk/urls.py
# produk/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    
    # URL untuk Tambah
    path('tambah/', views.tambah_produk, name='tambah_produk'),
    
    # URL untuk Edit & Hapus (Butuh ID Produk agar tahu mana yang diedit/dihapus)
    # <int:id_produk> artinya URL ini menangkap angka dan mengirimnya ke views
    path('edit/<int:id_produk>/', views.edit_produk, name='edit_produk'),
    path('hapus/<int:id_produk>/', views.hapus_produk, name='hapus_produk'),
]