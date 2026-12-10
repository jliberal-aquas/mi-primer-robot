import ton
import time

V_MIN = 30                     # tu fuerza mínima y un poco más
V_MAX = 70
v = V_MIN

try:
    while True:
        izq = ton.ve_negro_izq()
        der = ton.ve_negro_der()
        if izq and der:
            break
        elif izq:
            ton.motor_izq(0)
            ton.motor_der(v)
            v = max(V_MIN, v - 2)      # tuve que corregir: más lento
        elif der:
            ton.motor_izq(v)
            ton.motor_der(0)
            v = max(V_MIN, v - 2)
        else:
            ton.avanzar(v)
            v = min(V_MAX, v + 0.2)    # voy bien: un poco más rápido
        time.sleep(0.01)
finally:
    ton.frenar()
