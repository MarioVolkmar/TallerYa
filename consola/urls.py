from django.urls import path

from . import views
from .vistas import alta_taller, faltantes

app_name = "consola"
urlpatterns = [
    path("consola/", views.consola, name="inicio"),
    path("consola/que-falta.pdf", faltantes.pdf, name="faltantes_pdf"),
    path("consola/alta-taller/", alta_taller.alta, name="alta_taller"),
    path("consola/ajuste/<str:clave>/", views.ajuste, name="ajuste"),
    path("consola/accion/<str:clave>/<int:pk>/", views.ejecutar, name="accion"),
    path("consola/ficha-taller/<slug:slug>/revisar/", views.revisar_ficha, name="revisar_ficha"),
]
