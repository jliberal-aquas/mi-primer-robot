# Programa del libro «Mi primer robot». Copiado del capítulo con herramientas/extraer_codigo.py.
import ton
import time

CERCA = 20          # cm
CONSIGNA = 40
GIRO_DER = 0.45     # tu 90° derecha
DESCANSO_MS = 60
MAX_FALLOS = 5
DURACION_MS = 30000 # 30 s y se detiene

estado = "MEDIR"
fallos = 0

try:
    ton.armar()
    inicio = time.ticks_ms()
    while True:
        pasado = time.ticks_diff(time.ticks_ms(), inicio)
        if pasado > DURACION_MS:
            break                    # se acabó el tiempo
        if estado == "MEDIR":        # SENTIR
            time.sleep_ms(DESCANSO_MS)
            d = ton.distancia()
            if d is None:            # DECIDIR
                estado = "SIN_MEDIDA"
            else:
                fallos = 0           # midió bien
                if d < CERCA:
                    estado = "MANIOBRA"
                else:
                    estado = "AVANZAR"
        elif estado == "AVANZAR":    # ACTUAR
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
                break                # se rinde
            estado = "MEDIR"
    ton.apagar()
    if fallos >= MAX_FALLOS:
        for i in range(20):
            ton.led.toggle()         # aviso
            time.sleep(0.25)
finally:
    ton.apagar()
