"""Precalcula el índice semántico de «Describe la falla» (un vector por hoja del árbol del diagnóstico).

    manage.py indexar_diagnostico            # arma o rehace el índice si cambió el árbol
    manage.py indexar_diagnostico --probar "tironea al acelerar"

Necesita multilingual-e5-small en ONNX en DIAGNOSTICO_MODELO_DIR (por defecto privado/modelos/multilingual-e5-small,
con onnx/model_quantized.onnx y tokenizer.json) y `pip install tokenizers`. Sin eso, el buscador usa solo la capa
léxica (jerga + BM25). Pasos en informes_noche/diagnostico-ia.md. Tras cambiar diagnostico.py, volver a correrlo
(si no, el índice queda desactualizado y se ignora solo)."""
import time

from django.core.management.base import BaseCommand, CommandError

from garaje import diagnostico_libre as libre


class Command(BaseCommand):
    help = "Precalcula el índice semántico de «Describe la falla» (multilingual-e5-small en ONNX)."

    def add_arguments(self, parser):
        parser.add_argument("--probar", help="Texto de prueba: muestra las causas para una moto de cambios")

    def handle(self, *args, **opciones):
        import numpy as np
        carpeta = libre._dir_modelo()
        try:
            cod = libre.Codificador(carpeta)
        except ImportError as e:
            raise CommandError(f"Falta una librería ({e}). Instalar: venv/Scripts/python.exe -m pip install tokenizers")
        except FileNotFoundError as e:
            raise CommandError(f"No está el modelo: {e}. Ver informes_noche/diagnostico-ia.md")
        hojas = libre.todas_las_hojas()
        ids = list(hojas)
        inicio = time.perf_counter()
        vectores = np.vstack([cod([libre.plano(hojas[i]) for i in ids[n:n + 16]], prefijo="passage: ")
                              for n in range(0, len(ids), 16)]).astype(np.float32)
        np.savez(libre.ruta_indice(), ids=np.array(ids), vectores=vectores, huella=np.array(libre.huella_hojas()))
        self.stdout.write(f"Índice: {len(ids)} hojas, {vectores.shape[1]} dimensiones, {time.perf_counter() - inicio:.1f} s en {libre.ruta_indice()}")
        if opciones.get("probar"):
            libre._semantica["cargada"] = False
            inicio = time.perf_counter()
            c = libre.buscar(opciones["probar"], "cadena", "aire")
            self.stdout.write(f"{(time.perf_counter() - inicio) * 1000:.0f} ms (incluye cargar el modelo): " +
                              ", ".join(x["clave"] for x in c))
