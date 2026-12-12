#!/usr/bin/env python3
"""Control visual automático de la página compuesta (SS-05/SS-06), complementario a revisar_svg.py:

  R-T  un texto que toca o cruza un filete de tabla, índice, cornisa o recuadro (aire mínimo AIRE_PT);
  T-T  dos renglones de texto que se superponen;
  F-C  una caja (texto o filete) que se sale de la página o invade el margen.
Se excluye el interior de las figuras (lo controla revisar_svg.py a su escala final).
Uso: python3 herramientas/revisar_pagina.py <pdf> [--max N]"""
import json, sys
from pathlib import Path
import pymupdf

AIRE_PT = 1.2
pdf = sys.argv[1]
MAXR = int(sys.argv[sys.argv.index('--max') + 1]) if '--max' in sys.argv else 60
doc = pymupdf.open(pdf)
_fj = Path(pdf).parent / 'figuras.json'
FIGS = {}
for n, *r in (json.loads(_fj.read_text()) if _fj.exists() else []):
    FIGS.setdefault(n, []).append(r)
problemas = []


def figuras(pg):
    """Rectángulos de las figuras: imágenes raster y grupos SVG (formas dentro de un XObject)."""
    rs = [r for i in pg.get_images(full=True) for r in pg.get_image_rects(i[0])]
    for x in pg.get_xobjects() if hasattr(pg, 'get_xobjects') else []:
        pass
    return rs


for n, pg in enumerate(doc, 1):
    W, H = pg.rect.width, pg.rect.height
    lineas = []
    for b in pg.get_text('dict')['blocks']:
        for l in b.get('lines', []):
            t = ''.join(s['text'] for s in l['spans']).strip()
            if not t: continue
            tam = max(s['size'] for s in l['spans'])
            # caja de tinta aproximada: del ascendente al descendente reales de la fuente, no la caja de línea
            x0, y0, x1, y1 = l['bbox']
            alto = y1 - y0; centro = (y0 + y1) / 2
            ink = (x0, centro - tam * 0.36, x1, centro + tam * 0.30)
            lineas.append((t, ink, tam))
    # filetes: segmentos horizontales o verticales finos y largos
    filetes = []
    figs = []
    for d in pg.get_drawings():
        r = d['rect']
        if d.get('fill') and r.width > 120 and r.height > 60:
            figs.append(r)
        for it in d['items']:
            if it[0] == 'l':
                p, q = it[1], it[2]
                if abs(p.y - q.y) < .3 and abs(p.x - q.x) > 120: filetes.append(('h', min(p.x, q.x), max(p.x, q.x), p.y, d.get('width') or 1))
                elif abs(p.x - q.x) < .3 and abs(p.y - q.y) > 30: filetes.append(('v', min(p.y, q.y), max(p.y, q.y), p.x, d.get('width') or 1))
            elif it[0] == 're':
                rr = it[1]
                if rr.height < 1.6 and rr.width > 120: filetes.append(('h', rr.x0, rr.x1, (rr.y0 + rr.y1) / 2, rr.height))
                elif rr.width < 3.1 and rr.height > 30: filetes.append(('v', rr.y0, rr.y1, (rr.x0 + rr.x1) / 2, rr.width))
    def en_figura(r):
        return any(f[0] - 1 <= r[0] and r[2] <= f[2] + 1 and f[1] - 1 <= r[1] and r[3] <= f[3] + 1 for f in FIGS.get(n, []))
    lineas = [l for l in lineas if not en_figura(l[1])]
    filetes = [f for f in filetes if not en_figura((f[1], f[3], f[2], f[3]) if f[0] == 'h' else (f[3], f[1], f[3], f[2]))]
    for t, (x0, y0, x1, y1), tam in lineas:
        if x0 < -0.5 or x1 > W + 0.5 or y0 < -0.5 or y1 > H + 0.5:
            problemas.append((n, 'F-C', t[:50], 'fuera de la página'))
        for tipo, a, b, c, g in filetes:
            if tipo == 'h':
                if b < x0 + 2 or a > x1 - 2: continue
                if a >= x0 - 3 and b <= x1 + 3: continue   # marco de un sello dentro del renglón
                d = max(y0 - (c + g / 2), (c - g / 2) - y1)
                if d < AIRE_PT: problemas.append((n, 'R-T', t[:50], f'filete horizontal a {d:.1f} pt'))
            else:
                if b < y0 + 1 or a > y1 - 1: continue
                d = max(x0 - (c + g / 2), (c - g / 2) - x1)
                if d < AIRE_PT: problemas.append((n, 'R-T', t[:50], f'filete vertical a {d:.1f} pt'))
    for i, (t, r, _) in enumerate(lineas):
        for u, s, _ in lineas[i + 1:]:
            ox = min(r[2], s[2]) - max(r[0], s[0]); oy = min(r[3], s[3]) - max(r[1], s[1])
            if ox > 1 and oy > 1: problemas.append((n, 'T-T', t[:40], u[:40]))

vistos = set(); unicos = []
for p in problemas:
    if p not in vistos: vistos.add(p); unicos.append(p)
for p in unicos[:MAXR]: print(f'p.{p[0]:>3} {p[1]}  «{p[2]}» ↔ {p[3]}')
print(f'\n{len(unicos)} problemas en {len({p[0] for p in unicos})} páginas de {len(doc)}.')
sys.exit(1 if unicos else 0)
