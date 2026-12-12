# Programa del libro «Mi primer robot». Copiado del capítulo con herramientas/extraer_codigo.py.
import ton
import time

while True:
    i = ton.sensor_izq.value()
    c = ton.sensor_cen.value()
    d = ton.sensor_der.value()
    print(i, c, d)
    time.sleep(0.3)
