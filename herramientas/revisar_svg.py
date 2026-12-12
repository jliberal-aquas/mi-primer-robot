#!/usr/bin/env python3
"""Revisa que en las figuras SVG nada choque: cada texto debe tener aire.

Mide a tamaño final (la figura a ANCHO_PT de ancho) con las reglas del perfil Techbook Digital §6.2:
5 pt entre un rótulo y cualquier otra cosa, 6 pt de un texto al borde de su propia caja, rótulos de 8 pt o más.
Los renglones apilados de un mismo rótulo pueden ir a interlineado normal (3 pt de luz entre tintas).
Busca, en cada SVG:
  T-T  dos textos que se tocan o quedan a menos de AIRE px;
  T-L  un texto atravesado por una línea, flecha, trazo o curva (o a menos de AIRE px de ella);
  T-B  un texto que cruza el borde de una caja, un círculo o un polígono (o queda pegado a él);
  T-F  un texto que se sale de la figura.
Mide los textos con las métricas de Liberation Sans/Mono, equivalentes a Helvetica/Courier y a TeX Gyre Heros/Cursor.
Uso: python3 herramientas/revisar_svg.py <carpeta del libro> [archivo.svg …]   → lista de choques; sale con 1 si hay alguno."""
import math, re, sys
import xml.etree.ElementTree as ET
from pathlib import Path
from PIL import ImageFont

# Perfil Techbook Digital §6.2: a tamaño final, 5 pt de aire mínimo y rótulos de 8 pt o más.
ANCHO_PT = 498.0                # ancho de colocación de las figuras en la página (caja útil)
AIRE_PT, MIN_PT = 5.0, 8.0
RENGLON_PT = 3.0               # renglones apilados de un mismo rótulo (interlineado): sin tocarse, con 3 pt de luz
PADDING_PT = 6.0               # texto dentro de su propia caja: 6 pt hasta el borde
AIRE = AIRE_TT = 9.0            # se recalculan por figura según su escala
_SS = Path.home() / '.cache' / 'ss-fuentes'
FUENTES = {('sans', False): '/usr/share/fonts/opentype/inter/Inter-Regular.otf',
           ('sans', True): '/usr/share/fonts/opentype/inter/Inter-Bold.otf',
           ('mono', False): str(_SS / 'SourceCodePro-400.ttf'),
           ('mono', True): str(_SS / 'SourceCodePro-600.ttf')}
_cache = {}
NS = '{http://www.w3.org/2000/svg}'


def fuente(tipo, negrita, tam):
    k = (tipo, negrita, round(tam * 4))
    if k not in _cache: _cache[k] = ImageFont.truetype(FUENTES[(tipo, negrita)], 400)
    return _cache[k]


def ancho_texto(s, tipo, negrita, tam):
    return fuente(tipo, negrita, tam).getlength(s) * tam / 400


# ---------------------------------------------------------------- transformaciones (traslado y escala; giro solo para textos)
def matriz(tr):
    M = (1, 0, 0, 1, 0, 0)
    for nombre, args in re.findall(r'(\w+)\s*\(([^)]*)\)', tr or ''):
        v = [float(x) for x in re.split(r'[\s,]+', args.strip()) if x]
        if nombre == 'translate': T = (1, 0, 0, 1, v[0], v[1] if len(v) > 1 else 0)
        elif nombre == 'scale': T = (v[0], 0, 0, v[1] if len(v) > 1 else v[0], 0, 0)
        elif nombre == 'rotate':
            a = math.radians(v[0]); c, s = math.cos(a), math.sin(a)
            cx, cy = (v[1], v[2]) if len(v) > 2 else (0, 0)
            T = (c, s, -s, c, cx - c * cx + s * cy, cy - s * cx - c * cy)
        elif nombre == 'matrix': T = tuple(v)
        else: continue
        M = mult(M, T)
    return M


def mult(A, B):
    a, b, c, d, e, f = A; g, h, i, j, k, l = B
    return (a * g + c * h, b * g + d * h, a * i + c * j, b * i + d * j, a * k + c * l + e, b * k + d * l + f)


def ap(M, x, y): return (M[0] * x + M[2] * y + M[4], M[1] * x + M[3] * y + M[5])


# ---------------------------------------------------------------- trazados
def puntos_path(d):
    toks = re.findall(r'[A-Za-z]|-?(?:\d+\.?\d*|\.\d+)(?:e-?\d+)?', d)
    i, cmd, x, y, x0, y0, polis, actual = 0, None, 0.0, 0.0, 0.0, 0.0, [], []
    def num():
        nonlocal i; i += 1; return float(toks[i - 1])
    while i < len(toks):
        if re.match(r'[A-Za-z]', toks[i]): cmd = toks[i]; i += 1
        if cmd is None: break
        rel = cmd.islower(); C = cmd.upper()
        if C == 'Z':
            actual.append((x0, y0)); x, y = x0, y0; polis.append(actual); actual = []; cmd = None; continue
        if C == 'M':
            nx, ny = num(), num()
            if rel: nx, ny = x + nx, y + ny
            if actual: polis.append(actual)
            actual = [(nx, ny)]; x, y, x0, y0 = nx, ny, nx, ny; cmd = 'l' if rel else 'L'; continue
        if C in 'LT':
            nx, ny = num(), num()
            if rel: nx, ny = x + nx, y + ny
            actual.append((nx, ny)); x, y = nx, ny
        elif C == 'H':
            nx = num(); x = x + nx if rel else nx; actual.append((x, y))
        elif C == 'V':
            ny = num(); y = y + ny if rel else ny; actual.append((x, y))
        elif C in 'CSQ':
            n = {'C': 3, 'S': 2, 'Q': 2}[C]
            p = [(num(), num()) for _ in range(n)]
            if rel: p = [(x + a, y + b) for a, b in p]
            ctrl = [(x, y)] + p if C != 'S' else [(x, y), p[0], p[0], p[1]]
            for k in range(1, 13):
                t = k / 12
                if len(ctrl) == 4:
                    (a0, b0), (a1, b1), (a2, b2), (a3, b3) = ctrl
                    px = (1 - t) ** 3 * a0 + 3 * (1 - t) ** 2 * t * a1 + 3 * (1 - t) * t * t * a2 + t ** 3 * a3
                    py = (1 - t) ** 3 * b0 + 3 * (1 - t) ** 2 * t * b1 + 3 * (1 - t) * t * t * b2 + t ** 3 * b3
                else:
                    (a0, b0), (a1, b1), (a2, b2) = ctrl
                    px = (1 - t) ** 2 * a0 + 2 * (1 - t) * t * a1 + t * t * a2
                    py = (1 - t) ** 2 * b0 + 2 * (1 - t) * t * b1 + t * t * b2
                actual.append((px, py))
            x, y = ctrl[-1]
        elif C == 'A':
            rx, ry, rot, gran, barrido, nx, ny = num(), num(), num(), num(), num(), num(), num()
            if rel: nx, ny = x + nx, y + ny
            actual.extend(arco(x, y, rx, ry, rot, gran, barrido, nx, ny)); x, y = nx, ny
        else:
            i += 1
    if actual: polis.append(actual)
    return polis


def arco(x1, y1, rx, ry, rot, gran, barrido, x2, y2):
    if rx == 0 or ry == 0: return [(x2, y2)]
    phi = math.radians(rot); c, s = math.cos(phi), math.sin(phi)
    dx, dy = (x1 - x2) / 2, (y1 - y2) / 2
    x1p, y1p = c * dx + s * dy, -s * dx + c * dy
    rx, ry = abs(rx), abs(ry); L = x1p ** 2 / rx ** 2 + y1p ** 2 / ry ** 2
    if L > 1: rx, ry = rx * math.sqrt(L), ry * math.sqrt(L)
    num = rx ** 2 * ry ** 2 - rx ** 2 * y1p ** 2 - ry ** 2 * x1p ** 2
    co = math.sqrt(max(0, num / (rx ** 2 * y1p ** 2 + ry ** 2 * x1p ** 2))) * (-1 if gran == barrido else 1)
    cxp, cyp = co * rx * y1p / ry, -co * ry * x1p / rx
    cx, cy = c * cxp - s * cyp + (x1 + x2) / 2, s * cxp + c * cyp + (y1 + y2) / 2
    def ang(ux, uy, vx, vy):
        a = math.atan2(ux * vy - uy * vx, ux * vx + uy * vy); return a
    t1 = ang(1, 0, (x1p - cxp) / rx, (y1p - cyp) / ry)
    dt = ang((x1p - cxp) / rx, (y1p - cyp) / ry, (-x1p - cxp) / rx, (-y1p - cyp) / ry)
    if not barrido and dt > 0: dt -= 2 * math.pi
    if barrido and dt < 0: dt += 2 * math.pi
    out = []
    for k in range(1, 17):
        t = t1 + dt * k / 16
        out.append((cx + rx * math.cos(t) * c - ry * math.sin(t) * s, cy + rx * math.cos(t) * s + ry * math.sin(t) * c))
    return out


# ---------------------------------------------------------------- geometría
def seg_rect_dist(p, q, r):
    """Distancia mínima entre el segmento pq y el rectángulo r=(x0,y0,x1,y1); 0 si se cruzan."""
    x0, y0, x1, y1 = r
    if dentro(p, r) or dentro(q, r): return 0.0
    for a, b in (((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))):
        if cruzan(p, q, a, b): return 0.0
    return min(min(dist_pt_seg(v, p, q) for v in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))),
               min(dist_pt_rect(v, r) for v in (p, q)))


def dentro(p, r): return r[0] <= p[0] <= r[2] and r[1] <= p[1] <= r[3]


def dist_pt_rect(p, r):
    dx = max(r[0] - p[0], 0, p[0] - r[2]); dy = max(r[1] - p[1], 0, p[1] - r[3]); return math.hypot(dx, dy)


def dist_pt_seg(v, p, q):
    (x, y), (ax, ay), (bx, by) = v, p, q
    L = (bx - ax) ** 2 + (by - ay) ** 2
    t = 0 if L == 0 else max(0, min(1, ((x - ax) * (bx - ax) + (y - ay) * (by - ay)) / L))
    return math.hypot(x - ax - t * (bx - ax), y - ay - t * (by - ay))


def cruzan(p1, p2, p3, p4):
    def o(a, b, c): return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    d1, d2, d3, d4 = o(p3, p4, p1), o(p3, p4, p2), o(p1, p2, p3), o(p1, p2, p4)
    return (d1 * d2 < 0) and (d3 * d4 < 0)


def rect_dist(a, b):
    dx = max(b[0] - a[2], a[0] - b[2], 0); dy = max(b[1] - a[3], a[1] - b[3], 0); return math.hypot(dx, dy)


# ---------------------------------------------------------------- lectura
def estilo(el, padre):
    e = dict(padre)
    for k in ('fill', 'stroke', 'stroke-width', 'opacity', 'font-size', 'font-weight', 'font-family', 'text-anchor', 'fill-opacity'):
        if el.get(k) is not None: e[k] = el.get(k)
    for par in (el.get('style') or '').split(';'):
        if ':' in par:
            k, v = par.split(':', 1); e[k.strip()] = v.strip()
    if el.get('opacity') is not None: e['opacity_acum'] = float(padre.get('opacity_acum', 1)) * float(el.get('opacity'))
    return e


def recorrer(el, M, est, textos, formas):
    est = estilo(el, est); M = mult(M, matriz(el.get('transform')))
    tag = el.tag.replace(NS, '')
    vis = float(est.get('opacity_acum', 1)) >= 0.3
    if tag == 'text':
        s = ''.join(el.itertext())
        if s.strip():
            tam = float(est.get('font-size', 16)); neg = est.get('font-weight', 'normal') in ('bold', '700', '600')
            fam = est.get('font-family', '')
            tipo = 'mono' if ('ourier' in fam or 'mono' in fam or 'Code' in fam) else 'sans'
            w = ancho_texto(s, tipo, neg, tam); x, y = float(el.get('x', 0)), float(el.get('y', 0))
            anc = est.get('text-anchor', 'start')
            x0 = x - (w / 2 if anc == 'middle' else w if anc == 'end' else 0)
            # tinta real de las letras, medida desde la línea base
            l, t, r, b = fuente(tipo, neg, tam).getbbox(s, anchor='ls'); k = tam / 400
            esquinas = [ap(M, a, c) for a, c in ((x0 + l * k, y + t * k), (x0 + r * k, y + t * k), (x0 + l * k, y + b * k), (x0 + r * k, y + b * k))]
            xs, ys = [p[0] for p in esquinas], [p[1] for p in esquinas]
            textos.append({'s': s, 'r': (min(xs), min(ys), max(xs), max(ys)), 'n': len(formas), 'tam': tam * math.sqrt(abs(M[0] * M[3] - M[1] * M[2]))})
        return
    if tag == 'image' or not vis:
        return
    trazo = est.get('stroke', 'none') not in ('none', None)
    relleno = est.get('fill', 'black') not in ('none',) and float(est.get('fill-opacity', 1)) >= 0.3
    g = float(est.get('stroke-width', 1)) * math.sqrt(abs(M[0] * M[3] - M[1] * M[2])) if trazo else 0.0
    def poli(pts, cerrado):
        P = [ap(M, *p) for p in pts]
        if cerrado and P and P[0] != P[-1]: P.append(P[0])
        if len(P) > 1 and (trazo or relleno): formas.append({'tipo': tag, 'pts': P, 'g': g, 'cerrado': cerrado, 'relleno': relleno, 'n': len(formas)})
    if tag == 'line':
        poli([(float(el.get('x1', 0)), float(el.get('y1', 0))), (float(el.get('x2', 0)), float(el.get('y2', 0)))], False)
    elif tag in ('polyline', 'polygon'):
        v = [float(x) for x in re.split(r'[\s,]+', el.get('points', '').strip()) if x]
        poli(list(zip(v[::2], v[1::2])), tag == 'polygon')
    elif tag == 'rect':
        x, y, w, h = (float(el.get(k, 0)) for k in ('x', 'y', 'width', 'height'))
        poli([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], True)
    elif tag in ('circle', 'ellipse'):
        cx, cy = float(el.get('cx', 0)), float(el.get('cy', 0))
        rx = float(el.get('r', el.get('rx', 0))); ry = float(el.get('r', el.get('ry', 0)))
        poli([(cx + rx * math.cos(2 * math.pi * k / 32), cy + ry * math.sin(2 * math.pi * k / 32)) for k in range(32)], True)
    elif tag == 'path':
        cerrado = bool(re.search(r'[zZ]\s*$', el.get('d', '')))
        for p in puntos_path(el.get('d', '')): poli(p, cerrado)
    for h in el:
        recorrer(h, M, est, textos, formas)


def revisar(archivo):
    raiz = ET.parse(archivo).getroot()
    vb = [float(x) for x in (raiz.get('viewBox') or f'0 0 {raiz.get("width")} {raiz.get("height")}').replace(',', ' ').split()]
    textos, formas = [], []
    for h in raiz: recorrer(h, (1, 0, 0, 1, 0, 0), {}, textos, formas)
    # el rectángulo de fondo no cuenta
    formas = [f for f in formas if not (f['tipo'] == 'rect' and abs(f['pts'][0][0] - vb[0]) < 1 and abs(f['pts'][0][1] - vb[1]) < 1
                                         and abs(f['pts'][2][0] - vb[0] - vb[2]) < 1 and abs(f['pts'][2][1] - vb[1] - vb[3]) < 1)]
    global AIRE
    global AIRE_TT
    esc_ = ANCHO_PT / vb[2]                                  # pt por unidad de la figura, a tamaño final
    AIRE = AIRE_TT = AIRE_PT / esc_
    RENGLON, PADDING = RENGLON_PT / esc_, PADDING_PT / esc_
    def tapada(f, r):
        # una línea dibujada debajo de una forma rellena que contiene al texto con aire no se ve junto a él
        for g in formas:
            if g['n'] > f['n'] and g['cerrado'] and g['relleno']:
                xs = [p[0] for p in g['pts']]; ys = [p[1] for p in g['pts']]
                if min(xs) <= r[0] and min(ys) <= r[1] and max(xs) >= r[2] and max(ys) >= r[3] and \
                        min(seg_rect_dist(g['pts'][k], g['pts'][k + 1], r) for k in range(len(g['pts']) - 1)) >= AIRE:
                    return True
        return False
    choques = []
    for f in formas:
        xs = [p[0] for p in f['pts']]; ys = [p[1] for p in f['pts']]; m = f['g'] / 2
        if min(xs) - m < vb[0] - 0.5 or min(ys) - m < vb[1] - 0.5 or max(xs) + m > vb[0] + vb[2] + 0.5 or max(ys) + m > vb[1] + vb[3] + 0.5:
            choques.append(('F-F', f['tipo'], 'se sale de la figura'))
    for a in textos:
        if a['tam'] * esc_ < MIN_PT - 0.05:
            choques.append(('T-S', a['s'], f"letra de {a['tam'] * esc_:.1f} pt (mínimo {MIN_PT:g})"))
    for i, a in enumerate(textos):
        r = a['r']
        if r[0] < vb[0] + 1 or r[1] < vb[1] + 1 or r[2] > vb[0] + vb[2] - 1 or r[3] > vb[1] + vb[3] - 1:
            choques.append(('T-F', a['s'], 'se sale de la figura'))
        for b in textos[i + 1:]:
            dx = max(b['r'][0] - r[2], r[0] - b['r'][2], 0); dy = max(b['r'][1] - r[3], r[1] - b['r'][3], 0)
            # renglones de un mismo párrafo (uno bajo otro) pueden ir a interlineado normal
            if (dx == 0 and dy < RENGLON) or (dy == 0 and dx < AIRE_TT) or (dx > 0 and dy > 0 and math.hypot(dx, dy) < AIRE):
                choques.append(('T-T', a['s'], b['s']))
        for f in formas:
            P = f['pts']; ancho = f['g'] / 2
            # un texto dentro de una forma cerrada y rellena, lejos de su borde, está bien
            d = min(seg_rect_dist(P[k], P[k + 1], r) for k in range(len(P) - 1)) - ancho
            xs_ = [p[0] for p in P]; ys_ = [p[1] for p in P]
            adentro = f['cerrado'] and min(xs_) <= r[0] and max(xs_) >= r[2] and min(ys_) <= r[1] and max(ys_) >= r[3]
            if d < (PADDING if adentro else AIRE) and not tapada(f, r):
                tipo = 'T-B' if f['cerrado'] else 'T-L'
                choques.append((tipo, a['s'], f"{f['tipo']} a {max(d, 0):.1f} px"))
    return choques


if __name__ == '__main__':
    raiz = Path(sys.argv[1])
    archivos = [Path(a) for a in sys.argv[2:]] or sorted(raiz.glob('parte*/diagramas/*.svg'))
    total = 0
    for a in archivos:
        c = revisar(a)
        if c:
            total += len(c)
            print(f'\n{a.relative_to(raiz) if a.is_relative_to(raiz) else a} · {len(c)} choques')
            for t, s, otro in c[:40]: print(f'  {t}  «{s}» ↔ {otro}')
    print(f'\n{len(archivos)} figuras revisadas, {total} choques.')
    sys.exit(1 if total else 0)
