from machine import Pin
import time

led = Pin("LED", Pin.OUT)

def parpadear(veces, pausa):
    for i in range(veces):
        led.on()
        time.sleep(pausa)
        led.off()
        time.sleep(pausa)

parpadear(5, 0.1)
parpadear(2, 0.5)
