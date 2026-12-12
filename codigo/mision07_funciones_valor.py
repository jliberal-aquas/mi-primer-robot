# Programa del libro «Mi primer robot». Copiado del capítulo con herramientas/extraer_codigo.py.
def saludar():
    print("Hola")

def despedir():
    print("Chao")

accion = saludar
accion()

programa = [(saludar, 1), (despedir, 2)]
for orden, veces in programa:
    for i in range(veces):
        orden()
