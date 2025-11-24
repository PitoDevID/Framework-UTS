from django.contrib import admin
from myapp.models import Warga, Pengaduan, PermohonanIzin, LaporanKegiatan

# Register your models here.
admin.site.register(Warga)
admin.site.register(Pengaduan)
admin.site.register(PermohonanIzin)
admin.site.register(LaporanKegiatan)