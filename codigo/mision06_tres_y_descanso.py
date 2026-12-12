# Programa del libro «Mi primer robot». Copiado del capítulo con herramientas/extraer_codigo.py.
from machine import Pin
import time

led = Pin("LED", Pin.OUT)
led.off()

while True:
    for i in range(3):
        led.on()
        time.sleep(0.2)
        led.off()
        time.sleep(0.2)
    time.sleep(2)
print("nunca llega aquí")
