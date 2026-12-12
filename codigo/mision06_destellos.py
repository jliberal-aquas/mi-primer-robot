# Programa del libro «Mi primer robot». Copiado del capítulo con herramientas/extraer_codigo.py.
from machine import Pin
import time

led = Pin("LED", Pin.OUT)
veces = 3
pausa = 0.2

for i in range(veces):
    led.on()
    time.sleep(pausa)
    led.off()
    time.sleep(pausa)
    print("Destello", i + 1)

print("Listo")
