import logging, time
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from .models import Reserva, Recurso
from .forms import ReservaForm, RecursoForm
from . import metrics

logger = logging.getLogger("reservas")

def lista_reservas(request):
    reservas = Reserva.objects.all()
    recursos = Recurso.objects.all()
    return render(request, "reservas/lista.html", {"reservas": reservas, "recursos": recursos})

def nova_reserva(request):
    if request.method == "POST":
        form = ReservaForm(request.POST)
        if form.is_valid():
            reserva = form.save()
            metrics.reservas_criadas.inc()
            logger.info("Reserva criada: id=%s recurso=%s responsavel=%s data=%s %s-%s",
                        reserva.id, reserva.recurso, reserva.responsavel,
                        reserva.data, reserva.hora_inicio, reserva.hora_fim)
            return redirect("lista")
    else:
        form = ReservaForm()
    return render(request, "reservas/nova.html", {"form": form})

@require_POST
def cancelar_reserva(request, pk):
    reserva = get_object_or_404(Reserva, pk=pk)
    reserva.status = "cancelada"
    reserva.save()
    metrics.reservas_canceladas.inc()
    logger.info("Reserva cancelada: id=%s recurso=%s responsavel=%s", reserva.id, reserva.recurso, reserva.responsavel)
    return redirect("lista")

@require_POST
def concluir_reserva(request, pk):
    reserva = get_object_or_404(Reserva, pk=pk)
    reserva.status = "concluida"
    reserva.save()
    metrics.reservas_concluidas.inc()
    logger.info("Reserva concluida: id=%s recurso=%s responsavel=%s", reserva.id, reserva.recurso, reserva.responsavel)
    return redirect("lista")

def novo_recurso(request):
    if request.method == "POST":
        form = RecursoForm(request.POST)
        if form.is_valid():
            recurso = form.save()
            logger.info("Recurso cadastrado: %s (%s)", recurso.nome, recurso.tipo)
            return redirect("lista")
    else:
        form = RecursoForm()
    return render(request, "reservas/novo_recurso.html", {"form": form})

def erro_intencional(request):
    """Rota /erro/ — provoca um erro 500 de proposito."""
    metrics.app_erros.inc()
    logger.error("Erro intencional provocado na rota /erro/")
    raise RuntimeError("Erro intencional para demonstracao de monitoramento")

def lento(request):
    """Rota /lento/ — dorme 3 segundos para mostrar latencia."""
    logger.info("Rota /lento/ chamada, aguardando 3 segundos...")
    time.sleep(3)
    return render(request, "reservas/lento.html")
