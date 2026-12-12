# Programa del libro «Mi primer robot». Copiado del capítulo con herramientas/extraer_codigo.py.
from machine import Pin
import time

boton = Pin(15, Pin.IN, Pin.PULL_UP)
while True:
    print(boton.value())
    time.sleep_ms(200)
