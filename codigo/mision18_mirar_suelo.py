import ton
import time

while True:
    print(ton.sensor_izq.value(), ton.sensor_der.value())
    time.sleep(0.3)
