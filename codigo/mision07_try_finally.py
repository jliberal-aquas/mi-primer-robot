from machine import Pin
import time

led = Pin("LED", Pin.OUT)
try:
    led.on()
    while True:
        time.sleep(1)
finally:
    led.off()
    print("Luz apagada")
