from machine import Pin
import time

led = Pin("LED", Pin.OUT)

def latido():
    led.on()
    time.sleep_ms(100)
    led.off()
    time.sleep_ms(100)
    led.on()
    time.sleep_ms(100)
    led.off()
    time.sleep_ms(800)

for i in range(3):
    latido()
