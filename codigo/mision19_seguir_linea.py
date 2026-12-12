# Programa del libro «Mi primer robot». Copiado del capítulo con herramientas/extraer_codigo.py.
import ton
import time

def corregir(lectura, v):
    if lectura == (1, 1, 0):
        ton.motor_izq(v // 2)          # curva suave a la izquierda
        ton.motor_der(v)
    elif lectura == (1, 0, 0):
        ton.frenar_izq()               # curva cerrada a la izquierda
        ton.motor_der(v)
    elif lectura == (0, 1, 1):
        ton.motor_izq(v)               # curva suave a la derecha
        ton.motor_der(v // 2)
    elif lectura == (0, 0, 1):
        ton.motor_izq(v)               # curva cerrada a la derecha
        ton.frenar_der()
    else:
        ton.avanzar(v)                 # 0 1 0 o 1 1 1: derecho

V = 40                         # consigna de crucero, mayor que tu mínimo
BUSCAR = 40                    # consigna para buscar la línea perdida
BUSCAR_MS = 800                # cuánto la busca antes de rendirse
META_LECTURAS = 3              # veces seguidas que debe ver 1 1 1

lado = "izq"                   # dónde vio la línea por última vez
perdida_desde = None           # cuándo empezó a no verla
meta = 0
motivo = "interrumpido"

try:
    ton.armar()
    while True:
        lectura = ton.linea()                  # SENTIR
        if lectura == (1, 1, 1):               # DECIDIR: ¿meta?
            meta = meta + 1
            if meta >= META_LECTURAS:
                motivo = "meta"
                break
        else:
            meta = 0
        if lectura == (0, 0, 0) or lectura == (1, 0, 1):
            if perdida_desde is None:          # recién la perdió
                perdida_desde = time.ticks_ms()
                ton.frenar()
                time.sleep(0.1)
            elif time.ticks_diff(time.ticks_ms(), perdida_desde) > BUSCAR_MS:
                motivo = "perdida"
                break
            elif lado == "izq":                # la busca hacia el último lado
                ton.girar_izq(BUSCAR)
            else:
                ton.girar_der(BUSCAR)
        else:
            perdida_desde = None
            if lectura[0] == 1:                # recuerda el lado
                lado = "izq"
            elif lectura[2] == 1:
                lado = "der"
            corregir(lectura, V)               # ACTUAR
        time.sleep_ms(5)
    ton.apagar()
    print("Terminé por:", motivo)
    if motivo == "perdida":
        for i in range(20):
            ton.led.toggle()                   # aviso: me perdí
            time.sleep(0.25)
finally:
    ton.apagar()
