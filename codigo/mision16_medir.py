import ton
import time

while True:
    d = ton.distancia()
    if d is None:
        print("No veo nada cerca")
    else:
        print(round(d), "cm")
    time.sleep(0.5)
