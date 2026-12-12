# Programa del libro «Mi primer robot». Copiado del capítulo con herramientas/extraer_codigo.py.
import ton
import time

MIN_IZQ = 35     # tus mínimos en el suelo
MIN_DER = 35
BUSCAR = 40      # más que tus mínimos
BUSCAR_MS = 800
META_LECTURAS = 3

def corregir(lectura, v):
    if lectura == (1, 1, 0):
        ton.motor_izq(MIN_IZQ)   # suave
        ton.motor_der(v)
    elif lectura == (1, 0, 0):
        ton.frenar_izq()         # cerrada
        ton.motor_der(v)
    elif lectura == (0, 1, 1):
        ton.motor_izq(v)
        ton.motor_der(MIN_DER)
    elif lectura == (0, 0, 1):
        ton.motor_izq(v)
        ton.frenar_der()
    else:
        ton.avanzar(v)           # 010 o 111

def perdida(lectura):
    return lectura == (0, 0, 0) or lectura == (1, 0, 1)

def _lado(lectura, lado):
    if lectura[0] == 1 and lectura[2] == 0:
        return "izq"
    if lectura[2] == 1 and lectura[0] == 0:
        return "der"
    return lado                  # 010 o 111: igual

def avisar():
    for i in range(20):
        ton.led.toggle()
        time.sleep(0.25)

def seguir(v, elegir):
    lado = None
    perdida_desde = None
    meta = 0
    antes = time.ticks_ms()
    while True:
        ahora = time.ticks_ms()
        dt = time.ticks_diff(ahora, antes) / 1000
        antes = ahora
        lectura = ton.linea()             # SENTIR
        v = elegir(v, lectura, dt)
        if lectura == (1, 1, 1):          # ¿meta?
            meta = meta + 1
            if meta >= META_LECTURAS:
                return ("meta", v)
        else:
            meta = 0

        if perdida(lectura):
            if perdida_desde is None:
                perdida_desde = ahora
                ton.frenar()
            buscando = time.ticks_diff(ahora, perdida_desde)
            if lado is None or buscando > BUSCAR_MS:
                return ("perdida", v)
            if lado == "izq":
                ton.girar_izq(BUSCAR)
            else:
                ton.girar_der(BUSCAR)
        else:
            perdida_desde = None
            lado = _lado(lectura, lado)
            corregir(lectura, int(v))     # ACTUAR
        time.sleep_ms(5)
