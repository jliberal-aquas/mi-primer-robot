import ton
import time

try:
    ton.avanzar(50)            # media fuerza
    time.sleep(2)
finally:
    ton.frenar()               # pase lo que pase, frena
