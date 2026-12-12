#!/usr/bin/env python3
"""Compone el libro con la maqueta Head First sin modificar la skill.

Además de lo que hace libro.py:
- pone a Tón en los globos de pregunta, con una pose distinta cada vez (orden fijo dentro de cada misión);
- limita las glosas de términos con varios sentidos a las misiones donde se enseñan (QA-083);
- impide que un bloque de código anotado se parta entre páginas si cabe entero en una (QA-047, QA-117);
- compone el índice analítico a dos columnas (QA-120);
- renumera la tabla de contenidos hasta que todas las anclas caigan donde se dice, y escribe el PDF
  con la última composición, no con la anterior (QA-120).

Uso: python3 herramientas/componer.py <carpeta scripts de la skill> libro.yaml [parte-capítulo …]"""
import re, sys
from multiprocessing import Pool
from pathlib import Path

scripts, resto = Path(sys.argv[1]).resolve(), sys.argv[2:]
sys.path.insert(0, str(scripts))
import maqueta
import libro as L

ARTE = Path(resto[0]).resolve().parent / 'arte' / 'gemini'
POSES = [p for p in ('saluda', 'explica', 'piensa', 'duda', 'investiga', 'programa', 'mide', 'construye') if (ARTE / f'globo-{p}.png').exists()]

# término del glosario -> misiones donde su sentido es el del glosario
POLISEMIA = {'método': {5}, 'estado': {7, 17}, 'serie': {4}, 'escala': {8}, 'índice': {7}, 'tierra': {10},
             'eco': {16}, 'protocolo': {4}, 'objeto': {5}, 'módulo': {5, 7, 12}, 'consigna': {12},
             'lista': {7}, 'argumento': {4, 5}, 'expresión': {4}, 'comparación': {5}, 'alcance': {7}, 'pliegue': {8},
             'flauta': {8}, 'excepción': {7}, 'amplitud': {16}, 'sesgo': {16}, 'dispersión': {16}, 'constructor': {5},
             'atributo': {5}, 'algoritmo': {4}, 'bit': {4}, 'rigidez': {8},
             'frecuencia': {14, 16}, 'resistencia': {2}, 'par': {3}, 'tracción': {9}, 'umbral': {18}, 'armar': {12}, 'conductor': {2}}
ALTO_MAX_SERIE = 560.0   # pt: un bloque anotado más bajo que esto no se parte entre páginas
CSS_EXTRA = '<style>.tres-col{{column-count:2;column-gap:18pt}}</style>'   # CAB pasa por str.format


class TonQueCambia(str):
    """Se comporta como el dibujo del personaje, pero entrega una pose distinta cada vez que la maqueta lo inserta."""
    n = 0

    def __format__(self, spec):
        pose = POSES[TonQueCambia.n % len(POSES)]; TonQueCambia.n += 1
        return f'<img src="{(ARTE / f"globo-{pose}.png").as_uri()}" alt="" style="width:66pt;height:66pt"/>'


def series_enteras(html):
    """Marca como indivisible cada bloque de código anotado que cabe en una página."""
    from bs4 import BeautifulSoup
    s = BeautifulSoup(html, 'html.parser')
    cambios = 0
    for serie in s.select('div.cod-serie'):
        alto = 0.0
        for pieza in serie.select(':scope > div.cod-pieza'):
            caja = pieza.select_one(':scope > div.cod-anotado') or pieza.select_one(':scope > pre')
            m = re.search(r'height:([\d.]+)pt', (caja.get('style') or '') if caja else '')
            alto += float(m.group(1)) if m else 0.0
        if 0 < alto < ALTO_MAX_SERIE:
            serie['class'] = serie.get('class', []) + ['entero']; cambios += 1
    return str(s) if cambios else html


construir_original = maqueta.construir


def construir(*a, **k):
    TonQueCambia.n = 0              # cada misión empieza con la misma pose: el resultado no depende del orden de los procesos
    todos = maqueta.GLOS
    maqueta.GLOS = {t: d for t, d in todos.items() if re.sub(r'\s*\([^)]*\)$', '', t) not in POLISEMIA
                    or maqueta.NUM in POLISEMIA[re.sub(r'\s*\([^)]*\)$', '', t)]}
    try:
        c = construir_original(*a, **k)
    finally:
        maqueta.GLOS = todos
    c['html'] = techbook.retocar_capitulo(series_enteras(c['html']))
    # el índice de la misión lista lo que se enseña; los ejercicios «Tu turno» van en el cuerpo, no en el índice
    c['html'] = re.sub(r'<li><a href="#[^"]+"><span>Tu turno:[^<]*</span></a></li>', '', c['html'])
    return c


if POSES:
    maqueta.TIZA = TonQueCambia('')
maqueta.construir = construir
L.CAB = L.CAB.replace('</head>', CSS_EXTRA + '</head>')
sys.path.insert(0, str(Path(__file__).resolve().parent))
import techbook
techbook.instalar(maqueta, L, Path(resto[0]).resolve().parent / 'salida')

if __name__ == '__main__':
    from weasyprint import HTML
    esc = L.esc
    ruta = resto[0]; L.cargar(ruta); L.preparar_motor()
    tareas = [(ruta, i, n) for i, p in enumerate(L.CFG['partes'], 1) for n in p['capitulos']]
    if len(resto) > 1: tareas = [(ruta, *(int(x) for x in a.split('-'))) for a in resto[1:]]
    with Pool(L.CFG.get('procesos', 2)) as pool: caps = pool.map(L.capitulo, tareas, chunksize=1)
    if len(resto) > 1: sys.exit()
    OUT, CFG = L.OUT, L.CFG
    titulo = ' '.join(CFG['titulo']); cab = L.CAB.format(t=esc(titulo)) + f'<style>@page prelim{{@bottom-right{{content:"{titulo}"}}}}</style>'
    pre, fin = L.preliminares(caps), L.finales(caps)
    n_pre = len(HTML(string=cab + pre + '</body></html>', base_url=str(OUT) + '/').render().pages)
    cuerpo, pag, k = '', {}, n_pre
    for i, parte in enumerate(CFG['partes'], 1):
        cuerpo += L.lamina(i); pag[f'parte{i}'] = k
        if parte.get('lamina'): k += 1
        for c in caps:
            if c['parte'] != i: continue
            cuerpo += c['html']
            for a, p in c['anclas'].items(): pag[a] = k + p
            k += c['paginas']
    if fin:
        for kk, p in enumerate(HTML(string=cab + fin + '</body></html>', base_url=str(OUT) + '/').render().pages):
            for a in p.anchors: pag.setdefault(a, k + kk)      # una sección de varias páginas empieza en la primera
    src = L.numerar(cab + pre + cuerpo + fin + '</body></html>', pag, n_pre)
    for vuelta in range(6):        # se renumera hasta que ninguna ancla quede desplazada; el PDF sale de la última composición
        doc = HTML(string=src, base_url=str(OUT) + '/').render()
        real = {}
        for kk, p in enumerate(doc.pages):
            for a in p.anchors: real.setdefault(a, kk)
        difs = [a for a in pag if a in real and real[a] != pag[a]]
        print(f'composición {vuelta + 1}: {len(doc.pages)} páginas; anclas desplazadas: {len(difs)}', flush=True)
        if not difs: break
        pag = real; src = L.numerar(src, pag, n_pre)
    else:
        print('AVISO: quedaron anclas desplazadas después de 6 composiciones', flush=True)
    (OUT / 'libro.html').write_text(src, encoding='utf-8')
    # cajas de las figuras en cada página (pt), para el control de página: el interior de una figura lo controla revisar_svg.py
    import json
    cajas = []
    for kk, p in enumerate(doc.pages):
        def bajar(caja):
            for h in getattr(caja, 'children', []) or []:
                if getattr(h, 'element_tag', '') in ('figure', 'img'):
                    x, y = h.border_box_x(), h.border_box_y()
                    cajas.append([kk + 1, x * .75, y * .75, (x + h.border_width()) * .75, (y + h.border_height()) * .75])
                else:
                    bajar(h)
        bajar(p._page_box)
    (OUT / 'figuras.json').write_text(json.dumps(cajas))
    destino = OUT / CFG.get('nombre_pdf', 'libro.pdf'); doc.write_pdf(str(destino))
    malas = [(c['parte'], c['num'], kk + 1, h) for c in caps for kk, h in enumerate(c['huecos'][:-1]) if h > maqueta.TOPE]
    print(f'{destino} · {len(doc.pages)} páginas · peor hueco interior {max(h for c in caps for h in c["huecos"][:-1]):.1%} · páginas sobre el tope: {malas}')
