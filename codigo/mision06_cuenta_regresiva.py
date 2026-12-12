# Programa del libro «Mi primer robot». Copiado del capítulo con herramientas/extraer_codigo.py.
import time

cuenta = 5
while cuenta > 0:              # mientras queden números
    print(cuenta)
    cuenta = cuenta - 1        # uno menos en cada vuelta
    time.sleep(1)
print("¡Despegue!")
