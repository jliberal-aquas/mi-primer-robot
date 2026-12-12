# Programa del libro «Mi primer robot». Copiado del capítulo con herramientas/extraer_codigo.py.
from machine import Pin
import time                    # trae el reloj

led = Pin("LED", Pin.OUT)
led.off()                      # parte apagada, para saber dónde empieza

while True:                    # repite para siempre
    led.toggle()               # si está encendida, apaga; si no, enciende
    time.sleep(0.5)            # espera medio segundo
