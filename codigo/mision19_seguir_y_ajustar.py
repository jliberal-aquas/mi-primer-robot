# Programa del libro «Mi primer robot». Copiado del capítulo con herramientas/extraer_codigo.py.
import ton
import seguidor

V_MIN = 50   # tus mínimos + 15
V_MAX = 70
SUBE_POR_S = 8
BAJA_POR_S = 60

def ajustar(v, lectura, dt):
    if seguidor.perdida(lectura):
        return V_MIN                # perdido
    if lectura == (0, 1, 0):
        return min(V_MAX, v + SUBE_POR_S * dt)
    return max(V_MIN, v - BAJA_POR_S * dt)

try:
    ton.armar()
    motivo, v = seguidor.seguir(V_MIN, ajustar)
    ton.apagar()
    print("Terminé por:", motivo, "con", int(v))
    if motivo == "perdida":
        seguidor.avisar()
finally:
    ton.apagar()
