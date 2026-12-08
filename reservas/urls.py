from django.urls import path
from . import views

urlpatterns = [
    path("", views.lista_reservas, name="lista"),
    path("nova/", views.nova_reserva, name="nova"),
    path("recurso/novo/", views.novo_recurso, name="novo_recurso"),
    path("cancelar/<int:pk>/", views.cancelar_reserva, name="cancelar"),
    path("concluir/<int:pk>/", views.concluir_reserva, name="concluir"),
    path("erro/", views.erro_intencional, name="erro"),
    path("lento/", views.lento, name="lento"),
]
