import ton
import time

try:
    ton.armar()
    for c in range(0, 51, 10):
        ton.avanzar(c)
        time.sleep_ms(100)
    time.sleep(1)
finally:
    ton.apagar()
