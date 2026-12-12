import time

inicio = time.ticks_ms()
vueltas = 0
while time.ticks_diff(time.ticks_ms(), inicio) < 1000:
    vueltas = vueltas + 1
print("En un segundo di", vueltas, "vueltas")
