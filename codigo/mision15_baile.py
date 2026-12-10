import ton
import time

GIRO = 0.45                    # tu número de la Misión 13

baile = [
    (ton.avanzar, 1.0),
    (ton.girar_der, GIRO),
    (ton.avanzar, 1.0),
    (ton.girar_der, GIRO),
    (ton.retroceder, 0.5),
    (ton.girar_izq, GIRO * 4),  # una vuelta entera
]

try:
    for movimiento, segundos in baile:
        movimiento(50)         # ejecuta el paso
        time.sleep(segundos)
        ton.frenar()
        time.sleep(0.2)        # pausa entre pasos
finally:
    ton.frenar()
