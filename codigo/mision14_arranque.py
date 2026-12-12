# Programa del libro «Mi primer robot». Copiado del capítulo con herramientas/extraer_codigo.py.
import ton
import time

ruedas = (("izq", ton.motor_izq), ("der", ton.motor_der))
try:
    ton.armar()
    for nombre, motor in ruedas:
        for sentido in (1, -1):
            for consigna in (15, 20, 25, 30, 35, 40):
                print(nombre, sentido * consigna)
                motor(sentido * consigna)
                time.sleep(0.5)   # breve
                ton.frenar()
                time.sleep(1)     # para anotar
finally:
    ton.apagar()
