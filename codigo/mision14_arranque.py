# Programa del libro «Mi primer robot». Copiado del capítulo con herramientas/extraer_codigo.py.
import ton
import time

try:
    ton.armar()
    for consigna in (15, 20, 25, 30, 35):
        print("Consigna", consigna)
        ton.avanzar(consigna)
        time.sleep(0.5)        # breve: si no gira, no se queda zumbando
        ton.frenar()
        time.sleep(1)          # descanso y tiempo para anotar
finally:
    ton.apagar()
