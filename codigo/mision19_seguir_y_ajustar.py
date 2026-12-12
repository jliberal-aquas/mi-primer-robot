# Programa del libro «Mi primer robot». Copiado del capítulo con herramientas/extraer_codigo.py.
import ton
import time

def corregir(lectura, v):
    if lectura == (1, 1, 0):
        ton.motor_izq(v // 2)          # curva suave a la izquierda
        ton.motor_der(v)
    elif lectura == (1, 0, 0):
        ton.frenar_izq()               # curva cerrada a la izquierda
        ton.motor_der(v)
    elif lectura == (0, 1, 1):
        ton.motor_izq(v)               # curva suave a la derecha
        ton.motor_der(v // 2)
    elif lectura == (0, 0, 1):
        ton.motor_izq(v)               # curva cerrada a la derecha
        ton.frenar_der()
    else:
        ton.avanzar(v)                 # 0 1 0 o 1 1 1: derecho

V_MIN = 35                     # tu consigna mínima de la Misión 14, y un poco más
V_MAX = 70
SUBE_POR_S = 8                 # cuánto sube la consigna por segundo, si va centrado
BAJA_POR_S = 60                # cuánto baja por segundo, si está corrigiendo
BUSCAR = 40
BUSCAR_MS = 800

v = V_MIN
lado = "izq"
perdida_desde = None
motivo = "interrumpido"

try:
    ton.armar()
    antes = time.ticks_ms()
    while True:
        ahora = time.ticks_ms()
        dt = time.ticks_diff(ahora, antes) / 1000      # segundos desde la vuelta anterior
        antes = ahora
        lectura = ton.linea()
        if lectura == (1, 1, 1):
            motivo = "posible meta"
            break                                      # aquí, una sola vez basta

        if lectura == (0, 0, 0) or lectura == (1, 0, 1):
            v = V_MIN                                  # perdido: nunca acelera
            if perdida_desde is None:
                perdida_desde = ahora
                ton.frenar()
            elif time.ticks_diff(ahora, perdida_desde) > BUSCAR_MS:
                motivo = "perdida"
                break
            elif lado == "izq":
                ton.girar_izq(BUSCAR)
            else:
                ton.girar_der(BUSCAR)
        else:
            perdida_desde = None
            if lectura == (0, 1, 0):
                v = min(V_MAX, v + SUBE_POR_S * dt)    # voy bien: un poco más
            else:
                v = max(V_MIN, v - BAJA_POR_S * dt)    # corrijo: más despacio
            if lectura[0] == 1:
                lado = "izq"
            elif lectura[2] == 1:
                lado = "der"
            corregir(lectura, int(v))
        time.sleep_ms(5)
    ton.apagar()
    print("Terminé por:", motivo, "con consigna", int(v))
finally:
    ton.apagar()
