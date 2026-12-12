# Programa del libro «Mi primer robot». Copiado del capítulo con herramientas/extraer_codigo.py.
import time

estado = "verde"
for vuelta in range(6):
    print(estado)
    if estado == "verde":
        estado = "amarillo"
    elif estado == "amarillo":
        estado = "rojo"
    else:
        estado = "verde"
    time.sleep(1)
