"""Publica en el sitio las láminas del esquema pedagógico (ver garaje/esquemas.py)."""
from django.core.management.base import BaseCommand

from garaje import esquemas


class Command(BaseCommand):
    help = "Copia el motor del esquema y las láminas terminadas de informes_noche/piloto-esquema/motor/ al sitio."

    def add_arguments(self, parser):
        parser.add_argument("--fuente", help="Carpeta del motor (por defecto la de settings.ESQUEMAS_FUENTE)")

    def handle(self, *args, **op):
        lista = esquemas.publicar(op.get("fuente"))
        for e in lista:
            self.stdout.write(f"  {e['intervalos']:<28} fig. {e['figura']:<6} {e['slug']}")
        self.stdout.write(self.style.SUCCESS(f"{len(lista)} láminas publicadas en {esquemas.DESTINO}"))
