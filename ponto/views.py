from django.shortcuts import render, redirect
from django.utils import timezone
from django.contrib import messages
from .models import RegistroPonto
from colaboradores.models import Colaborador

def controle_ponto(request):
    try:
        colaborador = Colaborador.objects.get(usuario=request.user) 
    except:
        colaborador = Colaborador.objects.first()

    hoje = timezone.now().date()
    ponto_hoje = RegistroPonto.objects.filter(COLABORADOR=colaborador, DATA=hoje).last()

    if request.method == "POST":
        acao = request.POST.get('acao')
        agora = timezone.now()

        if acao == 'registrar_entrada':
            if not ponto_hoje:
                RegistroPonto.objects.create(COLABORADOR=colaborador)
                messages.success(request, "Bom trabalho! Entrada registrada.")
        
        elif acao == 'iniciar_pausa':
            if ponto_hoje and not ponto_hoje.HORA_INICIO_INTERVALO:
                ponto_hoje.HORA_INICIO_INTERVALO = agora
                ponto_hoje.save()
                messages.info(request, "Bom descanso! Intervalo iniciado.")

        elif acao == 'finalizar_pausa':
            if ponto_hoje and not ponto_hoje.HORA_FIM_INTERVALO:
                ponto_hoje.HORA_FIM_INTERVALO = agora
                ponto_hoje.save()
                messages.info(request, "De volta ao trabalho!")

        elif acao == 'registrar_saida':
            if ponto_hoje and not ponto_hoje.HORA_SAIDA:
                ponto_hoje.HORA_SAIDA = agora
                ponto_hoje.save()
                messages.success(request, "Até amanhã! Saída registrada.")
        
        return redirect('controle_ponto')

    status = 'LIVRE'
    
    if ponto_hoje:
        if ponto_hoje.HORA_SAIDA:
            status = 'FECHADO'
            
        elif not ponto_hoje.HORA_INICIO_INTERVALO:
            status = 'TRABALHANDO'
        elif not ponto_hoje.HORA_FIM_INTERVALO:
            status = 'EM_PAUSA'
        else:
            status = 'TRABALHANDO'

    return render(request, 'ponto/painel.html', {
        'status': status,
        'ponto': ponto_hoje,
        'colaborador': colaborador
    })