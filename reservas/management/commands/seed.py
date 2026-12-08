from django.core.management.base import BaseCommand
from reservas.models import Recurso

class Command(BaseCommand):
    help = "Cadastra os recursos de exemplo, se ainda nao existirem."

    def handle(self, *args, **options):
        exemplos = [
            ("Sala 01", "sala", "Sala de reunião"),
            ("Sala 02", "sala", "Sala de reunião"),
            ("Laboratório 01", "laboratorio", "Laboratório de informática"),
        ]
        for nome, tipo, descricao in exemplos:
            Recurso.objects.get_or_create(nome=nome, defaults={"tipo": tipo, "descricao": descricao})
        self.stdout.write("Recursos de exemplo prontos.")
