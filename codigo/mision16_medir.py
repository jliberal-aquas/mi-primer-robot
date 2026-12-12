# Programa del libro «Mi primer robot». Copiado del capítulo con herramientas/extraer_codigo.py.
import ton
import time

while True:
    d = ton.distancia()
    if d is None:
        print("Sin medida válida")
    else:
        print(round(d), "cm")
    time.sleep(0.5)    # más que 60 ms
