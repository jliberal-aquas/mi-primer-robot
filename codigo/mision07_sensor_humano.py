# Programa del libro «Mi primer robot». Copiado del capítulo con herramientas/extraer_codigo.py.
from machine import Pin

led = Pin("LED", Pin.OUT)

while True:
    texto = input("¿A cuántos cm está la pared? ")
    distancia = int(texto)     # convierte el texto en número
    if distancia < 10:
        led.on()
        print("¡Muy cerca! Freno.")
    else:
        led.off()
        print("Camino libre.")
