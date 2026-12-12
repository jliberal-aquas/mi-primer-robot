# Programa del libro «Mi primer robot». Copiado del capítulo con herramientas/extraer_codigo.py.
import ton
import time

peor = 0
total = 0
try:
    ton.armar()
    for i in range(50):
        inicio = time.ticks_us()
        time.sleep_ms(60)              # lo mismo que hace MEDIR
        d = ton.distancia()
        ton.avanzar(40)                # lo mismo que hace AVANZAR
        dura = time.ticks_diff(time.ticks_us(), inicio)
        total = total + dura
        peor = max(peor, dura)
finally:
    ton.apagar()
print("Promedio:", total // 50, "microsegundos")
print("Peor:", peor, "microsegundos")
