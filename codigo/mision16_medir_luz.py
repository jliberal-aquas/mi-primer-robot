import ton
import time

while True:
    d = ton.distancia()
    if d is None:
        ton.led.toggle()   # no sé
    elif d < 15:
        ton.led.on()       # algo cerca
    else:
        ton.led.off()      # nada cerca
    time.sleep(0.2)
