import ton
import time

CERCA = 20                     # centímetros
GIRO = 0.45                    # tu número de la Misión 13

try:
    while True:
        d = ton.distancia()            # SENTIR
        if d is not None and d < CERCA:    # DECIDIR
            ton.frenar()               # ACTUAR: esquivar
            time.sleep(0.2)
            ton.retroceder(40)
            time.sleep(0.3)
            ton.girar_der(50)
            time.sleep(GIRO)
            ton.frenar()
        else:
            ton.avanzar(40)            # ACTUAR: seguir
        time.sleep(0.05)
finally:
    ton.frenar()
