# Mi primer robot (libro)

Libro Head First digital de Silicon Saint que lleva a un lector de 12 años (10–11 con un adulto) de cero a un robot de cartón que se mueve, esquiva y sigue una línea.

## Language

### Producto

**Libro**:
El PDF único maquetado con la skill Head First digital. No nombra tiendas ni precios.
_Avoid_: guía, manual, curso

**Misión**:
Un capítulo del libro; termina con algo que el robot hace y antes no hacía.
_Avoid_: capítulo, lección, clase

**Lista de piezas**:
La lista de lo que hay que conseguir, dentro del libro, sin precios ni tiendas ("búscalo en tu tienda de electrónica local").
_Avoid_: lista de compras con precios, presupuesto

**Análisis de tiendas**:
Documento Markdown aparte, solo para el editor, con precios y tiendas de Chile. Nunca entra al libro.

**Repositorio de moldes**:
Repositorio de GitHub con los moldes imprimibles y el código de cada misión.

**Edición de prueba**:
Estado del libro hasta que una persona arme el robot físico siguiendo el borrador.

### Robot

**Robot**:
Un solo carrito de dos ruedas motrices y un apoyo, que crece en tres etapas: se mueve, esquiva, sigue una línea.
_Avoid_: carro, auto, vehículo

**Tón**:
Cartón-1, el robot del libro y a la vez su personaje guía: aparece en los globos de pregunta y en los recortes.
_Avoid_: mascota, TIZA

**Cerebro**:
La placa de referencia Raspberry Pi Pico 2 W con pines ya soldados, programada en MicroPython.
_Avoid_: Arduino, computador, chip

**Molde**:
Plantilla imprimible a escala real para recortar el chasis de cartón.
_Avoid_: plantilla, patrón, plano

**Aprender**:
Que el robot ajuste su comportamiento con lo que mide (sentir, decidir, actuar). No es inteligencia artificial.
_Avoid_: IA, entrenar, machine learning

### Arte

**Diagrama**:
Figura técnica en SVG dibujada a mano por el autor (cableado, pines, moldes). Nunca generada por un modelo de imágenes.

**Recorte**:
Ilustración generada con Gemini sobre croma verde y recortada a PNG transparente, que la maqueta coloca dentro de las misiones.
_Avoid_: sticker, render

**Arte provisional**:
Dibujo SVG de Tón hecho por el autor que ocupa el lugar de la portada y las láminas hasta que exista el arte de Gemini.

### Seguridad y control

**Armar**:
Poner los motores en cero, despertar el controlador y esperar la cuenta regresiva antes de que Tón pueda moverse.
_Avoid_: encender, activar

**Sin medida**:
Estado en que el sensor no entregó un valor válido. Tón se detiene; nunca lo interpreta como «camino libre».
_Avoid_: nada cerca, vacío

**Consigna**:
El porcentaje de potencia que el programa pide a un motor. No es la velocidad medida.
_Avoid_: velocidad (cuando se habla del número del programa)

**Mascota**:
Tón ilustrado, con caja, brazos y antena. No es el prototipo: el robot que se construye es una placa de cartón con ruedas.

**Lanzador**:
`main.py` de dos líneas que solo importa `programa.py`; no autoriza movimiento: eso lo hace el botón de armado.
_Avoid_: arranque automático

**Botón de armado**:
Pulsador en GP15 que autoriza el movimiento: `ton.armar()` no despierta al controlador hasta que se mantiene apretado 0,5 s.
_Avoid_: botón de inicio, BOOTSEL

**Marca de enseñanza**:
Comentario `<!-- enseña: … -->` que fija el único lugar donde el libro enseña un concepto; nada puede usarlo antes.
_Avoid_: prerrequisito implícito

**Choque (en figuras)**:
Texto o pieza de un SVG que toca o queda sin aire respecto de otro elemento; lo detecta `herramientas/revisar_svg.py`.
_Avoid_: solape, colisión
