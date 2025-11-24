from rest_framework import serializers
from myapp.models import Warga, Pengaduan, PermohonanIzin, LaporanKegiatan

class WargaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Warga
        fields = '__all__'
        
class PengaduanSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pengaduan
        fields = '__all__'
        
class PermohonanIzinSerializer(serializers.ModelSerializer):
    class Meta:
        model = PermohonanIzin
        fields = '__all__'
        
class LaporanKegiatanSerializer(serializers.ModelSerializer):
    class Meta:
        model = LaporanKegiatan
        fields = '__all__'