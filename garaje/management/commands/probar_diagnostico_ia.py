"""Mide la fase 2 de «Describe la falla» contra el Ollama local o, con --nube, contra Ollama Cloud (sin caché, sin tope
ni interruptor). Con --nube envía el texto al proveedor y gasta créditos.

    manage.py probar_diagnostico_ia "chilla cuando freno y la manigueta se hunde" [--t cvt] [--veces 3] [--nube]

Imprime tiempo por consulta, CPU del proceso de Ollama no (verla en el Administrador de tareas) y la salida validada."""
import time

from django.core.management.base import BaseCommand, CommandError

from garaje import diagnostico_ia as ia
from garaje import diagnostico_libre as libre


class Command(BaseCommand):
    help = "Mide el modelo local (Ollama) de la fase 2 del diagnóstico libre."

    def add_arguments(self, parser):
        parser.add_argument("texto")
        parser.add_argument("--t", default="cadena", choices=["cadena", "cvt"])
        parser.add_argument("--r", default="aire")
        parser.add_argument("--veces", type=int, default=3)
        parser.add_argument("--segundos", type=float, default=30.0, help="tope por consulta para medir (en el sitio son ~8 s)")

        parser.add_argument("--nube", action="store_true", help="usa la API en la nube (OLLAMA_API_KEY en el .env)")

    def handle(self, *args, **o):
        if o["nube"] and not ia._ajuste("OLLAMA_API_KEY", ""):
            raise CommandError("Falta OLLAMA_API_KEY en el .env.")
        candidatos = libre.buscar(o["texto"], o["t"], o["r"])
        if not candidatos:
            raise CommandError("La fase 1 no encontró candidatos para ese texto.")
        self.stdout.write("Candidatos: " + ", ".join(c["clave"] for c in candidatos))
        for n in range(o["veces"]):
            inicio = time.perf_counter()
            try:
                datos = (ia._llamar_nube if o["nube"] else ia._llamar_ollama)(o["texto"], candidatos, o["segundos"])
            except Exception as e:
                modelo = ia._ajuste(*(("DIAGNOSTICO_NUBE_MODELO", "gemma4:31b") if o["nube"] else ("DIAGNOSTICO_IA_MODELO", "qwen2.5:1.5b-instruct")))
                raise CommandError(f"Ollama no respondió: {e}. Revisa que el modelo {modelo} esté disponible"
                                   + (" y que la cuenta tenga créditos." if o["nube"] else " y Ollama prendido."))
            seg = time.perf_counter() - inicio
            salida = ia.validar(datos, candidatos)
            self.stdout.write(f"#{n + 1} {seg:.1f} s ({'cabe' if seg <= 8 else 'NO cabe'} en 8 s) → "
                              + (f"{salida['clave']}: {salida['explicacion']}" if salida else f"inválida: {datos}"))
