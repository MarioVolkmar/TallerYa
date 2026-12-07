from django.urls import path

from . import views

app_name = "inspecciones"

urlpatterns = [
    path("inspecciones/", views.informacion, name="informacion"),
    path("inspecciones/pedir/<slug:slug>/", views.pedir, name="pedir"),
    path("inspecciones/mis/", views.mis, name="mis"),
    path("inspecciones/<int:pk>/", views.detalle, name="detalle"),
    path("inspecciones/<int:pk>/simular-pago/", views.simular_pago, name="simular_pago"),
    path("inspecciones/<int:pk>/cancelar/", views.cancelar, name="cancelar"),
    path("inspecciones/<int:pk>/informe.pdf", views.informe_pdf, name="informe_pdf"),
    path("inspecciones/<int:pk>/foto/<slug:tipo>/", views.archivo, name="archivo"),
    path("inspecciones/<int:pk>/foto/<slug:tipo>/<int:rid>/", views.archivo, name="archivo_punto"),
    path("inspecciones/<int:pk>/al-garaje/", views.al_garaje, name="al_garaje"),
    path("inspecciones/panel/", views.panel, name="panel"),
    path("inspecciones/panel/<int:pk>/", views.panel_detalle, name="panel_detalle"),
    path("inspecciones/panel/<int:pk>/punto/<int:rid>/", views.punto, name="punto"),
    path("inspecciones/panel/<int:pk>/llegada/<slug:vista>/", views.foto_llegada, name="foto_llegada"),
    path("inspecciones/protocolo.pdf", views.protocolo_pdf, name="protocolo_pdf"),
    path("inspecciones/protocolo/v<int:version>.pdf", views.protocolo_pdf, name="protocolo_pdf_version"),
    path("inspecciones/protocolo/compartido/<str:firma>/", views.protocolo_compartido, name="protocolo_compartido"),
    path("verificar/<str:codigo>/", views.verificar, name="verificar"),
]
