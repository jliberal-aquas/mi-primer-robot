# Programa del libro «Mi primer robot». Copiado del capítulo con herramientas/extraer_codigo.py.
from machine import Pin, PWM
import time

dormir = Pin(14, Pin.OUT, value=0)   # SLP: dormido
izq_1 = PWM(Pin(10), freq=1000, duty_u16=0)
izq_2 = PWM(Pin(11), freq=1000, duty_u16=0)
der_1 = PWM(Pin(12), freq=1000, duty_u16=0)
der_2 = PWM(Pin(13), freq=1000, duty_u16=0)
todos = (izq_1, izq_2, der_1, der_2)

try:
    dormir.value(1)          # despierta
    time.sleep_ms(2)         # tarda en despertar
    izq_1.duty_u16(26000)    # izquierda, 40 %
    time.sleep(1)
    izq_1.duty_u16(0)
    time.sleep(1)
    der_1.duty_u16(26000)    # derecha, 40 %
    time.sleep(1)
finally:
    dormir.value(0)          # primero, dormir
    for p in todos:
        p.duty_u16(0)        # después, entradas en 0
