from django.contrib import admin
from django.urls import path
from ponto.views import controle_ponto

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', controle_ponto, name='controle_ponto'),
]