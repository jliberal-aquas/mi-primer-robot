# Programa del libro «Mi primer robot». Copiado del capítulo con herramientas/extraer_codigo.py.
import time

inicio = time.ticks_ms()
time.sleep(1.5)
fin = time.ticks_ms()
print(time.ticks_diff(fin, inicio), "ms")
