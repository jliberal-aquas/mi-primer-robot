import time

inicio = time.ticks_ms()
time.sleep(1.5)
fin = time.ticks_ms()
print(time.ticks_diff(fin, inicio), "ms")
