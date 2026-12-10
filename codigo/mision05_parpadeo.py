from machine import Pin
import time                    # trae el reloj

led = Pin("LED", Pin.OUT)

while True:                    # repite para siempre
    led.toggle()               # si está encendida, apaga; si no, enciende
    time.sleep(0.5)            # espera medio segundo
