# Programa del libro «Mi primer robot». Copiado del capítulo con herramientas/extraer_codigo.py.
from machine import Pin, PWM
import time

dormir = Pin(14, Pin.OUT, value=0)            # SLP del DRV8833
izq_1 = PWM(Pin(10), freq=1000, duty_u16=0)   # AIN1
izq_2 = PWM(Pin(11), freq=1000, duty_u16=0)   # AIN2
der_1 = PWM(Pin(12), freq=1000, duty_u16=0)   # BIN1
der_2 = PWM(Pin(13), freq=1000, duty_u16=0)   # BIN2
led = Pin("LED", Pin.OUT, value=0)

TOPE = 65535
AJUSTE_IZQ = 1.0
AJUSTE_DER = 1.0

def _fuerza(consigna):
    consigna = min(abs(consigna), 100)
    return int(TOPE * consigna / 100)

def _rueda(uno, dos, consigna):
    f = _fuerza(consigna)
    if consigna > 0:
        dos.duty_u16(0)            # primero se apaga la entrada contraria
        uno.duty_u16(f)
    elif consigna < 0:
        uno.duty_u16(0)
        dos.duty_u16(f)
    else:
        uno.duty_u16(0)            # las dos en 0: rueda suelta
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

def soltar():                      # rueda libre
    motor_izq(0)
    motor_der(0)

def frenar():                      # freno: las dos entradas en alto
    for p in (izq_1, izq_2, der_1, der_2):
        p.duty_u16(TOPE)

def armar(segundos=3):
    soltar()
    for i in range(segundos):      # cuenta regresiva con la luz
        led.on()
        time.sleep(0.2)
        led.off()
        time.sleep(0.8)
    led.on()                       # luz fija: Tón está armado
    dormir.value(1)                # despierta al controlador
    time.sleep_ms(2)               # el controlador tarda un instante en despertar

def apagar():
    frenar()
    time.sleep(0.2)
    soltar()
    dormir.value(0)                # el controlador vuelve a dormir
    led.off()

def frenar_izq():                  # solo la rueda izquierda, frenada
    izq_1.duty_u16(TOPE)
    izq_2.duty_u16(TOPE)

def frenar_der():                  # solo la rueda derecha, frenada
    der_1.duty_u16(TOPE)
    der_2.duty_u16(TOPE)

from machine import time_pulse_us

trig = Pin(3, Pin.OUT, value=0)
eco = Pin(2, Pin.IN)
CM_POR_US = 0.0343             # cm que avanza el sonido en un microsegundo, a unos 20 °C
MINIMO_CM = 2                  # más cerca, el sensor no alcanza a oír el eco
MAXIMO_CM = 400                # más lejos, la medida no es confiable

def distancia():
    trig.off()
    time.sleep_us(2)
    trig.on()                  # lanza el chillido
    time.sleep_us(10)
    trig.off()
    t = time_pulse_us(eco, 1, 30000)   # espera el eco
    if t < 0:
        return None            # -1 o -2: no hubo eco a tiempo
    cm = t * CM_POR_US / 2
    if cm < MINIMO_CM or cm > MAXIMO_CM:
        return None            # fuera de lo que el sensor mide bien
    return cm

sensor_izq = Pin(16, Pin.IN)
sensor_cen = Pin(17, Pin.IN)
sensor_der = Pin(18, Pin.IN)

NEGRO_IZQ = 1                  # lo que entrega CADA sensor sobre la línea:
NEGRO_CEN = 1                  # se comprueba uno por uno
NEGRO_DER = 1

def linea():
    i = int(sensor_izq.value() == NEGRO_IZQ)
    c = int(sensor_cen.value() == NEGRO_CEN)
    d = int(sensor_der.value() == NEGRO_DER)
    return (i, c, d)           # 1 = ese sensor ve la línea
