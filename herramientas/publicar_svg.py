#!/usr/bin/env python3
"""Pasa las figuras a la versión de publicación del perfil Techbook Digital (§6.3):
- tipografía oficial: Inter para rótulos, Source Code Pro para código (antes Helvetica/Courier);
- paleta de figuras claras: tinta #1C1830, rellenos #E6E3EE, acento #7A4DFF, secundario #686478;
- rótulos de al menos 8 pt efectivos a su tamaño final en la página (la figura ocupa ANCHO_PT de ancho).
Los colores que representan algo físico o un significado (cartón, motor amarillo, cables rojo y negro, verde «bien»,
rojo «mal») se conservan: son la excepción funcional registrada en docs/adr/0013.
Uso: python3 herramientas/publicar_svg.py <carpeta del libro>"""
import re, subprocess, sys, tempfile
from pathlib import Path

ANCHO_PT = 498.0          # todas las figuras se colocan a ancho de caja (498 pt)
MIN_PT = 8.0
PALETA = {'#6B33E6': '#7A4DFF', '#2B1570': '#4B2FA6', '#ECE6F7': '#E6E3EE', '#1A1A1A': '#1C1830', '#555555': '#686478',
          '#0B0714': '#090612', '#D7C4FF': '#D7C4FF', '#9A9CA8': '#8E88A3'}
FAM = {'Helvetica, Arial, sans-serif': 'Inter, sans-serif', 'Courier, monospace': 'Source Code Pro, monospace'}


TITULO = re.compile(r'<text x="450" y="(?:[12]\d|3\d|4[0-4])(?:\.\d+)?" font-size="1[678](?:\.\d+)?" fill="#(?:2B1570|4B2FA6)" font-weight="bold" text-anchor="middle"[^>]*>([^<]*)</text>')


def primera_fila(svg_txt):
    """Primera fila con tinta (no blanca) del dibujo rasterizado a 900 px de ancho."""
    from PIL import Image
    with tempfile.TemporaryDirectory() as d:
        a, b = Path(d) / 'f.svg', Path(d) / 'f.png'
        a.write_text(svg_txt, encoding='utf-8')
        subprocess.run(['rsvg-convert', '-w', '900', str(a), '-o', str(b)], check=True)
        im = Image.open(b).convert('L')
        w, h = im.size; px = im.load()
        for y in range(h):
            if any(px[x, y] < 245 for x in range(0, w, 2)):
                return y
    return 0


def sin_titulo(s, ruta):
    """§6.3: la figura no lleva título largo adentro; lo dice su leyenda (figcaption). Se quita y se recorta el aire de arriba."""
    m = TITULO.search(s)
    if not m:
        return s
    # Si hay otro rótulo igual en x=450 con el mismo estilo, es el nombre de un panel, no un título: se deja.
    if len(re.findall(r'<text x="450" y="[\d.]+" font-size="1[678](?:\.\d+)?" fill="#(?:2B1570|4B2FA6)" font-weight="bold" text-anchor="middle"[^>]*>[^<]{15,}<', s)) > 1:
        return s
    s = s[:m.start()] + s[m.end():]
    vb = re.search(r'viewBox="([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+)"', s)
    x0, y0, w, h = (float(v) for v in vb.groups())
    escala = 900 / w
    arriba = y0 + primera_fila(s) / escala - 12
    if arriba > y0 + 4:
        nh = h - (arriba - y0)
        s = s.replace(vb.group(0), f'viewBox="{x0:g} {arriba:.1f} {w:g} {nh:.1f}"', 1)
        s = re.sub(r'(<svg[^>]*?) height="[\d.]+"', lambda k: f'{k.group(1)} height="{nh:.1f}"', s, count=1)
        s = re.sub(r'<rect (?:y="[\d.]+" )?width="([\d.]+)" height="[\d.]+" fill="#FFFFFF"/>', lambda k: f'<rect y="{arriba:.1f}" width="{k.group(1)}" height="{nh:.1f}" fill="#FFFFFF"/>', s, count=1)
    QUITADOS.append((ruta, m.group(1)))
    return s


QUITADOS = []


def publicar(ruta):
    s = ruta.read_text(encoding='utf-8')
    s = sin_titulo(s, ruta)
    vb = re.search(r'viewBox="([\d.\s-]+)"', s)
    w = float(vb.group(1).split()[2]) if vb else 900.0
    minimo = MIN_PT * w / ANCHO_PT
    for a, b in FAM.items():
        s = s.replace(a, b)
    for a, b in PALETA.items():
        s = re.sub(re.escape(a), b, s, flags=re.I)
    s = re.sub(r'font-size="([\d.]+)"', lambda m: f'font-size="{max(float(m.group(1)), round(minimo, 1))}"' if float(m.group(1)) < minimo else m.group(0), s)
    ruta.write_text(s, encoding='utf-8')


if __name__ == '__main__':
    raiz = Path(sys.argv[1])
    n = 0
    for f in sorted(raiz.glob('parte*/diagramas/*.svg')):
        publicar(f); n += 1
    print(n, 'figuras publicadas')
    for r, t in QUITADOS:
        print(f'  título quitado: {r.relative_to(raiz)} · «{t}»')
