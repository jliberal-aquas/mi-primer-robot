# Programa del libro «Mi primer robot». Copiado del capítulo con herramientas/extraer_codigo.py.
from machine import Pin, PWM
import time

dormir = Pin(14, Pin.OUT, value=0)            # SLP en 0: controlador dormido
izq_1 = PWM(Pin(10), freq=1000, duty_u16=0)   # AIN1, parte apagado
izq_2 = PWM(Pin(11), freq=1000, duty_u16=0)   # AIN2
der_1 = PWM(Pin(12), freq=1000, duty_u16=0)   # BIN1
der_2 = PWM(Pin(13), freq=1000, duty_u16=0)   # BIN2
todos = (izq_1, izq_2, der_1, der_2)

try:
    dormir.value(1)            # despierta al controlador
    time.sleep_ms(2)           # tarda un instante en despertar
    izq_1.duty_u16(26000)      # rueda izquierda, a poca fuerza
    time.sleep(1)
    izq_1.duty_u16(0)
    time.sleep(1)
    der_1.duty_u16(26000)      # rueda derecha
    time.sleep(1)
finally:
    for p in todos:
        p.duty_u16(0)          # todas las entradas en 0
    dormir.value(0)            # y el controlador, a dormir
