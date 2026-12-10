from machine import Pin, PWM
import time

izq_a = PWM(Pin(10))           # IN1
izq_b = PWM(Pin(11))           # IN2
der_a = PWM(Pin(12))           # IN3
der_b = PWM(Pin(13))           # IN4
todos = (izq_a, izq_b, der_a, der_b)

for p in todos:
    p.freq(1000)               # mil pulsos por segundo
    p.duty_u16(0)              # todo apagado

try:
    izq_a.duty_u16(26000)      # rueda izquierda, a poca fuerza
    time.sleep(1)
    izq_a.duty_u16(0)
    time.sleep(1)
    der_a.duty_u16(26000)      # rueda derecha
    time.sleep(1)
finally:
    for p in todos:
        p.duty_u16(0)          # pase lo que pase, apaga
