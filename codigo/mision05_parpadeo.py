# Programa del libro «Mi primer robot». Copiado del capítulo con herramientas/extraer_codigo.py.
from machine import Pin
import time

led = Pin("LED", Pin.OUT)
led.off()             # parte apagada

while True:           # repite para siempre
    led.toggle()      # cambia la luz
    time.sleep(0.5)   # espera medio segundo
