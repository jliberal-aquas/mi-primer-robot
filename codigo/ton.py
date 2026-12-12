# Programa del libro «Mi primer robot». Copiado del capítulo con herramientas/extraer_codigo.py.
from machine import Pin, PWM
import time

dormir = Pin(14, Pin.OUT, value=0)   # SLP
izq_1 = PWM(Pin(10), freq=1000, duty_u16=0)
izq_2 = PWM(Pin(11), freq=1000, duty_u16=0)
der_1 = PWM(Pin(12), freq=1000, duty_u16=0)
der_2 = PWM(Pin(13), freq=1000, duty_u16=0)
led = Pin("LED", Pin.OUT, value=0)
boton = Pin(15, Pin.IN, Pin.PULL_UP)

TOPE = 65535
AJUSTE_IZQ = 1.0
AJUSTE_DER = 1.0
PAUSA_CAMBIO_MS = 150

def _fuerza(consigna):
    consigna = min(abs(consigna), 100)
    return int(TOPE * consigna / 100)

def _rueda(uno, dos, consigna):
    f = _fuerza(consigna)
    if consigna > 0:
        if dos.duty_u16() > 0 and uno.duty_u16() == 0:
            dos.duty_u16(TOPE)    # iba al revés: frena
            uno.duty_u16(TOPE)
            time.sleep_ms(PAUSA_CAMBIO_MS)
        dos.duty_u16(0)           # apaga la contraria
        uno.duty_u16(f)
    elif consigna < 0:
        if uno.duty_u16() > 0 and dos.duty_u16() == 0:
            uno.duty_u16(TOPE)
            dos.duty_u16(TOPE)
            time.sleep_ms(PAUSA_CAMBIO_MS)
        uno.duty_u16(0)
        dos.duty_u16(f)
    else:
        uno.duty_u16(0)           # rueda suelta
        dos.duty_u16(0)

def motor_izq(consigna):
    _rueda(izq_1, izq_2, consigna * AJUSTE_IZQ)

def motor_der(consigna):
    _rueda(der_1, der_2, consigna * AJUSTE_DER)

def avanzar(consigna=50):
    motor_izq(consigna)
    motor_der(consigna)

def retroceder(consigna=50):
    motor_izq(-consigna)
    motor_der(-consigna)

def girar_izq(consigna=50):
    motor_izq(-consigna)
    motor_der(consigna)

def girar_der(consigna=50):
    motor_izq(consigna)
    motor_der(-consigna)

def soltar():                # rueda libre
    motor_izq(0)
    motor_der(0)

def frenar():                # las cuatro en alto
    for p in (izq_1, izq_2, der_1, der_2):
        p.duty_u16(TOPE)

def frenar_izq():
    izq_1.duty_u16(TOPE)
    izq_2.duty_u16(TOPE)

def frenar_der():
    der_1.duty_u16(TOPE)
    der_2.duty_u16(TOPE)

def apagar():
    dormir.value(0)          # 1.º: dormir
    for p in (izq_1, izq_2, der_1, der_2):
        p.duty_u16(0)
    led.off()

def _esperar_boton(ms=500):
    inicio = None
    while True:
        if boton.value() == 0:
            if inicio is None:
                inicio = time.ticks_ms()
            ahora = time.ticks_ms()
            if time.ticks_diff(ahora, inicio) >= ms:
                return
        else:
            inicio = None
        led.value(time.ticks_ms() // 250 % 2)
        time.sleep_ms(10)

def armar(segundos=3):
    apagar()                 # parte de cero
    _esperar_boton()
    while boton.value() == 0:
        time.sleep_ms(10)    # espera que lo sueltes
    for i in range(segundos):
        led.on()
        time.sleep(0.2)
        led.off()
        time.sleep(0.8)
    led.on()                 # luz fija: armado
    dormir.value(1)
    time.sleep_ms(2)

from machine import time_pulse_us

trig = Pin(3, Pin.OUT, value=0)
eco = Pin(2, Pin.IN, Pin.PULL_DOWN)
CM_POR_US = 0.0343   # a unos 20 °C
MINIMO_CM = 2
MAXIMO_CM = 400

def distancia():
    if eco.value() == 1:
        return None      # eco viejo
    trig.off()
    time.sleep_us(2)
    trig.on()            # chillido
    time.sleep_us(10)
    trig.off()
    t = time_pulse_us(eco, 1, 30000)
    if t < 0:
        return None      # sin eco a tiempo
    cm = t * CM_POR_US / 2
    if cm < MINIMO_CM or cm > MAXIMO_CM:
        return None      # fuera de rango
    return cm

sensor_izq = Pin(16, Pin.IN)
sensor_cen = Pin(17, Pin.IN)
sensor_der = Pin(18, Pin.IN)

# valor de cada sensor sobre la línea
NEGRO_IZQ = 1
NEGRO_CEN = 1
NEGRO_DER = 1

def linea():
    i = int(sensor_izq.value() == NEGRO_IZQ)
    c = int(sensor_cen.value() == NEGRO_CEN)
    d = int(sensor_der.value() == NEGRO_DER)
    return (i, c, d)   # 1: ve la línea
