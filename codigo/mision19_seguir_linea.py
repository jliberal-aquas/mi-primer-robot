# Programa del libro «Mi primer robot». Copiado del capítulo con herramientas/extraer_codigo.py.
import ton
import seguidor

V = 50   # tus mínimos + 15

def fija(v, lectura, dt):
    return v     # siempre la misma

try:
    ton.armar()
    motivo, v = seguidor.seguir(V, fija)
    ton.apagar()
    print("Terminé por:", motivo)
    if motivo == "perdida":
        seguidor.avisar()
finally:
    ton.apagar()
