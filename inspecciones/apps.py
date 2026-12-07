from django.apps import AppConfig


class InspeccionesConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "inspecciones"
    verbose_name = "Inspecciones de motos usadas"

    def ready(self):
        from . import consola  # noqa: F401  (acciones de la consola)
