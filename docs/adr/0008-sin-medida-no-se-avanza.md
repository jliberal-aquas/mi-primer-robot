# Sin medida válida, Tón no avanza

QA-094 (prueba T02) y QA-104 (prueba T03): el programa avanzaba cuando el sensor no devolvía eco y aceleraba cuando perdía la línea. Política conservadora en todo el libro: `ton.distancia()` responde `None` ante −1, −2 o fuera de rango (2–400 cm); esquivar es una máquina de cuatro estados (MEDIR, AVANZAR, MANIOBRA, SIN_MEDIDA) que frena sin medida, reintenta cinco veces y se detiene avisando con el LED; seguir línea usa tres sensores, distingue 0 1 0 (centrado) de 0 0 0 (perdida), busca hacia el último lado durante 800 ms como máximo y se detiene; la meta exige 1 1 1 tres lecturas seguidas; la consigna adaptable vuelve al mínimo al perderse y cambia por segundo, no por vuelta.

## Consequences

`herramientas/probar_ton.py` comprueba estas políticas con dobles de la Pico (T01–T08). No reemplaza la prueba en el robot.
