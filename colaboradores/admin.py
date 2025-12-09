from django.contrib import admin
from .models import Colaborador, Setor

# Isso diz ao Django: "Mostre a tabela de Colaboradores no painel"
admin.site.register(Colaborador)
admin.site.register(Setor)