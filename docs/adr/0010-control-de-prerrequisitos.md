# Control de prerrequisitos: nada se usa antes de enseñarse

La QA v1.2 encontró que el libro usaba Python (tuplas, `try/finally`, argumentos con nombre, `%`, `break`, `None`) y términos técnicos antes de enseñarlos, y que la Parte II no era un curso de programación. Decidimos que cada concepto tiene **un** lugar de enseñanza, marcado en el Markdown con `<!-- enseña: concepto | practica: Título del ejercicio -->`, y que `herramientas/revisar_prerrequisitos.py` bloquea la edición si un bloque de código (analizado con `ast`) o un término técnico de la prosa aparece en una misión anterior a su marca, o si la marca no tiene su ejercicio y su respuesta después.

## Consequences

- La Parte II (M4–M7) es un curso de Python desde cero: algoritmo, valores, variables, tipos, módulos, objetos, decisiones, repeticiones, funciones, colecciones, `None`, excepciones, tiempo, estados y módulos propios, cada uno con ejemplo, ejercicio y respuesta.
- Las misiones de hardware ya no traen «piezas nuevas de Python»: remiten a la sección de la Misión 7. Solo enseñan conceptos de su dominio (PWM, pull-up, microsegundos, `time_pulse_us`, umbral), con su propio ejercicio.
- Agregar una construcción de Python nueva a un programa exige agregar su detección en `CONCEPTOS` y su marca de enseñanza; el control falla hasta hacerlo.
- La entrada de cada misión, los recuadros de objetivo y los títulos pueden nombrar lo que se va a aprender sin contar como uso.
