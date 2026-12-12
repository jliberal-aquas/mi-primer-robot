# Tres pilas AA, nunca cuatro

Supersedes la regla de pilas del ADR 0002. La documentación de la serie Pico da para VSYS «2 V to 5 V»; cuatro NiMH recién cargadas llegan a unos 5,6 V y cuatro alcalinas nuevas a unos 6,4 V. Con tres AA (alcalinas nuevas hasta unos 4,8 V; NiMH cargadas hasta unos 4,2 V) y el diodo Schottky, VSYS queda dentro del rango con margen. El DRV8833 funciona desde 2,7 V.

## Consequences

El portapilas pasa a ser de 3 AA con interruptor, obligatorio. Los motores reciben menos tensión y van más lentos que con cuatro pilas. Valores de pila recién cargada son típicos, no medidos en el prototipo.
