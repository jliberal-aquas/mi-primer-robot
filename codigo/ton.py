from machine import Pin, PWM
import time

izq_a = PWM(Pin(10))
izq_b = PWM(Pin(11))
der_a = PWM(Pin(12))
der_b = PWM(Pin(13))
for p in (izq_a, izq_b, der_a, der_b):
    p.freq(1000)
    p.duty_u16(0)

AJUSTE_IZQ = 1.0
AJUSTE_DER = 1.0

def _fuerza(v):
    v = min(abs(v), 100)
    return int(65535 * v / 100)

def motor_izq(v):
    v = v * AJUSTE_IZQ
    if v >= 0:
        izq_a.duty_u16(_fuerza(v))
        izq_b.duty_u16(0)
    else:
        izq_a.duty_u16(0)
        izq_b.duty_u16(_fuerza(v))

def motor_der(v):
    v = v * AJUSTE_DER
    if v >= 0:
        der_a.duty_u16(_fuerza(v))
        der_b.duty_u16(0)
    else:
        der_a.duty_u16(0)
        der_b.duty_u16(_fuerza(v))

def avanzar(v=50):
    motor_izq(v)
    motor_der(v)

def retroceder(v=50):
    motor_izq(-v)
    motor_der(-v)

def girar_izq(v=50):
    motor_izq(-v)
    motor_der(v)

def girar_der(v=50):
    motor_izq(v)
    motor_der(-v)

def frenar():
    motor_izq(0)
    motor_der(0)


# ---- agregado en la Misión 16
from machine import time_pulse_us

trig = Pin(3, Pin.OUT)
eco = Pin(2, Pin.IN)

def distancia():
    trig.off()
    time.sleep_us(2)
    trig.on()                  # lanza el chillido
    time.sleep_us(10)
    trig.off()
    t = time_pulse_us(eco, 1, 30000)   # espera el eco
    if t < 0:
        return None            # no volvió ningún eco
    return t * 0.0343 / 2      # centímetros


# ---- agregado en la Misión 18
sensor_izq = Pin(16, Pin.IN)
sensor_der = Pin(17, Pin.IN)

NEGRO = 1                      # lo que entrega tu sensor sobre negro

def ve_negro_izq():
    return sensor_izq.value() == NEGRO

def ve_negro_der():
    return sensor_der.value() == NEGRO
