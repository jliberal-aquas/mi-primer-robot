# Hardware de referencia fijo para la edición corregida

El informe de QA (QA-017, 018, 036, 091, 101) pidió piezas concretas en vez de genéricas. Decisión del editor, 12-12-2026: placa Raspberry Pi Pico 2 W con pines; controlador DRV8833 con pines soldados y su pin de sueño cableado a GP14; sensor de distancia de 3,3 V (RCWL-1601 o HC-SR04P); tres sensores de línea TCRT5000 a 3,3 V; portapilas de 3 AA con interruptor.

## Consequences

El HC-SR04 de 5 V sale del libro. El cableado pasa a 16 conexiones numeradas una por una. El código de línea usa tres entradas (GP16, GP17, GP18). La Pico 2 W controla su LED a través del chip inalámbrico, así que el LED no admite PWM.
