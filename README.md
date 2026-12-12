# Mi primer robot

Libro de Silicon Saint para construir, desde los 12 años, un robot de cartón que siente, decide y actúa. Edición de prueba: los programas aún no se han ejecutado en un robot armado.

- `parte*/cap/` — manuscritos de cada misión; `parte*/diagramas/` — figuras SVG.
- `moldes/` — molde imprimible del chasis en Carta y A4 (borrador con medidas estimadas).
- `codigo/` — el programa de cada misión.
- `arte/` — bocetos, arte provisional y arte generado.
- `docs/adr/`, `GLOSSARY.md` — decisiones y vocabulario del proyecto.

## Componer el PDF

La maqueta sigue el perfil **Silicon Saint Techbook Digital 1.0** (ADR 0013). Necesita las fuentes Michroma, Inter y Source Code Pro en `~/.cache/ss-fuentes/` (no se versionan ni se distribuyen; `herramientas/techbook.py` se detiene si faltan).

    herramientas/figuras.sh                        # dibuja, publica (paleta, Inter, 8 pt, sin títulos adentro) y revisa: 0 choques
    python3 herramientas/extraer_codigo.py .       # copia los programas a codigo/
    python3 herramientas/revisar_prerrequisitos.py .  # nada se usa antes de enseñarse (ADR 0010)
    python3 herramientas/probar_ton.py .           # pruebas con una Pico simulada
    python3 herramientas/componer.py <carpeta scripts de la skill Head First> libro.yaml
    python3 herramientas/revisar_pagina.py 'salida/Mi primer robot.pdf'        # textos que tocan filetes o se montan
    python3 herramientas/revisar_codigo_pdf.py . 'salida/Mi primer robot.pdf'   # ninguna línea de código cortada

## Hardware de referencia

Raspberry Pi Pico 2 W con pines · plaquita DRV8833 con SLP en bajo por defecto (como Adafruit #3297; no Pololu #2130 sin modificar), SLP a GP14 · pulsador de armado en GP15 (pin 20) a tierra · sensor de distancia de 3,3 V (RCWL-1601 o HC-SR04P) · 3 sensores de línea TCRT5000 con LM393, 15 mm entre centros (GP16, GP17, GP18) · portapilas de 3 AA con interruptor. Ver `docs/adr/0005` a `0012`.

## Estado

- Las 20 misiones explican los fundamentos de lo que se hace: mecánica, electricidad, electrónica y programación.
- Partes 1 y 2 (misiones 1 a 7): se pueden seguir con solo la Pico y un cable. La Parte II es un curso de Python desde cero, controlado por `revisar_prerrequisitos.py`. El código pasó revisión de sintaxis; no se ejecutó en una placa.
- Partes 3 a 5 (misiones 8 a 20): borrador sin probar en un robot real. El molde usa medidas estimadas; la numeración de pines sigue el diagrama oficial de la Pico 2 W y se revisará en el prototipo (pruebas H01–H11 de la bitácora).
- `codigo/` se extrae de los capítulos y se prueba con una Pico simulada (`herramientas/probar_ton.py`, pruebas T01–T14, con fallas inyectadas: botón de armado, apagado, cambio de sentido, sin medida, fallos seguidos, línea perdida, meta, aviso, lanzador y todos los programas), no con una placa real.
- Las figuras pasan `herramientas/revisar_svg.py` con 0 choques medidos a su tamaño final en la página (rótulos de 8 pt o más, 5 pt de aire, 6 pt de margen dentro de su caja).
- La edición 1.3 atiende el informe de QA adversarial v1.2; el estado de cada hallazgo (ABIERTO, REPARADO-PENDIENTE o VALIDADO) está en el registro de QA entregado al editor. Siguen abiertos los que exigen un prototipo armado.

El arte de `arte/gemini/` se generó con la CLI `imagen-lote` a partir de `arte/gemini/imagenes.json`.

## Licencias

Texto, figuras, moldes y arte: CC BY-NC-SA 4.0. Código: MIT. Detalle en `LICENSE.md`.
