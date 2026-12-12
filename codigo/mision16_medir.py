# Programa del libro «Mi primer robot». Copiado del capítulo con herramientas/extraer_codigo.py.
import ton
import time

while True:
    d = ton.distancia()
    if d is None:
        print("Sin medida válida")
    else:
        print(round(d), "cm")
    time.sleep(0.5)            # mucho más que los 60 ms de descanso
