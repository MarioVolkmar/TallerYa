from django.apps import AppConfig


class UsadasConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "usadas"
    verbose_name = "Motos usadas (marketplace)"

    def ready(self):
        from . import consola  # noqa: F401  (moderación en la consola)
