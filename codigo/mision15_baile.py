# Programa del libro «Mi primer robot». Copiado del capítulo con herramientas/extraer_codigo.py.
import ton
import time

GIRO_DER = 0.45                # tus números de la Misión 13
VUELTA_IZQ = 1.8               # una vuelta entera, calibrada aparte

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
    for movimiento, segundos in baile:
        movimiento(50)         # ejecuta el paso
        time.sleep(segundos)
        ton.frenar()
        time.sleep(0.2)        # pausa entre pasos
finally:
    ton.apagar()
