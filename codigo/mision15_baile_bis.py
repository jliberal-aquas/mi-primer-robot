# Programa del libro «Mi primer robot». Copiado del capítulo con herramientas/extraer_codigo.py.
import ton
import time

GIRO_DER = 0.45
VUELTA_IZQ = 1.8

baile = [
    (ton.avanzar, 1.0),
    (ton.girar_der, GIRO_DER),
    (ton.avanzar, 1.0),
    (ton.girar_der, GIRO_DER),
    (ton.retroceder, 0.5),
    (ton.girar_izq, VUELTA_IZQ),
]

try:
    ton.armar()
    for vuelta in range(3):
        for movimiento, segundos in baile:
            movimiento(50)
            time.sleep(segundos)
            ton.frenar()
            time.sleep(0.2)
        ton.led.off()    # un parpadeo
        time.sleep(0.3)
        ton.led.on()
finally:
    ton.apagar()
