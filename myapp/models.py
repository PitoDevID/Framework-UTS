from django.db import models

# Create your models here.
class Warga(models.Model):
    nik = models.CharField(max_length=16, unique=True)
    nama_lengkap = models.CharField(max_length=100)
    alamat = models.TextField()
    no_telepon = models.CharField(max_length=15)
    
    def __str__(self):
        return self.nama_lengkap

class Pengaduan(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Di Tinjau'),
        ('in_progress', 'Sedang Diproses'),
        ('resolved', 'Selesai'),
    ]
    warga = models.ForeignKey(Warga, on_delete=models.CASCADE)
    judul = models.CharField(max_length=200)
    isi_laporan = models.TextField()
    tanggal_pengaduan = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    
    def __str__(self):
        return self.judul

class PermohonanIzin(models.Model):
    warga = models.ForeignKey(Warga, on_delete=models.CASCADE)
    jenis_izin = models.CharField(max_length=100)
    alasan = models.TextField()
    tanggal_permohonan = models.DateTimeField(auto_now_add=True)
    disetujui = models.BooleanField(default=False)
    
    def __str__(self):
        return f"{self.jenis_izin} - {self.warga.nama_lengkap}"

class LaporanKegiatan(models.Model):
    judul = models.CharField(max_length=200)
    deskripsi = models.TextField()
    tanggal_kegiatan = models.DateField()
    dokumentasi = models.FileField(upload_to='media/dokumentasi_kegiatan/')
    
    def __str__(self):
        return self.judul
    