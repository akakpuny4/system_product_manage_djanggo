# produk/views.py
from django.shortcuts import render, redirect, get_object_or_404
from .models import Produk
from .forms import ProdukForm

# 1. View untuk Menampilkan Daftar Produk (READ)
def index(request):
    # Ambil semua produk yang statusnya 'bisa dijual'
    # 'status__nama_status' artinya: Masuk ke tabel status, cek kolom nama_status
    produk_list = Produk.objects.filter(status__nama_status='bisa dijual')
    
    context = {
        'produk_list': produk_list
    }
    return render(request, 'produk/index.html', context)
def tambah_produk(request):
    if request.method == 'POST':
        # Jika user klik tombol "Simpan" (mengirim data)
        form = ProdukForm(request.POST)
        if form.is_valid():
            form.save() # Simpan ke database
            return redirect('index') # Kembali ke halaman daftar produk
    else:
        # Jika user baru membuka halaman (meminta form kosong)
        form = ProdukForm()

    return render(request, 'produk/form_produk.html', {'form': form, 'judul': 'Tambah Produk'})

# 3. View untuk MENGEDIT Produk (UPDATE)
def edit_produk(request, id_produk):
    # Cari produk berdasarkan ID, kalau tidak ketemu tampilkan 404
    produk = get_object_or_404(Produk, pk=id_produk)

    if request.method == 'POST':
        # Isi form dengan data yang dikirim user, tapi ingat ini data milik 'produk' yang lama
        form = ProdukForm(request.POST, instance=produk)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        # Tampilkan form yang sudah terisi data lama
        form = ProdukForm(instance=produk)

    return render(request, 'produk/form_produk.html', {'form': form, 'judul': 'Edit Produk'})

# 4. View untuk MENGHAPUS Produk (DELETE)
def hapus_produk(request, id_produk):
    produk = get_object_or_404(Produk, pk=id_produk)
    produk.delete() # Hapus dari database
    return redirect('index')