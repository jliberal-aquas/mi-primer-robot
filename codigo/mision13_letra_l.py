# Programa del libro «Mi primer robot». Copiado del capítulo con herramientas/extraer_codigo.py.
import ton
import time

def cuarto_der():
    ton.girar_der(50)
    time.sleep(0.45)    # tu número
    ton.frenar()
    time.sleep(0.3)

def cuarto_izq():
    ton.girar_izq(50)
    time.sleep(0.47)    # tu número
    ton.frenar()
    time.sleep(0.3)

try:
    ton.armar()
    ton.avanzar(50)
    time.sleep(1)
    ton.frenar()
    time.sleep(0.3)
    cuarto_der()
    ton.avanzar(50)
    time.sleep(1)
finally:
    ton.apagar()
