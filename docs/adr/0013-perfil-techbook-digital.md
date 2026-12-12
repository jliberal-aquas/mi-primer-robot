# La maqueta y las figuras siguen el perfil Techbook Digital 1.0

El editor entregó la especificación de maquetación Silicon Saint Techbook Digital 1.0 (12-12-2026) tras ver índices desalineados, tablas desordenadas y líneas que chocaban. Decidimos aplicarla desde el proyecto, sin tocar la skill de maqueta: `herramientas/techbook.py` y `herramientas/estilo/techbook.css` reemplazan la portada, los bloques de código (cabecera con archivo y lenguaje, números de línea continuos con `codigo/`, «Salida» para la consola), los mini índices (grilla de dos columnas con folio alineado a la derecha), las tablas de la bitácora (columnas de ancho fijo) y el glosario (una columna).

## Consequences

- Las fuentes (Michroma, Inter, Source Code Pro) viven en `~/.cache/ss-fuentes/` y no se versionan ni se entregan; la composición se detiene (SS-02) si faltan, y también si el isotipo no coincide con su huella SHA-256 (SS-01).
- Toda figura se coloca a 498 pt de ancho, así que `revisar_svg.py` mide a esa escala: rótulos de al menos 8 pt efectivos, 5 pt entre un rótulo y cualquier otra cosa, 6 pt de margen dentro de su propia caja y 3 pt entre renglones de un mismo rótulo. `publicar_svg.py` cambia Helvetica/Courier por Inter/Source Code Pro, lleva los colores a la paleta y quita el título largo de adentro de la figura (lo dice la leyenda).
- Excepción de color: los colores que significan algo físico o funcional se conservan (cartón, motor amarillo, cables rojo y negro, verde «bien» y rojo «mal», colores de pines). Cambiarlos haría que el dibujo no se parezca a la pieza real.
- `revisar_pagina.py` revisa el PDF: ningún texto toca un filete largo ni se monta sobre otro texto.
