from machine import Pin

led = Pin("LED", Pin.OUT)
distancia = 8

if distancia < 10:
    led.on()
    print("¡Muy cerca!")
else:
    led.off()
    print("Camino libre")
