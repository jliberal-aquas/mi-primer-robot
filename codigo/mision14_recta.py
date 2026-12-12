# Programa del libro «Mi primer robot». Copiado del capítulo con herramientas/extraer_codigo.py.
import ton
import time

UN_METRO = 3.3   # tus segundos para 1 m

try:
    ton.armar()
    ton.avanzar(50)
    time.sleep(UN_METRO)
    ton.frenar()
    time.sleep(0.5)
finally:
    ton.apagar()
