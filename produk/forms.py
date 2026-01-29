# produk/forms.py
from django import forms
from .models import Produk

class ProdukForm(forms.ModelForm):
    class Meta:
        model = Produk
        fields = ['nama_produk', 'harga', 'kategori', 'status']
        
        # Kita tambahkan styling CSS 'form-control' agar tampilan kotak inputnya rapi (Bootstrap)
        widgets = {
            'nama_produk': forms.TextInput(attrs={'class': 'form-control', 'required': True}),
            'harga': forms.NumberInput(attrs={'class': 'form-control', 'required': True}),
            'kategori': forms.Select(attrs={'class': 'form-select'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
        }
        
    # Validasi Tambahan (Opsional tapi bagus untuk belajar)
    def clean_harga(self):
        harga = self.cleaned_data.get('harga')
        if harga < 0:
            raise forms.ValidationError("Harga tidak boleh negatif.")
        return harga