import ton
import time

try:
    ton.armar()       # espera el botón
    ton.avanzar(50)   # consigna 50
    time.sleep(2)
finally:
    ton.apagar()      # pase lo que pase
