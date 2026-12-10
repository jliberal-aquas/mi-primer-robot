# Mi primer robot

Libro de Silicon Saint para construir, desde los 12 años, un robot de cartón que siente, decide y actúa. Edición de prueba: los programas aún no se han ejecutado en un robot armado.

- `parte*/cap/` — manuscritos de cada misión; `parte*/diagramas/` — figuras SVG.
- `moldes/` — molde imprimible del chasis en Carta y A4 (borrador con medidas estimadas).
- `codigo/` — el programa de cada misión.
- `arte/` — bocetos, arte provisional y arte generado.
- `docs/adr/`, `GLOSSARY.md` — decisiones y vocabulario del proyecto.

## Componer el PDF

    python3 herramientas/dibujar.py . && python3 herramientas/dibujar2.py . && python3 herramientas/dibujar3.py .
    python3 herramientas/componer.py <carpeta scripts de la skill Head First> libro.yaml

## Estado

- Partes 1 y 2 (misiones 1 a 7): escritas; el código solo pasó revisión de sintaxis.
- Partes 3 a 5 (misiones 8 a 20): borrador sin probar en un robot real. El molde usa medidas estimadas y los números de pin no se han cotejado con el diagrama oficial.
- `codigo/ton.py` se comprobó con una Pico simulada (lógica de motores, distancia y sensores de línea), no con una placa real.

El arte de `arte/gemini/` se generó con la CLI `imagen-lote` a partir de `arte/gemini/imagenes.json`.

## Licencias

Texto, figuras, moldes y arte: CC BY-NC-SA 4.0. Código: MIT. Detalle en `LICENSE.md`.
