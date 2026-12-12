# Programa del libro «Mi primer robot». Copiado del capítulo con herramientas/extraer_codigo.py.
from machine import Pin
import time

led = Pin("LED", Pin.OUT)

def parpadear(veces, pausa):       # la máquina y sus dos datos
    for i in range(veces):
        led.on()
        time.sleep(pausa)
        led.off()
        time.sleep(pausa)

while True:
    distancia = int(input("¿A cuántos cm está la pared? "))
    if distancia < 10:
        print("¡Muy cerca! Freno.")
        parpadear(5, 0.1)          # cinco destellos rápidos
    elif distancia < 30:
        print("Atento.")
        parpadear(2, 0.3)          # dos destellos lentos
    else:
        print("Camino libre.")
