"""Perfil «Silicon Saint · Techbook Digital» (especificación 1.0, 12-12-2026) sobre el motor de maqueta.

Se importa desde componer.py y reemplaza, sin tocar la skill:
- el bloque de código: encabezado con archivo y lenguaje, gutter con un número por línea fuente, tema oscuro (§7);
- la salida de consola: rótulo «Salida», sin numeración (§7.2);
- la medición de huecos al pie con la paleta nueva;
- la portada: composición por capas con wordmark, isotipo, hero 4:3 fundido, título en Michroma (§5);
- los finales: glosario y bitácora a una columna, tabla de afirmaciones con anchos fijos (§9.2).
Las fuentes tipográficas se toman de ~/.cache/ss-fuentes (no se distribuyen con el repositorio)."""
import hashlib, html, math, re, shutil
from pathlib import Path
from bs4 import BeautifulSoup
from pygments import lex
from pygments.lexers import get_lexer_by_name
from pygments.token import Keyword, Comment, String, Number, Name, Operator

AQUI = Path(__file__).resolve().parent
CSS = AQUI / 'estilo' / 'techbook.css'
FUENTES = Path.home() / '.cache' / 'ss-fuentes'
LOGO_SHA = '540580e4498ca3e1aeef9096aee15a6b642ce1b647a58444f501aa192a9fb4ed'
LINEAS_CORTO = 12          # hasta aquí el bloque no se parte; más largo, se parte dejando al menos 4 líneas a cada lado
MIN_LADO = 4
esc = html.escape


# ------------------------------------------------------------------ código
def _clase(tt):
    if tt in Comment: return 'tok-comment'
    if tt in Keyword: return 'tok-kw'
    if tt in String: return 'tok-str'
    if tt in Number: return 'tok-num'
    if tt in Name.Builtin or tt in Name.Function or tt in Name.Class: return 'tok-name'
    return ''


def _lineas_resaltadas(texto, lang):
    """Devuelve una lista de líneas en HTML, una por línea fuente, sin cambiar ningún carácter."""
    try:
        lx = get_lexer_by_name(lang, stripnl=False, ensurenl=False) if lang else None
    except Exception:
        lx = None
    if lx is None:
        return [esc(l) for l in texto.split('\n')]
    out, actual = [], ''
    toks = list(lex(texto, lx))
    if ''.join(p for _, p in toks) != texto:
        return [esc(l) for l in texto.split('\n')]
    for tt, parte in toks:
        cl = _clase(tt)
        trozos = parte.split('\n')
        for k, tr in enumerate(trozos):
            if k:
                out.append(actual); actual = ''
            if tr:
                actual += f'<span class="{cl}">{esc(tr)}</span>' if cl else esc(tr)
    out.append(actual)
    return out


def _celda(linea_html, linea_txt):
    """Sangría colgante: si la línea se envuelve, la continuación queda bajo el código, no bajo el gutter."""
    sang = len(linea_txt) - len(linea_txt.lstrip(' '))
    cuerpo = re.sub(r'^((?:<span[^>]*>)?)( +)', r'\1', linea_html, count=1) if sang else linea_html
    estilo = f' style="padding-left:calc(7pt + {sang + 2}ch)!important;text-indent:-2ch"' if sang else ' style="padding-left:calc(7pt + 2ch)!important;text-indent:-2ch"'
    return f'<td class="ss-code-text"{estilo}>{cuerpo or "&#8203;"}</td>'


def bloque_codigo(texto, lang, nombre, estrecho=False, merma=0.0):
    texto = texto.rstrip('\n')
    lineas = texto.split('\n')
    base = nombre.strip()
    if base.startswith('pseudocodigo'):
        tipo, rotulo, lenguaje = 'codigo', base, 'Pseudocódigo'
    elif base.endswith('.txt') or base.startswith('salida'):
        tipo, rotulo, lenguaje = 'salida', base, ''
    elif base.startswith('consola'):
        tipo, rotulo, lenguaje = 'codigo', 'Consola de Thonny' + (' · ' + base[len('consola'):].strip(' -') if base != 'consola' else ''), 'MicroPython'
    else:
        tipo, rotulo, lenguaje = 'codigo', base or 'Fragmento', 'MicroPython' if lang in ('python', 'py', '') else lang
    if tipo == 'salida':
        return (f'<div class="ss-salida"><div class="ss-caja"><div class="ss-code-head"><span class="filename">Salida · {esc(rotulo)}</span>'
                f'<span class="ss-code-language">consola</span></div><pre>{esc(texto)}</pre></div></div>')
    htm = _lineas_resaltadas(texto, 'python' if lenguaje == 'MicroPython' else '')
    filas = []
    ini = INICIOS.get(base, 1)
    for i, (h, t) in enumerate(zip(htm, lineas), ini):
        k = i - ini
        cls = 'ss-code-row' + (' ss-pri' if k == 0 else '') + (' ss-ult' if k == len(lineas) - 1 else '')
        if len(lineas) > LINEAS_CORTO:
            cls += (' ss-pega-sig' if k < MIN_LADO - 1 else '') + (' ss-pega-ant' if k > len(lineas) - MIN_LADO else '')
        filas.append(f'<tr class="{cls}"><td class="ss-code-number">{i}</td>{_celda(h, t)}</tr>')
    ancho_gutter = 26 if ini + len(lineas) < 100 else 32
    cab = (f'<thead><tr><th colspan="2"><div class="ss-code-head"><span class="filename">{esc(rotulo)}</span>'
           f'<span class="ss-code-language">{esc(lenguaje)}</span></div></th></tr></thead>')
    corto = ' corto' if len(lineas) <= LINEAS_CORTO else ''
    return (f'<div class="ss-code-block{corto}"><table class="ss-code-tabla"><colgroup><col style="width:{ancho_gutter}pt"/><col/></colgroup>'
            f'{cab}<tbody>{"".join(filas)}</tbody></table></div>')


# ------------------------------------------------------------------ numeración de los archivos en partes
INICIOS = {}


def calcular_inicios(raiz):
    """Un archivo que el libro muestra en partes («k de n», «agregar al final») se numera como en el archivo completo:
    cada parte sigue a la anterior, con una línea vacía entre ellas, igual que en codigo/ (extraer_codigo.py)."""
    B = re.compile(r'```\{\.python filename="([^"]+)"\}\n(.*?)```', re.S)
    archivos = sorted(Path(raiz).glob('parte*/cap/m*.md'), key=lambda p: int(re.search(r'm(\d+)', p.name).group(1)))
    corrido = {}
    for md in archivos:
        for nombre, cod in B.findall(md.read_text(encoding='utf-8')):
            if '·' not in nombre and 'agregar' not in nombre:
                continue
            base = re.split(r'[ ,(·]', nombre.strip())[0]
            n = len(cod.rstrip('\n').split('\n'))
            INICIOS[nombre.strip()] = corrido.get(base, 0) + 1 if base not in corrido else corrido[base] + 2
            corrido[base] = INICIOS[nombre.strip()] + n - 1


# ------------------------------------------------------------------ huecos al pie, con la paleta nueva
def huecos_factory(maqueta):
    import pymupdf
    Y0, Y1 = maqueta.Y0, maqueta.Y1

    def huecos(pdf):
        out = []
        for pg in pymupdf.open(stream=pdf, filetype='pdf'):
            ys = [b[3] for b in pg.get_text('blocks') if Y0 - 2 < b[1] and b[3] < Y1 + 6]
            def marco(d):
                r, f = d['rect'], d.get('fill') or d.get('color') or (0, 0, 0)
                claro = min(f) > 0.88
                return (r.width >= 440 and claro and r.height > 20) or (r.width < 4 and r.height > 40) or (r.height < 3 and r.width >= 440)
            ys += [d['rect'].y1 for d in pg.get_drawings() if Y0 - 2 < d['rect'].y0 and d['rect'].y1 < Y1 + 6
                   and (d['rect'].height < 250 or d['rect'].width < 440) and not marco(d)]
            ys += [r.y1 for i in pg.get_images(full=True) for r in pg.get_image_rects(i[0]) if r.y1 < Y1 + 6]
            out.append((Y1 - max(ys)) / (Y1 - Y0) if ys else 1.0)
        return out
    return huecos


# ------------------------------------------------------------------ retoques del capítulo ya construido
PALETA_ICONOS = (('#555', '#4B2FA6'), ('#E8E8E8', '#E6E3EE'), ('#999', '#7A4DFF'), ('#1A1A1A', '#1C1830'), ('#F4F4F4', '#F0EDF6'))


def retocar_capitulo(htm):
    for a, b in PALETA_ICONOS:
        htm = htm.replace(f'"{a}"', f'"{b}"')
    s = BeautifulSoup(htm, 'html.parser')
    for t in s.select('.brain-power .bp-titulo'):
        if t.get_text(strip=True).lower().startswith('lo que te llevas'):
            caja = t.find_parent(class_='brain-power'); caja['class'] = caja.get('class', []) + ['llevas']
    for pre in s.select('.respuesta pre'):
        if pre.find_parent(class_='ss-code-block') or pre.find_parent(class_='ss-salida'): continue
        lang = next((c for c in (pre.get('class') or []) if c != 'sourceCode'), '')
        nuevo = BeautifulSoup(bloque_codigo(pre.get_text(), lang, pre.get('data-filename', '')), 'html.parser')
        (pre.find_parent('div', class_='sourceCode') or pre).replace_with(nuevo)
    for ol in s.select('.portadilla ol.toc'):
        n = len(ol.find_all('li', recursive=False))
        ol['style'] = f'grid-template-rows:repeat({math.ceil(n / 2)},auto)'
    return str(s)


def retocar_finales(htm):
    htm = htm.replace('class="dos-col fuentes"', 'class="fuentes"').replace('<div class="dos-col">', '<div class="glosario-col">')
    s = BeautifulSoup(htm, 'html.parser')
    for tb in s.select('.fuentes table'):
        if len(tb.select('thead th')) == 5:
            for cg in tb.find_all('colgroup'): cg.decompose()
            tb.insert(0, BeautifulSoup('<colgroup><col class="c1"/><col class="c2"/><col class="c3"/><col class="c4"/><col class="c5"/></colgroup>', 'html.parser'))
    return str(s)


# ------------------------------------------------------------------ portada
def hero(origen, destino):
    """Derivado 4:3 fundido con la noche (máscara smoothstep: arriba 10,5 %, abajo 19 %, lados 2,5 %). El original no se toca."""
    from PIL import Image
    import numpy as np
    im = Image.open(origen).convert('RGB')
    w, h = im.size
    ch = round(w * 3 / 4)
    if ch <= h:
        y0 = max(0, min(h - ch, round((h - ch) * 0.35)))
        im = im.crop((0, y0, w, y0 + ch))
    else:
        cw = round(h * 4 / 3); x0 = (w - cw) // 2; im = im.crop((x0, 0, x0 + cw, h))
    a = np.asarray(im).astype(np.float32)
    H, W = a.shape[:2]
    def ss(x): x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)
    yy = np.arange(H)[:, None] / H; xx = np.arange(W)[None, :] / W
    m = ss(yy / 0.105) * ss((1 - yy) / 0.19) * ss(xx / 0.025) * ss((1 - xx) / 0.025)
    noche = np.array([0x09, 0x06, 0x12], np.float32)
    b = a * m[..., None] + noche * (1 - m[..., None])
    Image.fromarray(b.clip(0, 255).astype('uint8')).save(destino, quality=92)
    return W, H


def portada_factory(L):
    def portada():
        CFG, BASE, OUT = L.CFG, L.BASE, L.OUT
        logo = OUT / 'logo.svg'
        sha = hashlib.sha256(logo.read_bytes()).hexdigest()
        if sha != LOGO_SHA:
            raise SystemExit(f'SS-01: el isotipo no coincide con el autorizado ({sha})')
        W, H = hero(BASE / CFG['portada_arte'], OUT / 'portada-hero.jpg')
        print(f'  portada: logo verificado (SHA-256 ok); hero {W}×{H} px, {W / 8.5:.0f} ppp a ancho Carta', flush=True)
        t = CFG['titulo']
        titulo = esc(t[0]) + (f'<br/><span>{esc(t[1])}</span>' if len(t) > 1 else '')
        return ('<section class="ss-cover">'
                '<img class="wm" src="wordmark-dark.svg" alt="Silicon Saint"/><img class="iso" src="logo.svg" alt=""/>'
                '<div class="filete" style="top:69pt"></div>'
                '<div class="hero"><img src="portada-hero.jpg" alt=""/></div>'
                f'<h1 class="titulo">{titulo}</h1>'
                f'<p class="sub">{esc(CFG.get("subtitulo", ""))}</p>'
                '<div class="filete" style="top:747pt"></div>'
                f'<p class="pie"><span>{esc(CFG.get("edicion", ""))}</span></p></section>')
    return portada


# ------------------------------------------------------------------ instalación
def instalar(maqueta, L, OUT):
    OUT.mkdir(parents=True, exist_ok=True)
    faltan = [f for f in ('Michroma-Regular.ttf', 'Inter-Regular.otf', 'Inter-Italic.otf', 'Inter-SemiBold.otf', 'Inter-SemiBoldItalic.otf',
                          'Inter-Bold.otf', 'SourceCodePro-400.ttf', 'SourceCodePro-400Italic.ttf', 'SourceCodePro-600.ttf') if not (FUENTES / f).exists()]
    if faltan:
        raise SystemExit(f'SS-02: faltan fuentes en {FUENTES}: {faltan}. Ver README, sección «Fuentes».')
    (OUT / 'fonts').mkdir(exist_ok=True)
    for f in FUENTES.iterdir():
        if f.suffix in ('.ttf', '.otf'): shutil.copy2(f, OUT / 'fonts' / f.name)
    shutil.copy2(CSS, OUT / 'techbook.css')
    calcular_inicios(OUT.parent)
    maqueta.bloque_codigo = bloque_codigo
    maqueta.huecos = huecos_factory(maqueta)
    L.portada = portada_factory(L)
    L.CAB = L.CAB.replace('<link rel="stylesheet" href="libro.css">', '<link rel="stylesheet" href="libro.css"><link rel="stylesheet" href="techbook.css">')
    # metadatos del PDF (SS-01): autor, tema y palabras clave; el título lo pone la plantilla
    L.CAB = L.CAB.replace('</head>', '<meta name="author" content="Silicon Saint"><meta name="description" content="De una caja de cartón a un robot que siente, decide y actúa. Edición de prueba."><meta name="keywords" content="robótica, MicroPython, Raspberry Pi Pico 2 W, cartón"><meta name="generator" content="Silicon Saint Techbook Digital 1.0">' + '</head>', 1)
    finales_original = L.finales
    L.finales = lambda caps: retocar_finales(finales_original(caps))
