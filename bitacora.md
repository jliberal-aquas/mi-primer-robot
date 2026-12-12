Los hechos de esta edición de prueba se consultaron entre el 10 y el 12 de diciembre de 2026. Los programas se escribieron a partir de estas fuentes y todavía no se han ejecutado en un robot armado.

**Documentación oficial**

- [Raspberry Pi: documentación de la serie Pico](https://www.raspberrypi.com/documentation/microcontrollers/pico-series.html)
- [Raspberry Pi Pico 2 W: hoja de datos](https://datasheets.raspberrypi.com/picow/pico-2-w-datasheet.pdf) — entrada VSYS, LED y VBUS en el chip inalámbrico
- [Raspberry Pi Pico 2 W: diagrama de pines](https://datasheets.raspberrypi.com/picow/pico-2-w-pinout.pdf)
- [MicroPython: referencia rápida para RP2](https://docs.micropython.org/en/latest/rp2/quickref.html)
- [MicroPython: clase Pin](https://docs.micropython.org/en/latest/library/machine.Pin.html)
- [MicroPython: clase PWM](https://docs.micropython.org/en/latest/library/machine.PWM.html) — constructor con `freq` y `duty_u16`
- [MicroPython: módulo machine, time_pulse_us](https://docs.micropython.org/en/latest/library/machine.html) — respuestas −1 y −2
- [MicroPython: módulo time](https://docs.micropython.org/en/latest/library/time.html) — `ticks_ms`, `ticks_us`, `ticks_diff`
- [MicroPython: descargas](https://micropython.org/download/)
- [Thonny](https://thonny.org)

**Hojas de datos de las piezas**

- [Texas Instruments: DRV8833](https://www.ti.com/lit/ds/symlink/drv8833.pdf) — tabla de entradas, pin de sueño y resistencias internas
- [Vishay: TCRT5000](https://www.vishay.com/docs/83760/tcrt5000.pdf) — sensor reflectivo infrarrojo
- [Adafruit: sensor ultrasónico RCWL-1601, de 3 a 5 V](https://www.adafruit.com/product/4007)
- [Adafruit: motor con caja de engranajes 1:48](https://www.adafruit.com/product/3777) — velocidad sin carga
- [Adafruit: rueda para ese motor](https://www.adafruit.com/product/3766)
- [ISO 8373:2021, vocabulario de robótica](https://www.iso.org/standard/75539.html)

**Montajes de referencia**

- [Adafruit: fundamentos del cartón](https://learn.adafruit.com/cardboard-fundamentals.md?view=all)
- [SparkFun: robot de caja roja, armado del chasis](https://learn.sparkfun.com/tutorials/red-box-robot-hookup-guide/building-the-chassis)

**Matriz de afirmaciones**

Cada afirmación técnica del libro tiene un estado. **Fuente**: viene de una hoja de datos o documentación oficial. **Estimación**: es un valor típico o calculado, que el libro marca como aproximado. **Por medir**: se confirmará con la prueba indicada en el prototipo.

| N.º | Afirmación | Misión | Estado | Cómo se confirma |
|---|---|---|---|---|
| A01 | La entrada VSYS de la Pico 2 W trabaja entre unos 2 y 5 V | 2, 10 | Fuente | Hoja de datos de la Pico 2 W |
| A02 | 4 pilas recién cargadas o compradas pueden pasar de 5 V | 2, 10 | Estimación | H01: medir 3 y 4 pilas nuevas con multímetro |
| A03 | Caída del diodo 1N5817 de unas décimas de voltio | 10 | Fuente | Hoja de datos del 1N5817; H01 |
| A04 | El DRV8833 trabaja con motores de 2,7 a 10,8 V | 3 | Fuente | Hoja de datos del DRV8833 |
| A05 | Tabla de entradas: 00 suelto, 10 y 01 giro, 11 freno | 3, 12 | Fuente | Hoja de datos del DRV8833; H03 |
| A06 | Entradas y pin de sueño del DRV8833 con resistencia interna a tierra | 11 | Fuente | Hoja de datos; H02: reiniciar la Pico con motores en el soporte |
| A07 | El LED de la Pico 2 W está en el chip inalámbrico y no admite PWM | 5 | Fuente | Hoja de datos de la Pico 2 W |
| A08 | `Pin("WL_GPIO2")` vale 1 con el USB conectado | 12 | Fuente parcial | H04: probar el lanzador con y sin USB |
| A09 | Motor de referencia: unas 185 vueltas por minuto sin carga a 4,5 V | 3 | Fuente | Ficha del fabricante; la velocidad en el suelo se mide en la Misión 12 |
| A10 | Rueda de unos 6,5 cm de diámetro; vía de unos 13 cm | 3, 13 | Estimación | H05: medir con regla |
| A11 | Consumo medio de unos 400 mA con los dos motores | 10 | Estimación | H06: medir con multímetro en serie, con un adulto |
| A12 | Pesos de las piezas de la Figura 3 | 8 | Estimación | H07: pesar con balanza de cocina |
| A13 | Medidas del molde, altura del chasis y de la pestaña | 8, 18 | Estimación | H08: presentar las piezas reales antes de cortar |
| A14 | Sonido a unos 343 m/s en aire a unos 20 °C | 16 | Fuente | Valor de referencia de física |
| A15 | El sensor de distancia necesita unos 60 ms entre medidas | 16, 17 | Fuente parcial | Ficha del vendedor; H09: medir con y sin pausa |
| A16 | `time_pulse_us` responde −2 si el pulso no empieza y −1 si no termina | 16 | Fuente | Documentación de MicroPython |
| A17 | Los módulos TCRT5000 funcionan a 3,3 V y su salida no pasa de ese voltaje | 18 | Fuente parcial | H10: medir la salida DO con multímetro |
| A18 | Cinta aisladora negra devuelve poco infrarrojo | 18 | Estimación | Experimento de la Misión 18 |
| A19 | Duración de una vuelta del ciclo de esquivar y de seguir línea | 17, 19 | Por medir | Experimentos con `ticks_us` de las misiones 17 y 19 |
| A20 | Tiempos de giro, consigna mínima y ajustes de rueda | 13, 14 | Por medir | Ficha de calibración de la Misión 14 |
| A21 | Los nombres de los menús de Thonny | 4 | Por medir | H11: instalar en Windows, macOS y Linux y fotografiar |

**Lo que este libro no pudo comprobar**

Ninguno de los programas se ha ejecutado todavía en una Pico 2 W real con el DRV8833 y los sensores. Las pruebas H01 a H11 de esta tabla son la lista de trabajo del prototipo. Hasta completarlas, todo valor marcado como estimación o por medir debe tomarse como punto de partida.
