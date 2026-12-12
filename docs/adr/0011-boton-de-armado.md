# Permiso de movimiento con botón de armado, no con detección de USB

Reemplaza la parte del lanzador de ADR 0007. La QA v1.2 (V12-086, V12-087) mostró que detectar el USB con `WL_GPIO2` no autoriza nada: no prueba que alguien esté mirando, falla en reinicios con pilas y depende de un alias sin verificar. Decidimos separar **encender** de **autorizar**: `main.py` solo importa `programa.py`, y todo programa que mueve motores empieza con `ton.armar()`, que duerme al controlador, espera un pulsador en GP15 (pin 20, a tierra, con pull-up interno) apretado 0,5 s, espera que se suelte, hace la cuenta regresiva de 3 s y recién entonces despierta el DRV8833.

## Consequences

- `apagar()` duerme al controlador como **primera** orden, antes de tocar las entradas, y es repetible; `_rueda` frena 150 ms antes de invertir el sentido de una rueda, así ningún programa tiene que recordarlo.
- La seguridad depende de que la plaquita DRV8833 deje SLP en bajo sin la Pico: Adafruit #3297 lo hace (pull-down interno del chip); Pololu #2130 trae pull-up a VIN y no sirve sin modificar. La Misión 11 incluye una prueba funcional (SLP desconectado, AIN1 en alto, ruedas en el aire) que debe hacerse en el prototipo (PENDIENTE HARDWARE).
- Se agregan dos conductores (A y B) para el pulsador; la numeración 1–31 no cambia.
- Los programas de prueba ejecutados desde Thonny también esperan el botón.
