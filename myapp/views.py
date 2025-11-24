from django.shortcuts import render
from django.urls import reverse_lazy
from rest_framework import viewsets
from django.views.generic import ListView
from myapp.forms import WargaForm, PengaduanForm, PermohonanIzinForm, LaporanKegiatanForm
from myapp.serializers import WargaSerializer, PengaduanSerializer, PermohonanIzinSerializer, LaporanKegiatanSerializer
from myapp.models import Warga, Pengaduan, PermohonanIzin, LaporanKegiatan

# Create your views here.
class WargaListView(ListView):
    model = Warga

class PengaduanListView(ListView):
    model = Pengaduan

class PermohonanIzinListView(ListView):
    model = PermohonanIzin
    
class LaporanKegiatanListView(ListView):
    model = LaporanKegiatan
    
class WargaCreateView(viewsets.ModelViewSet):
    form_class = WargaForm
    sucsess_url = reverse_lazy('/warga/list/')
    
class PengaduanCreateView(viewsets.ModelViewSet):
    form_class = PengaduanForm
    sucsess_url = reverse_lazy('pengaduan/list/')
    
class PermohonanIzinCreateView(viewsets.ModelViewSet):
    form_class = PermohonanIzinForm
    sucsess_url = reverse_lazy('permohonan_izin/list/')
    
class LaporanKegiatanCreateView(viewsets.ModelViewSet):
    form_class = LaporanKegiatanForm
    sucsess_url = reverse_lazy('laporan_kegiatan/list/')
    
class WargaUpdateView(viewsets.ModelViewSet):
    form_class = WargaForm
    sucsess_url = reverse_lazy('warga/list/')

class PengaduanUpdateView(viewsets.ModelViewSet):
    form_class = PengaduanForm
    sucsess_url = reverse_lazy('pengaduan/list/')
    
class PermohonanIzinUpdateView(viewsets.ModelViewSet):
    form_class = PermohonanIzinForm
    sucsess_url = reverse_lazy('permohonan_izin/list/')
    
class LaporanKegiatanUpdateView(viewsets.ModelViewSet):
    form_class = LaporanKegiatanForm
    sucsess_url = reverse_lazy('laporan_kegiatan/list/')
    
class WargaDeleteView(viewsets.ModelViewSet):
    model = Warga
    sucsess_url = reverse_lazy('warga/list/')
    
class PengaduanDeleteView(viewsets.ModelViewSet):
    model = Pengaduan
    sucsess_url = reverse_lazy('pengaduan/list/')
    
class PermohonanIzinDeleteView(viewsets.ModelViewSet):
    model = PermohonanIzin
    sucsess_url = reverse_lazy('permohonan_izin/list/')
    
class LaporanKegiatanDeleteView(viewsets.ModelViewSet):
    model = LaporanKegiatan
    sucsess_url = reverse_lazy('laporan_kegiatan/list/')

class WargaViewSet(viewsets.ModelViewSet):
    queryset = Warga.objects.all()
    serializer_class = WargaSerializer

class PengaduanViewSet(viewsets.ModelViewSet):
    queryset = Pengaduan.objects.all()
    serializer_class = PengaduanSerializer

class PermohonanIzinViewSet(viewsets.ModelViewSet):
    queryset = PermohonanIzin.objects.all()
    serializer_class = PermohonanIzinSerializer

class LaporanKegiatanViewSet(viewsets.ModelViewSet):
    queryset = LaporanKegiatan.objects.all()
    serializer_class = LaporanKegiatanSerializer