# Programa del libro «Mi primer robot». Copiado del capítulo con herramientas/extraer_codigo.py.
from machine import Pin
import time

led = Pin("LED", Pin.OUT)
try:
    led.on()
    while True:
        time.sleep(1)
finally:
    led.off()
    print("Luz apagada")
