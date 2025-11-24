from django.urls import path
from rest_framework.routers import DefaultRouter
from myapp.views import WargaViewSet, PengaduanViewSet, PermohonanIzinViewSet, SuratKeteranganViewSet

router = DefaultRouter()

router.register(r'warga', WargaViewSet)
router.register(r'pengaduan', PengaduanViewSet)
router.register(r'permohonan-izin', PermohonanIzinViewSet)
router.register(r'surat-keterangan', SuratKeteranganViewSet)

urlpatterns = router.urls
