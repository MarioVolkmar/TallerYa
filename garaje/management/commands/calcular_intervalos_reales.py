"""Recalcula el intervalo real de cada mantenimiento por línea y uso (plan que aprende; ver garaje/intervalo_real.py).

Idempotente y barato: rehace la tabla IntervaloReal desde los servicios verificados. Corre a diario (cron o
POST /tareas/intervalos/); también lo dispara avisar_vencimientos. Con el interruptor apagado no hace nada.
"""
from django.core.management.base import BaseCommand

from garaje import intervalo_real


class Command(BaseCommand):
    help = "Recalcula los intervalos reales (servicios verificados, anónimos, grupos de 5 motos o más)."

    def add_arguments(self, parser):
        parser.add_argument("--forzar", action="store_true", help="Calcular aunque el interruptor esté apagado.")

    def handle(self, *args, **opciones):
        if not (opciones["forzar"] or intervalo_real.activo()):
            self.stdout.write("Plan que aprende apagado: nada que calcular.")
            return
        self.stdout.write(f"Grupos con intervalo real: {intervalo_real.recalcular()}")
