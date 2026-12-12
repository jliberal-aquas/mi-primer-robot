# Programa del libro «Mi primer robot». Copiado del capítulo con herramientas/extraer_codigo.py.
from machine import Pin        # trae la herramienta para manejar pines
led = Pin("LED", Pin.OUT)      # "LED" es la luz de la placa; OUT = salida
led.on()                       # enciéndete
