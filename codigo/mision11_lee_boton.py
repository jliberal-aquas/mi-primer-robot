from machine import Pin
import time

boton = Pin(15, Pin.IN, Pin.PULL_UP)
while True:
    print(boton.value())
    time.sleep_ms(200)
