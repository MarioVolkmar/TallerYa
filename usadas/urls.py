from django.urls import path

from . import views

app_name = "usadas"

urlpatterns = [
    path("usadas/", views.lista, name="lista"),
    path("usadas/publicar/", views.publicar, name="publicar"),
    path("usadas/mis/", views.mis, name="mis"),
    path("usadas/<int:pk>/", views.detalle, name="detalle"),
    path("usadas/<int:pk>/editar/", views.editar, name="editar"),
    path("usadas/<int:pk>/cerrar/", views.cerrar, name="cerrar"),
    path("usadas/<int:pk>/foto/<int:foto>/borrar/", views.borrar_foto, name="borrar_foto"),
]
