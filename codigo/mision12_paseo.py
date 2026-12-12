# Programa del libro «Mi primer robot». Copiado del capítulo con herramientas/extraer_codigo.py.
import ton
import time

try:
    ton.armar()                # cuenta regresiva y despierta
    ton.avanzar(50)            # consigna 50
    time.sleep(2)
finally:
    ton.apagar()               # pase lo que pase en el programa, apaga
