import logging
from django import forms
from .models import Reserva, Recurso
from . import metrics

logger = logging.getLogger("reservas")

class ReservaForm(forms.ModelForm):
    class Meta:
        model = Reserva
        fields = ["recurso", "responsavel", "data", "hora_inicio", "hora_fim"]
        widgets = {
            "data": forms.DateInput(attrs={"type": "date"}),
            "hora_inicio": forms.TimeInput(attrs={"type": "time"}),
            "hora_fim": forms.TimeInput(attrs={"type": "time"}),
        }

    def clean(self):
        dados = super().clean()
        recurso, data = dados.get("recurso"), dados.get("data")
        inicio, fim = dados.get("hora_inicio"), dados.get("hora_fim")
        if inicio and fim and fim <= inicio:
            raise forms.ValidationError("A hora de fim precisa ser depois da hora de início.")
        if recurso and data and inicio and fim:
            # Conflito: mesmo recurso, mesma data, horário sobreposto, reserva ativa
            conflito = Reserva.objects.filter(
                recurso=recurso, data=data, status="ativa",
                hora_inicio__lt=fim, hora_fim__gt=inicio,
            ).exists()
            if conflito:
                metrics.reservas_conflitantes.inc()
                logger.warning("Tentativa de reserva conflitante: recurso=%s data=%s %s-%s responsavel=%s",
                               recurso, data, inicio, fim, dados.get("responsavel"))
                raise forms.ValidationError(
                    "Conflito: já existe uma reserva ativa para esse recurso nessa data e horário.")
        return dados

class RecursoForm(forms.ModelForm):
    class Meta:
        model = Recurso
        fields = ["nome", "tipo", "descricao"]
