from django.apps import AppConfig


class TalleresConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "talleres"

    def ready(self):
        from django.db.models.signals import pre_save

        from .subidas import reducir_al_guardar
        for modelo in ("Taller", "FotoTaller"):
            pre_save.connect(reducir_al_guardar, sender=self.get_model(modelo), dispatch_uid=f"reducir_{modelo}")
