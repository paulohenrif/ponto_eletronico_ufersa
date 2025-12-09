from django.db import models
from django.utils import timezone
from colaboradores.models import Colaborador

class RegistroPonto(models.Model):
    COLABORADOR = models.ForeignKey(Colaborador, on_delete=models.CASCADE, verbose_name='Colaborador')
    DATA = models.DateField(default=timezone.now, verbose_name='Data do Ponto')
    HORA_ENTRADA = models.DateTimeField(auto_now_add=True, verbose_name='Hora de Entrada')

    HORA_INICIO_INTERVALO = models.DateTimeField(null=True, blank=True, verbose_name='Início do Intervalo')
    HORA_FIM_INTERVALO = models.DateTimeField(null=True, blank=True, verbose_name='Fim do Intervalo')
    
    HORA_SAIDA = models.DateTimeField(null=True, blank=True, verbose_name='Hora de Saída')

    def __str__(self):
        return f"{self.COLABORADOR} - {self.DATA}"

    class Meta:
        verbose_name = "Registro de Ponto"
        verbose_name_plural = "Registros de Ponto"