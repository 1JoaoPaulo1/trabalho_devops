"""Metricas customizadas de negocio (aparecem em /metrics)."""
from prometheus_client import Counter

reservas_criadas = Counter("reservas_criadas_total", "Total de reservas criadas")
reservas_canceladas = Counter("reservas_canceladas_total", "Total de reservas canceladas")
reservas_conflitantes = Counter("reservas_conflitantes_total", "Total de tentativas de reserva conflitante")
reservas_concluidas = Counter("reservas_concluidas_total", "Total de reservas concluidas")
app_erros = Counter("app_erros_total", "Total de erros da aplicacao (rota /erro/ e excecoes)")
