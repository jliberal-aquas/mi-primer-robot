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
- [Adafruit: DRV8833 DC/Stepper Motor Driver Breakout](https://learn.adafruit.com/adafruit-drv8833-dc-stepper-motor-driver-breakout-board/pinouts) — SLP en bajo por la resistencia interna; VM sin protección
- [Pololu: DRV8833 Dual Motor Driver Carrier](https://www.pololu.com/product/2130) — nSLEEP con pull-up en la placa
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
| A01 | La entrada VSYS de la Pico 2 W acepta de 1,8 a 5,5 V; el libro usa 2–5 V como margen de diseño | 2, 10 | Fuente | Hoja de datos de la Pico 2 W |
| A02 | 4 pilas recién cargadas o compradas pueden pasar de 5 V | 2, 10 | Estimación | H01: medir 3 y 4 pilas nuevas con multímetro |
| A03 | Caída del diodo 1N5817 de unas décimas de voltio | 10 | Fuente | Hoja de datos del 1N5817; H01 |
| A04 | El DRV8833 trabaja con motores de 2,7 a 10,8 V | 3 | Fuente | Hoja de datos del DRV8833 |
| A05 | Tabla de entradas: 00 suelto, 10 y 01 giro, 11 freno | 3, 12 | Fuente | Hoja de datos del DRV8833; H03 |
| A06 | Entradas y pin de sueño del chip DRV8833 con resistencia interna a tierra; la plaquita de Adafruit lo deja así y la de Pololu agrega pull-up a VIN | 3, 11 | Fuente | Hoja de datos de TI y fichas de Adafruit y Pololu; H02: Revisión 3 de la Misión 11 con la plaquita real |
| A07 | El LED de la Pico 2 W está en el chip inalámbrico y no admite PWM | 5 | Fuente | Hoja de datos de la Pico 2 W |
| A08 | Un pulsador a tierra en GP15 con `Pin.PULL_UP` lee 1 suelto y 0 apretado | 11, 12 | Fuente | Documentación de MicroPython; H04: `lee_boton.py` y armado en el prototipo |
| A09 | Motor de referencia: unas 185 vueltas por minuto sin carga a 4,5 V | 3 | Fuente | Ficha del fabricante; la velocidad en el suelo se mide en la Misión 12 |
| A10 | Rueda de unos 6,5 cm de diámetro; vía de unos 13 cm | 3, 13 | Estimación | H05: medir con regla |
| A11 | Consumo medio de unos 400 mA con los dos motores | 10 | Estimación | H06: medir con multímetro en serie, con un adulto |
| A12 | Pesos de las piezas de la Figura 3 | 8 | Estimación | H07: pesar con balanza de cocina |
| A13 | Medidas del molde, altura del chasis y de la pestaña | 8, 18 | Estimación | H08: presentar las piezas reales antes de cortar |
| A14 | Sonido a unos 343 m/s en aire a unos 20 °C | 16 | Fuente | Valor de referencia de física |
| A15 | El sensor de distancia necesita unos 60 ms entre medidas | 16, 17 | Fuente parcial | Ficha del vendedor; H09: medir con y sin pausa |
| A16 | `time_pulse_us` responde −2 si el pulso no empieza y −1 si no termina; la espera se aplica a cada etapa | 16 | Fuente | Documentación de MicroPython |
| A17 | Los módulos TCRT5000 con LM393 funcionan a 3,3 V y su salida no pasa de ese voltaje | 18 | Fuente parcial | H10: medir la salida DO con multímetro antes de conectarla (Misión 18) |
| A18 | Cinta aisladora negra devuelve poco infrarrojo | 18 | Estimación | Experimento de la Misión 18 |
| A19 | Duración de una vuelta del ciclo de esquivar y de seguir línea | 17, 19 | Por medir | Experimentos con `ticks_us` de las misiones 17 y 19 |
| A20 | Tiempos de giro, consigna mínima y ajustes de rueda | 13, 14 | Por medir | Ficha de calibración de la Misión 14 |
| A21 | Los nombres de los menús de Thonny | 4 | Por medir | H11: instalar en Windows, macOS y Linux y fotografiar |
| A22 | Con cinta de 19 mm y sensores a 15 mm entre centros, dos vecinos pueden ver la línea a la vez y no hay hueco 000 | 18 | Estimación (geometría de puntos) | H12: deslizar la cinta de a 2 mm bajo los sensores reales |
| A23 | Las plaquitas de sensor de línea miden unos 14 mm de ancho | 18 | Estimación | H12: medir los módulos comprados |
| A24 | Cómo se curva el cartón según la dirección de las flautas | 8 | Por medir | Ensayos 1 a 3 de la Misión 8 con el cartón real |
| A25 | El cambio de sentido con freno de 150 ms protege los engranajes y no reinicia la Pico | 12 | Por medir | H03: invertir en el soporte con pilas nuevas y usadas |

**Lo que este libro no pudo comprobar**

Ninguno de los programas se ha ejecutado todavía en una Pico 2 W real con el DRV8833 y los sensores. Las pruebas H01 a H12 de esta tabla son la lista de trabajo del prototipo. Hasta completarlas, todo valor marcado como estimación o por medir debe tomarse como punto de partida.
