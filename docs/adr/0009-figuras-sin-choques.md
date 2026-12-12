# Ninguna figura se publica con textos o piezas que choquen

Status: vigente; las distancias mínimas las fija ahora ADR 0013 (medidas a tamaño final en la página).

Pedido del editor (12-12-2026) y QA-121: en los SVG nada puede tocarse; todo debe tener aire. Decisión: `herramientas/revisar_svg.py` mide cada texto con métricas equivalentes a Helvetica/Courier y exige al menos 4 px entre un texto y cualquier trazo, borde o círculo, 8 px entre dos textos, y que nada se salga de la figura; se ejecuta antes de componer y debe dar 0 choques. Las figuras con muchas partes usan números en círculos y una leyenda, en vez de flechas que crucen el dibujo.

## Consequences

El revisor no ve los choques entre dos formas (una pieza sobre otra) ni dentro de las imágenes PNG; esos se revisan a ojo en hojas de contacto. Las superposiciones que representan profundidad real (la rueda por fuera del chasis en la vista lateral) se rotulan como tales.
