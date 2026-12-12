#!/usr/bin/env python3
"""Partes 4 y 5 (borrador): movimiento, giros, PWM, deriva, coreografía, eco, esquivar y línea.
Uso: python3 dibujar4.py <carpeta del libro>"""
import math, sys
from pathlib import Path
import dibujar as d
from dibujar import svg, t, flecha, ton, VIO, VIOP, LILA, AMA, KRAFT, KRAFT2, BORDE, TXT, GRIS
from dibujar2 import caja, mono, pico_mini, VERDE, ROJO, AZUL

RAIZ = Path(sys.argv[1])
OK, MAL = '#1E9E5A', '#D43D3D'


def robot(x, y, e=1.0, giro=0, izq=0, der=0):
    """Tón visto desde arriba, con el frente hacia arriba. izq/der: flecha de cada rueda (+1 adelante, −1 atrás, 0 quieta; 0.5 = lenta)."""
    def rueda(dx, v):
        s = f'<rect x="{dx - 9}" y="10" width="18" height="46" rx="6" fill="#2A2A30"/>'
        if v:
            L = 46 * abs(v); col = OK if v > 0 else MAL
            y1, y2 = (33 + L / 2, 33 - L / 2) if v > 0 else (33 - L / 2, 33 + L / 2)
            ox = dx + (-24 if dx < 0 else 24)
            s += flecha(ox, y1, ox, y2, col, 5)
        else:
            ox = dx + (-24 if dx < 0 else 24)
            s += f'<rect x="{ox - 7}" y="26" width="14" height="14" rx="2" fill="{GRIS}"/>'
        return s
    c = (f'<g transform="translate({x} {y}) rotate({giro}) scale({e})">' + rueda(-48, izq) + rueda(48, der) +
         f'<rect x="-38" y="-62" width="76" height="124" rx="6" fill="{KRAFT}" stroke="{BORDE}" stroke-width="3"/>'
         f'<rect x="-26" y="-58" width="52" height="16" rx="4" fill="{VIO}" stroke="{VIOP}" stroke-width="2"/><circle cx="-12" cy="-50" r="6" fill="#DADBE3"/><circle cx="12" cy="-50" r="6" fill="#DADBE3"/>'
         f'<rect x="-24" y="-30" width="48" height="34" rx="3" fill="#F7F5EF" stroke="{TXT}" stroke-width="1.5"/><rect x="-18" y="-22" width="36" height="12" rx="2" fill="{VERDE}"/>'
         f'<rect x="-26" y="14" width="52" height="40" rx="4" fill="#22242C"/></g>')
    return c


def tarjetas(items, alto, dibujar_fn, ancho=900):
    n = len(items); w = (ancho - 20 * (n + 1)) / n; c = ''
    for i, it in enumerate(items):
        x = 20 + i * (w + 20)
        c += caja(x, 14, w, alto, '#FFFFFF') + dibujar_fn(x, w, it)
    return c


# ---------------------------------------------------------------- Misión 12
def movimientos():
    def f(x, w, it):
        nombre, orden, a, b = it
        return (robot(x + w / 2, 130, 1.0, 0, a, b) + t(x + w / 2, 232, nombre, 20, VIOP, 'bold') + mono(x + w / 2, 262, orden, 16))
    return svg(900, 300, tarjetas((('Avanzar', 'ton.avanzar(50)', 1, 1), ('Retroceder', 'ton.retroceder(50)', -1, -1), ('Frenar', 'ton.frenar()', 0, 0)), 272, f))


def modulo():
    c = caja(30, 30, 300, 200, LILA) + t(180, 62, 'Tu programa', 19, VIOP, 'bold')
    for i, l in enumerate(('import ton', 'ton.armar()', 'ton.avanzar(50)', 'ton.apagar()')):
        c += mono(54, 100 + i * 30, l, 17, TXT, 'start')
    c += flecha(330, 130, 420, 130, VIO, 5) + t(375, 112, 'pide', 15, VIOP, 'bold')
    c += f'<path d="M430 70 L460 44 L860 44 L830 70 Z" fill="{KRAFT2}" stroke="{BORDE}" stroke-width="3" stroke-linejoin="round"/><rect x="430" y="70" width="400" height="170" fill="{KRAFT}" stroke="{BORDE}" stroke-width="3"/>'
    c += f'<path d="M830 70 L860 44 L860 214 L830 240 Z" fill="{KRAFT2}" stroke="{BORDE}" stroke-width="3" stroke-linejoin="round"/>'
    c += f'<rect x="556" y="74" width="148" height="46" rx="6" fill="#FFFFFF" stroke="{VIO}" stroke-width="2.5"/>' + mono(630, 103, 'ton.py', 18)
    for i, l in enumerate(('armar', 'avanzar', 'girar_izq', 'frenar', 'soltar', 'apagar')):
        c += f'<rect x="{450 + (i % 3) * 124}" y="{128 + (i // 3) * 52}" width="114" height="44" rx="8" fill="{AMA}" stroke="{TXT}" stroke-width="2"/>' + mono(507 + (i % 3) * 124, 155 + (i // 3) * 52, l, 14, TXT)
    c += t(645, 268, 'La caja de herramientas vive dentro de la Pico', 15, GRIS)
    return svg(900, 285, c)


# ---------------------------------------------------------------- Misión 13
def giros():
    def f(x, w, it):
        nombre, sub, a, b, arco = it
        s = robot(x + w / 2, 135, 1.0, 0, a, b)
        cx, cy = x + w / 2, 135
        s += f'<path d="{arco.format(cx=cx, cy=cy)}" fill="none" stroke="{VIO}" stroke-width="4" stroke-dasharray="9 6"/>'
        return s + t(x + w / 2, 238, nombre, 19, VIOP, 'bold') + t(x + w / 2, 262, sub, 14, GRIS)
    items = (('Giro en el lugar', 'una adelante, otra atrás', 1, -1, 'M{cx} 40 A95 95 0 0 1 %s' % '{cx} 230'.replace('{cx}', '{cx}') ),)
    items = (('Giro en el lugar', 'una adelante, otra atrás', 1, -1, 'M{cx} 36 A99 99 0 1 1 {cx} 234'),
             ('Giro sobre una rueda', 'una anda, la otra quieta', 1, 0, 'M{cx} 36 A120 120 0 0 1 {cx} 234'),
             ('Curva suave', 'una rápida, otra lenta', 1, 0.5, 'M{cx} 36 A260 260 0 0 1 {cx} 234'))
    def g(x, w, it):
        nombre, sub, a, b, arco = it
        cx = x + w / 2
        s = robot(cx, 135, 1.0, 0, a, b)
        s += f'<path d="M{cx - 30} 28 Q{cx + 20} 14 {cx + 62} 36" fill="none" stroke="{VIO}" stroke-width="4"/>' + flecha(cx + 50, 28, cx + 66, 40, VIO, 4)
        return s + t(cx, 238, nombre, 19, VIOP, 'bold') + t(cx, 262, sub, 14, GRIS)
    return svg(900, 300, tarjetas(items, 272, g))


# ---------------------------------------------------------------- Misión 14
def pwm():
    c = ''
    for i, (pct, nombre) in enumerate(((25, 'ton.avanzar(25)'), (50, 'ton.avanzar(50)'), (100, 'ton.avanzar(100)'))):
        y = 30 + i * 100
        c += mono(30, y + 40, nombre, 16, VIOP, 'start') + t(30, y + 64, f'encendido el {pct} % del tiempo', 14, GRIS, 'normal', 'start')
        x0, w, n = 320, 520, 8
        paso = w / n; pts = [(x0, y + 62)]
        if pct == 100:                      # siempre encendido: una línea alta, sin cortes
            c += f'<rect x="{x0}" y="{y + 12}" width="{w}" height="50" fill="{AMA}" opacity="0.5"/>'
            c += f'<polyline points="{x0},{y + 62} {x0},{y + 12} {x0 + w},{y + 12}" fill="none" stroke="{VIO}" stroke-width="4" stroke-linejoin="round"/>'
            continue
        for k in range(n):
            xa = x0 + k * paso; on = paso * pct / 100
            c += f'<rect x="{xa:.1f}" y="{y + 12}" width="{on:.1f}" height="50" fill="{AMA}" opacity="0.5"/>'
            pts += [(xa, y + 12), (xa + on, y + 12), (xa + on, y + 62), (xa + paso, y + 62)]
        c += f'<polyline points="{" ".join(f"{a:.1f},{b}" for a, b in pts)}" fill="none" stroke="{VIO}" stroke-width="4" stroke-linejoin="round"/>'
    c += t(580, 334, 'Al 25 % y al 50 %: mil encendidos por segundo. Al 100 %: siempre encendida.', 14, GRIS)
    return svg(900, 348, c)


def deriva():
    c = ''
    def pista(x, titulo, curva, color, nota, a, b):
        s = caja(x, 14, 420, 330, '#FFFFFF')
        s += f'<line x1="{x + 210}" y1="60" x2="{x + 210}" y2="300" stroke="{GRIS}" stroke-width="2" stroke-dasharray="6 6"/>'
        s += f'<path d="{curva}" fill="none" stroke="{color}" stroke-width="6" stroke-linecap="round"/>'
        s += robot(x + 210, 268, 0.62, 0, a, b)
        return s + t(x + 210, 44, titulo, 18, VIOP, 'bold') + t(x + 210, 328, nota, 14, GRIS)
    c += pista(20, 'Se va hacia la derecha', 'M230 240 C232 180 262 120 330 76', MAL, 'la rueda izquierda corre más', 1, 0.7)
    c += pista(460, 'Después de ajustar', 'M670 240 L670 76', OK, 'las dos avanzan lo mismo', 1, 1)
    return svg(900, 358, c)


# ---------------------------------------------------------------- Misión 15
def coreografia():
    c = caja(20, 14, 430, 320, '#FFFFFF')
    P = ((100, 280), (100, 70), (370, 70), (370, 280))
    for i in range(4):
        (ax, ay), (bx, by) = P[i], P[(i + 1) % 4]
        ux, uy = (bx - ax) / max(abs(bx - ax), abs(by - ay)), (by - ay) / max(abs(bx - ax), abs(by - ay))
        c += flecha(ax + 34 * ux, ay + 34 * uy, bx - 34 * ux, by - 34 * uy, VIO, 5)
    for i, (ax, ay) in enumerate(P):
        c += d.insignia(ax, ay, i + 1, AMA, TXT, TXT)
    c += ton(235, 236, 0.6, 'celebra')
    c += caja(470, 14, 410, 320, LILA) + t(675, 46, 'La lista de pasos', 18, VIOP, 'bold')
    for i, l in enumerate(('(ton.avanzar,   1.0)', '(ton.girar_der, GIRO_DER)', '(ton.avanzar,   1.0)', '(ton.girar_der, GIRO_DER)', '... cuatro parejas en total')):
        c += f'<rect x="490" y="{64 + i * 52}" width="370" height="44" rx="8" fill="#FFFFFF" stroke="{VIO}" stroke-width="2"/>' + mono(506, 91.5 + i * 52, l, 16, TXT, 'start')
    return svg(900, 348, c)

# ---------------------------------------------------------------- Misión 16
def eco():
    c = ton(150, 280, 1.15, 'saluda')
    c += f'<rect x="760" y="40" width="50" height="270" fill="{KRAFT2}" stroke="{BORDE}" stroke-width="3"/>' + ''.join(f'<line x1="760" y1="{70 + k * 40}" x2="810" y2="{70 + k * 40}" stroke="{BORDE}" stroke-width="2"/>' for k in range(6)) + t(785, 334, 'pared', 15, GRIS)
    for k in range(5):
        x = 300 + k * 90
        c += f'<path d="M{x} 100 Q{x + 34} 140 {x} 180" fill="none" stroke="{VIO}" stroke-width="5" stroke-linecap="round" opacity="{1 - k * 0.12:.2f}"/>'
        xb = 700 - k * 90
        c += f'<path d="M{xb} 210 Q{xb - 34} 250 {xb} 290" fill="none" stroke="{AMA}" stroke-width="5" stroke-linecap="round" opacity="{1 - k * 0.12:.2f}"/>'
    c += flecha(290, 80, 720, 80, VIO, 3) + t(505, 66, '1. Sale un chillido que no oyes', 16, VIOP, 'bold')
    c += flecha(720, 312, 290, 312, '#B8860B', 3) + t(505, 340, '2. El eco vuelve', 16, '#8A6500', 'bold')
    c += caja(280, 370, 540, 68, LILA) + t(550, 398, '3. Tón mide cuánto tardó: más tiempo, más lejos', 16, VIOP, 'bold') + mono(550, 420, 'distancia = tiempo × 0,0343 ÷ 2', 14, TXT)
    return svg(900, 446, c)


def cableado_ojos():
    """Conductores 17 a 22. Rótulos de 8 pt, 5 pt de aire, y saltos donde un cable cruza un riel."""
    def num(x, y, n): return d.insignia(x, y, n, '#FFFFFF', TXT, TXT)
    def pad(x, y): return f'<rect x="{x - 9}" y="{y - 9}" width="18" height="18" rx="4" fill="#F2C94C" stroke="#7A5C00" stroke-width="2"/>'
    def salto(x, y, col):
        return (f'<rect x="{x - 12}" y="{y - 4}" width="24" height="8" fill="#FFFFFF"/>'
                f'<path d="M{x - 12} {y} A12 12 0 0 1 {x + 12} {y}" stroke="{col}" stroke-width="5" fill="none"/>')
    MAS, MENOS = 330, 380
    c = f'<rect x="20" y="60" width="230" height="310" rx="8" fill="{VIO}" stroke="{VIOP}" stroke-width="3"/>' + ''.join(
        f'<circle cx="{cx}" cy="120" r="32" fill="#DADBE3" stroke="{TXT}" stroke-width="3"/><circle cx="{cx}" cy="120" r="20" fill="#4A4E5E"/>' for cx in (85, 175)) + t(135, 40, 'Sensor RCWL-1601 o HC-SR04P', 15, VIOP, 'bold')
    c += f'<line x1="{MAS}" y1="96" x2="{MAS}" y2="310" stroke="{ROJO}" stroke-width="7" stroke-linecap="round"/><line x1="{MENOS}" y1="96" x2="{MENOS}" y2="310" stroke="{TXT}" stroke-width="7" stroke-linecap="round"/><circle cx="{MENOS}" cy="96" r="7" fill="{TXT}"/>'
    c += t(266, 60, 'riel 3,3 V', 14.5, ROJO, 'bold', 'start') + t(MENOS + 14, 212, 'riel − de abajo', 14.5, TXT, 'bold', 'start')
    c += f'<rect x="620" y="24" width="260" height="356" rx="10" fill="{VERDE}" stroke="#0E5A2E" stroke-width="4"/>' + t(760, 210, 'Pico 2 W', 20, '#FFFFFF', 'bold')
    ys = {'VCC': 180, 'GND': 236, 'TRIG': 292, 'ECHO': 348}
    for a, y in ys.items():
        c += pad(250, y) + mono(229, y + 5, a, 14.5, '#FFFFFF', 'end')
    # 17: pin 36 -> riel 3,3 V
    c += f'<path d="M611 110 L{MAS} 110" stroke="{ROJO}" stroke-width="5" fill="none"/><circle cx="{MAS}" cy="110" r="7" fill="{ROJO}"/>' + salto(MENOS, 110, ROJO)
    c += pad(620, 110) + mono(640, 115, '3V3 · pin 36', 14.5, '#FFFFFF', 'start') + num(470, 140, 17)
    # 18: riel − de abajo -> riel − de arriba
    c += f'<path d="M{MENOS} 96 L{MENOS} 40 L572 40" stroke="{TXT}" stroke-width="5" fill="none" stroke-linejoin="round"/>' + flecha(560, 40, 600, 40, TXT, 5)
    c += t(596, 22, 'al riel − de arriba', 14.5, GRIS, 'bold', 'end') + num(540, 72, 18)
    # 19, 20: sensor a los rieles
    c += f'<path d="M259 180 L{MAS} 180" stroke="{ROJO}" stroke-width="5" fill="none"/><circle cx="{MAS}" cy="180" r="7" fill="{ROJO}"/>' + num(292, 154, 19)
    c += f'<path d="M259 236 L{MENOS} 236" stroke="{TXT}" stroke-width="5" fill="none"/>' + salto(MAS, 236, TXT) + f'<circle cx="{MENOS}" cy="236" r="7" fill="{TXT}"/>' + num(292, 210, 20)
    # 21, 22: TRIG y ECHO a la Pico
    c += f'<path d="M259 292 L611 292" stroke="#E8862A" stroke-width="5" fill="none"/>' + salto(MAS, 292, '#E8862A') + salto(MENOS, 292, '#E8862A')
    c += pad(620, 292) + mono(640, 297, 'GP3 · pin 5', 14.5, '#FFFFFF', 'start') + num(470, 266, 21)
    c += f'<path d="M259 348 L611 348" stroke="#2BA6C9" stroke-width="5" fill="none"/>' + pad(620, 348) + mono(640, 353, 'GP2 · pin 4', 14.5, '#FFFFFF', 'start') + num(470, 322, 22)
    return svg(900, 392, c)

# ---------------------------------------------------------------- Misión 17
def esquivar():
    c = caja(330, 10, 240, 50, AMA, TXT) + mono(450, 42, 'd = ton.distancia()', 16, TXT)
    c += flecha(450, 60, 450, 92, TXT, 3)
    c += f'<polygon points="450,96 620,160 450,224 280,160" fill="{LILA}" stroke="{VIO}" stroke-width="4"/>' + t(450, 156, '¿Hay algo a menos', 16, VIOP, 'bold') + t(450, 178, 'de 20 cm?', 16, VIOP, 'bold')
    c += flecha(280, 160, 190, 160, MAL, 4) + t(236, 146, 'Sí', 17, MAL, 'bold') + flecha(620, 160, 710, 160, OK, 4) + t(664, 146, 'No', 17, OK, 'bold')
    c += caja(20, 126, 170, 150, '#FFFFFF', MAL, 3) + ''.join(t(105, 158 + i * 28, l, 15, TXT, 'bold' if i == 0 else 'normal') for i, l in enumerate(('Esquivar', '1. frenar', '2. retroceder', '3. girar')))
    c += caja(710, 126, 170, 70, '#FFFFFF', OK, 3) + t(795, 158, 'Seguir', 15, TXT, 'bold') + t(795, 182, 'avanzar', 15, TXT)
    c += f'<path d="M105 276 L105 318 L795 318 L795 196" fill="none" stroke="{GRIS}" stroke-width="3" stroke-dasharray="7 5"/>'
    c += flecha(450, 318, 450, 350, GRIS, 3) + t(450, 374, 'y vuelve a medir, veinte veces por segundo', 15, GRIS, 'bold')
    return svg(900, 388, c)


# ---------------------------------------------------------------- Misión 18
def sensor_linea():
    def caso(x, fondo, titulo, rebota):
        s = caja(x, 14, 420, 300, '#FFFFFF')
        s += f'<rect x="{x + 150}" y="50" width="120" height="70" rx="6" fill="{AZUL}" stroke="{TXT}" stroke-width="3"/><circle cx="{x + 180}" cy="120" r="13" fill="#DCEBFF" stroke="{TXT}" stroke-width="2.5"/><circle cx="{x + 240}" cy="120" r="13" fill="#22242C"/>'
        s += t(x + 180, 90, 'luz', 14.5, '#FFFFFF', 'bold') + t(x + 240, 90, 'ojo', 14.5, '#FFFFFF', 'bold')
        s += f'<rect x="{x + 30}" y="230" width="360" height="26" fill="{fondo}" stroke="{TXT}" stroke-width="2.5"/>'
        s += flecha(x + 180, 136, x + 208, 226, ROJO, 4)
        if rebota: s += flecha(x + 212, 226, x + 240, 138, ROJO, 4)
        else: s += f'<circle cx="{x + 210}" cy="232" r="9" fill="{ROJO}" opacity="0.5"/>'
        return s + t(x + 210, 286, titulo, 17, VIOP, 'bold')
    return svg(900, 330, caso(20, '#FFFFFF', 'Papel blanco: vuelve mucho infrarrojo', True) + caso(460, '#1A1A1A', 'Cinta negra: vuelve poco', False))


# ---------------------------------------------------------------- Misión 19
def seguir_linea():
    def f(x, w, it):
        titulo, dx, a, b, orden, si, sd = it
        cx = x + w / 2
        s = f'<rect x="{cx - 9 + dx}" y="30" width="18" height="200" fill="#1A1A1A"/>'
        s += robot(cx, 150, 0.9, 0, a, b)
        for lado, ve in ((-13, si), (13, sd)):
            s += f'<circle cx="{cx + lado}" cy="84" r="8" fill="{MAL if ve else "#FFFFFF"}" stroke="{TXT}" stroke-width="2.5"/>'
        return s + t(cx, 256, titulo, 17, VIOP, 'bold') + t(cx, 280, orden, 14, GRIS)
    items = (('Línea al medio', 0, 1, 1, 'ningún sensor la ve: avanza', False, False),
             ('Línea bajo el izquierdo', -13, 0, 1, 'frena la izquierda: dobla a la izquierda', True, False),
             ('Línea bajo el derecho', 13, 1, 0, 'frena la derecha: dobla a la derecha', False, True))
    return svg(900, 318, tarjetas(items, 290, f))


# ---------------------------------------------------------------- Misión 20
def diploma():
    c = f'<rect x="20" y="20" width="860" height="420" rx="18" fill="#FFFDF5" stroke="{VIO}" stroke-width="6"/><rect x="36" y="36" width="828" height="388" rx="12" fill="none" stroke="{AMA}" stroke-width="3"/>'
    c += t(560, 110, 'Certificado de constructor de robots', 30, VIOP, 'bold') + t(560, 160, 'Este robot fue armado y programado por', 18, GRIS)
    c += f'<line x1="340" y1="240" x2="780" y2="240" stroke="{TXT}" stroke-width="2.5"/>' + t(560, 266, 'tu nombre', 14, GRIS)
    c += t(560, 300, 'Sabe sentir, decidir y actuar.', 20, TXT, 'bold') + t(560, 330, 'Lo que haga después lo decides tú.', 18, GRIS)
    c += f'<line x1="400" y1="372" x2="560" y2="372" stroke="{TXT}" stroke-width="2"/>' + t(480, 396, 'fecha', 14.5, GRIS) + f'<line x1="600" y1="372" x2="760" y2="372" stroke="{TXT}" stroke-width="2"/>' + t(680, 396, 'nombre de tu robot', 14.5, GRIS)
    c += ton(170, 360, 1.25, 'celebra')
    return svg(900, 460, c)


SALIDAS = {
    'parte4/diagramas/movimientos.svg': movimientos(),
    'parte4/diagramas/modulo-ton.svg': modulo(),
    'parte4/diagramas/giros.svg': giros(),
    'parte4/diagramas/pwm.svg': pwm(),
    'parte4/diagramas/deriva.svg': deriva(),
    'parte4/diagramas/coreografia.svg': coreografia(),
    'parte5/diagramas/eco.svg': eco(),
    'parte5/diagramas/cableado-ojos.svg': cableado_ojos(),
    'parte5/diagramas/sensor-linea.svg': sensor_linea(),
    'parte5/diagramas/diploma.svg': diploma(),
}
for ruta, contenido in SALIDAS.items():
    p = RAIZ / ruta; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(contenido, encoding='utf-8')
print(len(SALIDAS), 'archivos')
