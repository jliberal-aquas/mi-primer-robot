# Programa del libro «Mi primer robot». Copiado del capítulo con herramientas/extraer_codigo.py.
DISTANCIA_MINIMA = 15
PAUSA_MS = 200

def demasiado_cerca(cm):
    return cm < DISTANCIA_MINIMA
