# Arranque seguro: interruptor, pin de sueño, cuenta regresiva y lanzador

Status: superseded by ADR-0011 en lo que toca al lanzador y a la detección de USB.

QA-070, 076: `finally` no cubre cortes de energía ni cuelgues, y `main.py` arranca solo al reconectar el USB. Se descarta armar con el botón BOOTSEL porque `rp2.bootsel_button()` tiene un fallo reportado en Pico 2 W (siempre devuelve 1). Decisión: el interruptor del portapilas es la parada de emergencia; el pin de sueño del DRV8833 va a GP14 y `ton.armar()` solo lo activa después de poner los cuatro PWM en cero y de una cuenta regresiva de 3 s con el LED; `main.py` es un lanzador fijo que lee la detección de VBUS de la Pico 2 W (`Pin("WL_GPIO2")`) y no ejecuta `programa.py` si hay USB conectado.

## Consequences

Con la Pico apagada o reiniciada, las entradas del DRV8833 quedan en bajo por sus resistencias internas (hoja de datos de TI) y los motores en rueda libre; hay que verificarlo en el prototipo (prueba H02). El lanzador depende de `WL_GPIO2` (prueba H04); si el pin no existe, el lanzador se queda quieto. Los programas de prueba en el soporte se ejecutan desde Thonny, sin pasar por el lanzador.
