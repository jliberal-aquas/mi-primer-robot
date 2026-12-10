from machine import Pin

led = Pin("LED", Pin.OUT)
distancia = 8                  # centímetros hasta la pared

if distancia < 10:             # ¿está muy cerca?
    led.on()                   # sí: aviso
    print("¡Muy cerca!")
else:
    led.off()                  # no: tranquilo
    print("Camino libre")
