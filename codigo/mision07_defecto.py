# Programa del libro «Mi primer robot». Copiado del capítulo con herramientas/extraer_codigo.py.
def parpadear(veces, pausa=0.2):
    for i in range(veces):
        print("destello", i + 1, "pausa", pausa)

parpadear(2)
parpadear(2, 0.5)
parpadear(2, pausa=1)
