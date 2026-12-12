# Programa del libro «Mi primer robot». Copiado del capítulo con herramientas/extraer_codigo.py.
import ton
import time

CERCA = 20                     # cm: más cerca que esto, maniobra
CONSIGNA = 40                  # empieza despacio
GIRO_DER = 0.45                # tu número de la Misión 13
DESCANSO_MS = 60               # el sensor descansa entre medidas
MAX_FALLOS = 5                 # medidas inválidas seguidas antes de rendirse

estado = "MEDIR"
fallos = 0

try:
    ton.armar()
    while True:
        if estado == "MEDIR":                  # SENTIR
            time.sleep_ms(DESCANSO_MS)
            d = ton.distancia()
            if d is None:                      # DECIDIR
                estado = "SIN_MEDIDA"
            elif d < CERCA:
                estado = "MANIOBRA"
            else:
                fallos = 0
                estado = "AVANZAR"
        elif estado == "AVANZAR":              # ACTUAR
            ton.avanzar(CONSIGNA)
            estado = "MEDIR"
        elif estado == "MANIOBRA":
            ton.frenar()
            time.sleep(0.2)
            ton.retroceder(CONSIGNA)
            time.sleep(0.3)
            ton.frenar()
            time.sleep(0.2)
            ton.girar_der(50)
            time.sleep(GIRO_DER)
            ton.frenar()
            estado = "MEDIR"
        elif estado == "SIN_MEDIDA":
            ton.frenar()
            fallos = fallos + 1
            if fallos >= MAX_FALLOS:
                break                          # se rinde
            estado = "MEDIR"

    ton.apagar()                               # solo llega aquí si se rindió
    for i in range(20):
        ton.led.toggle()                       # aviso: no sé qué hay adelante
        time.sleep(0.25)
finally:
    ton.apagar()
