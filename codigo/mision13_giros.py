# Programa del libro «Mi primer robot». Copiado del capítulo con herramientas/extraer_codigo.py.
import ton
import time

try:
    ton.armar()
    ton.girar_der(50)          # giro en el lugar
    time.sleep(0.5)
    ton.frenar()
    time.sleep(1)

    ton.motor_izq(50)          # giro alrededor de la rueda derecha
    ton.frenar_der()           # la rueda derecha, frenada
    time.sleep(1)
    ton.frenar()
    time.sleep(1)

    ton.motor_izq(30)          # curva suave a la izquierda
    ton.motor_der(60)
    time.sleep(2)
finally:
    ton.apagar()
