# Programa del libro «Mi primer robot». Copiado del capítulo con herramientas/extraer_codigo.py.
from machine import Pin

def hay_usb():
    try:
        return Pin("WL_GPIO2", Pin.IN).value() == 1
    except:
        return True                # si no puedo saberlo, me quedo quieto

if hay_usb():
    print("USB conectado: modo seguro. Tón no se moverá.")
else:
    import programa                # ejecuta programa.py
