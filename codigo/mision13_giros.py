import ton
import time

try:
    ton.girar_der(50)          # giro en el lugar
    time.sleep(0.5)
    ton.frenar()
    time.sleep(1)

    ton.motor_izq(50)          # giro sobre la rueda derecha
    ton.motor_der(0)
    time.sleep(1)
    ton.frenar()
    time.sleep(1)

    ton.motor_izq(30)          # curva suave a la izquierda
    ton.motor_der(60)
    time.sleep(2)
finally:
    ton.frenar()
