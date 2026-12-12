# Programa del libro «Mi primer robot». Copiado del capítulo con herramientas/extraer_codigo.py.
import ton
import time

while True:
    d = ton.distancia()
    if d is None:
        ton.led.toggle()       # parpadeo: no sé
    elif d < 15:
        ton.led.on()           # algo cerca
    else:
        ton.led.off()          # nada cerca
    time.sleep(0.2)
