# Programa del libro «Mi primer robot». Copiado del capítulo con herramientas/extraer_codigo.py.
from machine import Pin     # trae Pin
led = Pin("LED", Pin.OUT)   # la luz, salida
led.on()                    # enciéndete
