"""
URL configuration for myproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from myapp.views import WargaViewSet, PengaduanViewSet, PermohonanIzinViewSet, LaporanKegiatanViewSet

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/warga/', WargaViewSet.as_view({'get': 'list', 'post': 'create'}), name='warga-list'),
    path('api/pengaduan/', PengaduanViewSet.as_view({'get': 'list', 'post': 'create'}), name='pengaduan-list'),
    path('api/permohonan_izin/', PermohonanIzinViewSet.as_view({'get': 'list', 'post': 'create'}), name='permohonan_izin-list'),
    path('api/laporan_kegiatan/', LaporanKegiatanViewSet.as_view({'get': 'list', 'post': 'create'}), name='laporan_kegiatan-list'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)