from machine import Pin
import time

led = Pin("LED", Pin.OUT)
veces = 3                      # cuántos destellos
pausa = 0.2                    # segundos entre cambios

for i in range(veces):         # repite 'veces' veces
    led.on()
    time.sleep(pausa)
    led.off()
    time.sleep(pausa)
    print("Destello", i + 1)   # cuenta en voz alta

print("Listo")                 # ya salió del for
