from django.shortcuts import render
from django.urls import reverse_lazy
from rest_framework import viewsets
from django.views.generic import ListView
from myapp.serializers import WargaSerializer, PengaduanSerializer, PermohonanIzinSerializer, LaporanKegiatanSerializer
from myapp.models import Warga, Pengaduan, PermohonanIzin, LaporanKegiatan

# Create your views here.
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