# Programa del libro «Mi primer robot». Copiado del capítulo con herramientas/extraer_codigo.py.
import ton
import time

while True:
    print(ton.sensor_izq.value(), ton.sensor_cen.value(), ton.sensor_der.value())
    time.sleep(0.3)
