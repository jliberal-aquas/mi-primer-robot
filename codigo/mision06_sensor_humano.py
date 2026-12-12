from machine import Pin

led = Pin("LED", Pin.OUT)

while True:
    texto = input("¿A cuántos cm está la pared? ")
    if not texto.isdigit():
        print("Escribe un número, como 25.")
    else:
        distancia = int(texto)
        if distancia < 10:
            led.on()
            print("¡Muy cerca! Freno.")
        else:
            led.off()
            print("Camino libre.")
