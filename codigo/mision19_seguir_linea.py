import ton
import time

V = 40                         # velocidad de crucero

try:
    while True:
        izq = ton.ve_negro_izq()       # SENTIR
        der = ton.ve_negro_der()
        if izq and der:                # DECIDIR
            break                      # una marca cruzada: fin
        elif izq:
            ton.motor_izq(0)           # ACTUAR: dobla a la izquierda
            ton.motor_der(V)
        elif der:
            ton.motor_izq(V)           # dobla a la derecha
            ton.motor_der(0)
        else:
            ton.avanzar(V)             # va bien: sigue
        time.sleep(0.01)
finally:
    ton.frenar()
