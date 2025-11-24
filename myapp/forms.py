from django import forms
from myapp.models import Warga, Pengaduan, PermohonanIzin, LaporanKegiatan

# Create your forms here.
class WargaForm(forms.ModelForm):
    class Meta:
        model = Warga
        fields = '__all__'
        
class PengaduanForm(forms.ModelForm):
    class Meta:
        model = Pengaduan
        fields = '__all__'
        
class PermohonanIzinForm(forms.ModelForm):
    class Meta:
        model = PermohonanIzin
        fields = '__all__'
        
class LaporanKegiatanForm(forms.ModelForm):
    class Meta:
        model = LaporanKegiatan
        fields = '__all__'
        