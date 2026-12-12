# Mi primer robot

Libro de Silicon Saint para construir, desde los 12 años, un robot de cartón que siente, decide y actúa. Edición de prueba: los programas aún no se han ejecutado en un robot armado.

- `parte*/cap/` — manuscritos de cada misión; `parte*/diagramas/` — figuras SVG.
- `moldes/` — molde imprimible del chasis en Carta y A4 (borrador con medidas estimadas).
- `codigo/` — el programa de cada misión.
- `arte/` — bocetos, arte provisional y arte generado.
- `docs/adr/`, `GLOSSARY.md` — decisiones y vocabulario del proyecto.

## Componer el PDF

    for n in '' 2 3 4 5 6 7 8 9 10; do python3 herramientas/dibujar$n.py .; done
    python3 herramientas/revisar_svg.py .          # debe dar 0 choques
    python3 herramientas/extraer_codigo.py .       # copia los programas a codigo/
    python3 herramientas/probar_ton.py .           # pruebas con una Pico simulada
    python3 herramientas/componer.py <carpeta scripts de la skill Head First> libro.yaml

## Hardware de referencia

Raspberry Pi Pico 2 W con pines · controlador DRV8833 (SLP a GP14) · sensor de distancia de 3,3 V (RCWL-1601 o HC-SR04P) · 3 sensores de línea TCRT5000 (GP16, GP17, GP18) · portapilas de 3 AA con interruptor. Ver `docs/adr/0005` a `0009`.

## Estado

- Las 20 misiones explican los fundamentos de lo que se hace: mecánica, electricidad, electrónica y programación.
- Partes 1 y 2 (misiones 1 a 7): se pueden seguir con solo la Pico y un cable. El código pasó revisión de sintaxis; no se ejecutó en una placa.
- Partes 3 a 5 (misiones 8 a 20): borrador sin probar en un robot real. El molde usa medidas estimadas; la numeración de pines sigue el diagrama oficial de la Pico 2 W y se revisará en el prototipo (pruebas H01–H11 de la bitácora).
- `codigo/` se extrae de los capítulos y se prueba con una Pico simulada (`herramientas/probar_ton.py`, pruebas T01–T08: cambio de sentido, sin medida, línea perdida, arranque, lanzador, meta, distancia), no con una placa real.
- Las figuras pasan `herramientas/revisar_svg.py` con 0 choques.
- La edición corregida atiende el informe de QA del 12-12-2026; el estado de cada hallazgo está en el registro de QA entregado al editor.

El arte de `arte/gemini/` se generó con la CLI `imagen-lote` a partir de `arte/gemini/imagenes.json`.

## Licencias

Texto, figuras, moldes y arte: CC BY-NC-SA 4.0. Código: MIT. Detalle en `LICENSE.md`.
