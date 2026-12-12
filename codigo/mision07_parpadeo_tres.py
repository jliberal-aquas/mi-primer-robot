# Programa del libro «Mi primer robot». Copiado del capítulo con herramientas/extraer_codigo.py.
from machine import Pin
import time

led = Pin("LED", Pin.OUT)
inicio = time.ticks_ms()
while time.ticks_diff(time.ticks_ms(), inicio) < 3000:
    led.toggle()
    time.sleep_ms(200)
led.off()
