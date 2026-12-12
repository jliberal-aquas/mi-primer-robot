#!/bin/sh
# Regenera todas las figuras, las pasa a la versión de publicación y las revisa a tamaño final.
# Los títulos que publicar_svg.py quita de adentro de las figuras se listan por la salida de errores.
cd "$(dirname "$0")/.."
for n in "" 2 3 4 5 6 7 8 9 10; do python3 herramientas/dibujar$n.py . >/dev/null || exit 1; done
python3 herramientas/publicar_svg.py . > /tmp/publicar_svg.log || exit 1
grep "título quitado" /tmp/publicar_svg.log >&2
python3 herramientas/revisar_svg.py . "$@"
