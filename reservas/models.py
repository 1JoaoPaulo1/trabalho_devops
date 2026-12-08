from django.db import models

class Recurso(models.Model):
    TIPO_CHOICES = [("sala", "Sala"), ("laboratorio", "Laboratório"), ("equipamento", "Equipamento")]
    nome = models.CharField(max_length=100)
    tipo = models.CharField(max_length=20, choices=TIPO_CHOICES, default="sala")
    descricao = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return self.nome

class Reserva(models.Model):
    STATUS_CHOICES = [("ativa", "Ativa"), ("cancelada", "Cancelada"), ("concluida", "Concluída")]
    recurso = models.ForeignKey(Recurso, on_delete=models.CASCADE)
    responsavel = models.CharField(max_length=100)
    data = models.DateField()
    hora_inicio = models.TimeField()
    hora_fim = models.TimeField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="ativa")
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-data", "hora_inicio"]

    def __str__(self):
        return f"{self.recurso} - {self.responsavel} - {self.data} {self.hora_inicio}-{self.hora_fim}"
