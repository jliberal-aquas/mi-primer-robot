# Recortes por croma verde; diagramas técnicos a mano

Gemini no entrega PNG con fondo transparente. Los recortes de Tón se piden sobre croma verde (#00FF00) y los recorta la CLI `tormenta-arte`. Por eso el personaje y los objetos generados no llevan verde, y la placa Pico, que es verde, nunca se genera con un modelo: se dibuja en SVG, igual que todo cableado, pinout y molde.

## Consequences

El valor `croma.color` de `proveedores.json` debe cambiarse de magenta a `#00FF00` antes de generar. La luz de la antena de Tón es amarilla, no verde.
