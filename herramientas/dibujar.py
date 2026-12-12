#!/usr/bin/env python3
"""Dibuja los diagramas SVG de la muestra y los bocetos de Tón. Uso: python3 dibujar.py <carpeta del libro>"""
import math, sys
from pathlib import Path

RAIZ = Path(sys.argv[1])
VIO, VIOP, LILA, NOCHE, AMA = '#6B33E6', '#2B1570', '#ECE6F7', '#0B0714', '#FFD21F'
KRAFT, KRAFT2, BORDE, TXT, GRIS = '#D9B27C', '#C39A62', '#6E4A24', '#1A1A1A', '#555555'
F = 'font-family="Helvetica, Arial, sans-serif"'


def svg(w, h, cuerpo, fondo='#FFFFFF'):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
            f'<rect width="{w}" height="{h}" fill="{fondo}"/>{cuerpo}</svg>')


MIN_PX = 14.5          # 8 pt a tamaño final: las figuras de 900 de ancho se colocan a 498 pt (§6.2)


def t(x, y, s, tam=18, color=TXT, peso='normal', ancla='middle'):
    tam = max(tam, MIN_PX)
    lineas = s.split('\n')
    return ''.join(f'<text x="{x}" y="{y + i * (tam * 1.21 + 5.6):.1f}" font-size="{tam}" fill="{color}" font-weight="{peso}" text-anchor="{ancla}" {F}>{l}</text>'
                   for i, l in enumerate(lineas))


def insignia(cx, cy, n, fondo=VIO, tinta='#FFFFFF', borde=None, g=2):
    """Número en círculo con el aire del perfil Techbook (6 pt de padding a tamaño final)."""
    n = str(n); r = 20 if len(n) < 2 else 24
    b = f' stroke="{borde}" stroke-width="{g}"' if borde else ''
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fondo}"{b}/>' + t(cx, cy + 5.4, n, 15, tinta, 'bold')


def flecha(x1, y1, x2, y2, color=VIO, g=4):
    a = math.atan2(y2 - y1, x2 - x1); L = 14
    p = [(x2, y2), (x2 - L * math.cos(a - .45), y2 - L * math.sin(a - .45)), (x2 - L * math.cos(a + .45), y2 - L * math.sin(a + .45))]
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2 - 8 * math.cos(a):.1f}" y2="{y2 - 8 * math.sin(a):.1f}" stroke="{color}" stroke-width="{g}" stroke-linecap="round"/>'
            f'<polygon points="{" ".join(f"{a_:.1f},{b_:.1f}" for a_, b_ in p)}" fill="{color}"/>')


def ton(x, y, s=1.0, animo='feliz', bi=-20, bd=-20, led=AMA):
    """Tón. (x, y) es el centro de la base. Usa el recorte de arte/gemini si existe; si no, el dibujo vectorial de respaldo."""
    pose = {'feliz': 'saluda', 'duda': 'duda', 'fiesta': 'celebra', 'serio': 'explica'}.get(animo, animo)
    png = RAIZ / 'arte' / 'gemini' / f'ton-{pose}.png'
    if png.exists():
        import base64, io
        from PIL import Image
        im = Image.open(png).convert('RGBA'); im.thumbnail((440, 440))
        b = io.BytesIO(); im.save(b, 'PNG')
        lado = 262 * s
        return (f'<image x="{x - lado / 2:.1f}" y="{y - lado * 0.83:.1f}" width="{lado:.1f}" height="{lado:.1f}" '
                f'href="data:image/png;base64,{base64.b64encode(b.getvalue()).decode()}"/>')
    if animo not in ('feliz', 'duda', 'fiesta', 'serio'): animo = 'feliz'
    def brazo(lado, ang, color):
        ox = -52 * lado; oy = -62
        a = math.radians(ang); ex = ox - lado * 46 * math.cos(a); ey = oy + 46 * math.sin(a)
        return (f'<path d="M{ox} {oy} Q{(ox + ex) / 2:.1f} {min(oy, ey) - 14:.1f} {ex:.1f} {ey:.1f}" fill="none" stroke="{color}" stroke-width="6" stroke-linecap="round"/>'
                f'<circle cx="{ex:.1f}" cy="{ey:.1f}" r="8" fill="#F2F2F5" stroke="{TXT}" stroke-width="2.5"/>')
    boca = {'feliz': '<path d="M-20 -40 Q0 -22 20 -40" fill="none" stroke="#3A2610" stroke-width="4" stroke-linecap="round"/>',
            'duda': '<path d="M-16 -34 Q-4 -42 6 -34 T22 -36" fill="none" stroke="#3A2610" stroke-width="4" stroke-linecap="round"/>',
            'fiesta': '<path d="M-22 -42 Q0 -14 22 -42 Z" fill="#3A2610"/><path d="M-10 -31 Q0 -24 10 -31" fill="#E85A70"/>',
            'serio': '<line x1="-16" y1="-36" x2="16" y2="-36" stroke="#3A2610" stroke-width="4" stroke-linecap="round"/>'}[animo]
    ceja = ('<line x1="-40" y1="-112" x2="-18" y2="-118" stroke="#3A2610" stroke-width="4" stroke-linecap="round"/>'
            '<line x1="18" y1="-112" x2="40" y2="-106" stroke="#3A2610" stroke-width="4" stroke-linecap="round"/>') if animo == 'duda' else ''
    def ojo(cx):
        return (f'<circle cx="{cx}" cy="-84" r="19" fill="#DADBE3" stroke="{TXT}" stroke-width="3"/>'
                f'<circle cx="{cx}" cy="-84" r="12" fill="#4A4E5E"/><circle cx="{cx - 4}" cy="-89" r="4" fill="#FFFFFF"/>')
    g = (f'<g transform="translate({x} {y}) scale({s})">'
         f'<ellipse cx="0" cy="2" rx="78" ry="9" fill="#000000" opacity="0.12"/>'
         # ruedas
         f'<rect x="-76" y="-46" width="22" height="46" rx="8" fill="#2A2A30"/><rect x="54" y="-46" width="22" height="46" rx="8" fill="#2A2A30"/>'
         f'<rect x="-72" y="-34" width="14" height="6" fill="{AMA}"/><rect x="58" y="-34" width="14" height="6" fill="{AMA}"/>'
         + brazo(1, bi, '#E23B3B') + brazo(-1, bd, '#2F7BE8') +
         # cuerpo de cartón
         f'<rect x="-56" y="-124" width="112" height="112" rx="6" fill="{KRAFT}" stroke="{BORDE}" stroke-width="3.5"/>'
         f'<path d="M-56 -124 L-44 -138 L68 -138 L56 -124 Z" fill="{KRAFT2}" stroke="{BORDE}" stroke-width="3.5" stroke-linejoin="round"/>'
         f'<path d="M56 -124 L68 -138 L68 -28 L56 -12 Z" fill="{KRAFT2}" stroke="{BORDE}" stroke-width="3.5" stroke-linejoin="round"/>'
         + ''.join(f'<line x1="{-50 + k * 9}" y1="-18" x2="{-46 + k * 9}" y2="-18" stroke="{BORDE}" stroke-width="2" opacity="0.5"/>' for k in range(12)) +
         # placa de los ojos (sensor) y cinta violeta
         f'<rect x="-48" y="-108" width="96" height="48" rx="5" fill="{VIO}" stroke="{VIOP}" stroke-width="2.5"/>' + ojo(-24) + ojo(24) + ceja + boca +
         f'<rect x="-56" y="-58" width="14" height="10" fill="{VIO}" opacity="0.85"/>'
         # antena con LED
         f'<line x1="30" y1="-138" x2="38" y2="-168" stroke="{TXT}" stroke-width="3.5" stroke-linecap="round"/>'
         f'<circle cx="38" cy="-174" r="9" fill="{led}" stroke="{TXT}" stroke-width="2.5"/>'
         f'<line x1="26" y1="-186" x2="22" y2="-194" stroke="{led}" stroke-width="3" stroke-linecap="round"/>'
         f'<line x1="38" y1="-190" x2="38" y2="-199" stroke="{led}" stroke-width="3" stroke-linecap="round"/>'
         f'<line x1="50" y1="-186" x2="55" y2="-194" stroke="{led}" stroke-width="3" stroke-linecap="round"/>'
         '</g>')
    return g


def nodo(x, y, r, titulo, sub, n, lado=-1):
    bx = x + lado * (r + 38)
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{LILA}" stroke="{VIO}" stroke-width="5"/>'
            f'<circle cx="{bx}" cy="{y}" r="26" fill="{VIO}"/>' + t(bx, y + 8, str(n), 22, '#FFFFFF', 'bold')
            + t(x, y - 2, titulo, 30, VIOP, 'bold') + t(x, y + 28, sub, 17, GRIS))

def burbuja(x, y, w, h, texto, tam=17):
    n = texto.count('\n') + 1
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="#FFFFFF" stroke="{TXT}" stroke-width="2.5"/>'
            + t(x + w / 2, y + h / 2 - (n - 1) * tam * .62 + tam * .35, texto, tam))


def marca(ok, x, y):
    if ok: return f'<circle cx="{x}" cy="{y}" r="15" fill="#1E9E5A"/><path d="M{x - 7} {y} L{x - 2} {y + 6} L{x + 8} {y - 6}" fill="none" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
    return f'<circle cx="{x}" cy="{y}" r="15" fill="#D43D3D"/><path d="M{x - 6} {y - 6} L{x + 6} {y + 6} M{x + 6} {y - 6} L{x - 6} {y + 6}" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round"/>'


# ---------------------------------------------------------------- Misión 1
def ciclo():
    c = nodo(450, 110, 92, 'SENTIR', 'sensores', 1) + nodo(735, 430, 92, 'DECIDIR', 'programa', 2, 1) + nodo(165, 430, 92, 'ACTUAR', 'motores', 3)
    c += flecha(535, 175, 672, 345) + flecha(640, 448, 262, 448) + flecha(225, 350, 368, 172)
    c += ton(450, 420, 0.95, 'feliz', -35, 10)
    c += t(690, 235, '«Hay una pared\na 10 cm»', 17, GRIS) + t(450, 492, '«Entonces giro»', 17, GRIS) + t(205, 235, 'Las ruedas\ngiran', 17, GRIS)
    c += t(450, 560, 'Y vuelta a empezar, muchas veces por segundo', 18, VIOP, 'bold')
    return svg(900, 585, c)


def robot_o_no():
    def tarjeta(x, titulo, dibujo, marcas, veredicto, color):
        s = (f'<rect x="{x}" y="20" width="270" height="440" rx="16" fill="#FFFFFF" stroke="{VIO}" stroke-width="3"/>'
             + t(x + 135, 58, titulo, 20, VIOP, 'bold') + f'<g transform="translate({x + 135} 150)">{dibujo}</g>')
        for i, (nombre, ok) in enumerate(zip(('Siente', 'Decide', 'Actúa'), marcas)):
            yy = 262 + i * 44
            s += t(x + 60, yy + 6, nombre, 19, TXT, 'normal', 'start') + marca(ok, x + 205, yy)
        s += f'<rect x="{x + 25}" y="392" width="220" height="46" rx="23" fill="{color}"/>' + t(x + 135, 422, veredicto, 19, '#FFFFFF', 'bold')
        return s
    auto = ('<rect x="-62" y="-14" width="124" height="34" rx="12" fill="#E23B3B" stroke="#1A1A1A" stroke-width="3"/>'
            '<path d="M-34 -14 L-20 -42 L26 -42 L40 -14 Z" fill="#BFE3F7" stroke="#1A1A1A" stroke-width="3" stroke-linejoin="round"/>'
            '<circle cx="-36" cy="24" r="17" fill="#2A2A30"/><circle cx="36" cy="24" r="17" fill="#2A2A30"/><circle cx="-36" cy="24" r="6" fill="#DADBE3"/><circle cx="36" cy="24" r="6" fill="#DADBE3"/>'
            '<line x1="44" y1="-14" x2="58" y2="-58" stroke="#1A1A1A" stroke-width="3"/><circle cx="58" cy="-60" r="4" fill="#1A1A1A"/>')
    luz = ('<path d="M-36 -20 Q-36 -64 0 -64 Q36 -64 36 -20 Z" fill="#FFD21F" stroke="#1A1A1A" stroke-width="3"/>'
           '<rect x="-44" y="-20" width="88" height="14" rx="5" fill="#DADBE3" stroke="#1A1A1A" stroke-width="3"/>'
           '<circle cx="0" cy="8" r="10" fill="#4A4E5E" stroke="#1A1A1A" stroke-width="3"/>'
           '<path d="M-20 30 Q0 44 20 30 M-32 44 Q0 64 32 44" fill="none" stroke="#6B33E6" stroke-width="3" stroke-linecap="round"/>')
    aspi = ('<ellipse cx="0" cy="18" rx="74" ry="12" fill="#000" opacity="0.12"/><ellipse cx="0" cy="0" rx="70" ry="30" fill="#3A3D4A" stroke="#1A1A1A" stroke-width="3"/>'
            '<ellipse cx="0" cy="-8" rx="70" ry="30" fill="#5B6072" stroke="#1A1A1A" stroke-width="3"/><ellipse cx="0" cy="-12" rx="26" ry="11" fill="#6B33E6"/>'
            '<circle cx="-44" cy="-4" r="5" fill="#1E9E5A"/><path d="M78 -30 Q92 -12 78 6 M90 -40 Q110 -12 90 16" fill="none" stroke="#6B33E6" stroke-width="3" stroke-linecap="round"/>')
    c = (tarjeta(20, 'Auto a control remoto', auto, (False, False, True), 'No es autónomo', '#D43D3D')
         + tarjeta(315, 'Luz con sensor', luz, (True, True, True), 'Automatismo', '#C98A00')
         + tarjeta(610, 'Aspiradora robot', aspi, (True, True, True), 'Autónomo', '#1E9E5A'))
    return svg(900, 480, c)


def anatomia():
    c = ton(450, 440, 1.9, 'feliz', 15, 15)
    def rotulo(x, y, w, titulo, sub, px, py, lado):
        bx = x if lado == 'izq' else x
        s = (f'<rect x="{bx}" y="{y}" width="{w}" height="78" rx="12" fill="{LILA}" stroke="{VIO}" stroke-width="2.5"/>'
             + t(bx + w / 2, y + 30, titulo, 19, VIOP, 'bold') + t(bx + w / 2, y + 58, sub, 16, GRIS))
        ox = bx + w if lado == 'izq' else bx
        return s + flecha(ox, y + 39, px, py, VIO, 3)
    c += rotulo(20, 40, 250, 'Antena con luz', 'te avisa qué está pensando', 372, 128, 'izq')
    c += rotulo(630, 40, 250, 'Ojos: sensor de distancia', 'con ellos SIENTE', 468, 262, 'der')
    c += rotulo(630, 190, 250, 'Cerebro: la placa Pico', 'dentro de la caja; aquí DECIDE', 552, 262, 'der')
    c += rotulo(20, 230, 250, 'Cuerpo de cartón', 'lo recortas tú con un molde', 340, 300, 'izq')
    c += rotulo(20, 400, 250, 'Ruedas y motores', 'con ellos ACTÚA', 318, 396, 'izq')
    c += rotulo(630, 400, 250, 'Pilas AA', 'la energía; van debajo', 490, 418, 'der')
    return svg(900, 500, c)


# ---------------------------------------------------------------- Misión 5
def pico_arriba():
    c = f'<rect x="330" y="70" width="240" height="560" rx="10" fill="#1F8A4C" stroke="#0E5A2E" stroke-width="4"/>'
    c += f'<rect x="405" y="40" width="90" height="70" rx="6" fill="#C9CCD6" stroke="{TXT}" stroke-width="3"/>'
    for i in range(20):
        yy = 96 + i * 27
        c += f'<rect x="338" y="{yy}" width="20" height="16" rx="3" fill="#F2C94C" stroke="#7A5C00" stroke-width="1.5"/><rect x="542" y="{yy}" width="20" height="16" rx="3" fill="#F2C94C" stroke="#7A5C00" stroke-width="1.5"/>'
    c += f'<rect x="398" y="300" width="104" height="104" rx="6" fill="#22242C" stroke="{TXT}" stroke-width="2"/>' + t(450, 358, 'chip', 17, '#DADBE3')
    c += f'<rect x="372" y="128" width="26" height="16" rx="3" fill="{AMA}" stroke="{TXT}" stroke-width="2"/>'
    c += ''.join(f'<line x1="{385 + dx}" y1="{120 + dy}" x2="{385 + dx * 1.9}" y2="{120 + dy * 1.9}" stroke="{AMA}" stroke-width="3" stroke-linecap="round"/>' for dx, dy in ((-16, -6), (0, -12), (16, -6)))
    c += f'<rect x="420" y="170" width="60" height="50" rx="6" fill="#F4F4F7" stroke="{TXT}" stroke-width="2.5"/><circle cx="450" cy="195" r="13" fill="#FFFFFF" stroke="{TXT}" stroke-width="2.5"/>'
    def rot(x, y, w, titulo, sub, px, py):
        s = (f'<rect x="{x}" y="{y}" width="{w}" height="84" rx="12" fill="{LILA}" stroke="{VIO}" stroke-width="2.5"/>'
             + t(x + w / 2, y + 32, titulo, 19, VIOP, 'bold') + t(x + w / 2, y + 60, sub, 15, GRIS))
        return s + flecha(x + w if x < 300 else x, y + 42, px, py, VIO, 3)
    c += rot(20, 30, 270, 'Conector USB', 'por aquí entran energía y programas', 402, 72)
    c += rot(20, 150, 270, 'LED', 'la lucecita que vas a encender', 368, 136)
    c += rot(610, 150, 270, 'Botón BOOTSEL', 'se usa una vez, para instalar', 484, 195)
    c += rot(610, 310, 270, 'El chip', 'aquí se ejecuta tu programa', 506, 352)
    c += rot(20, 400, 270, 'Pines (20 por lado)', 'aquí conectarás motores y sensores', 336, 442)
    c += t(450, 665, 'Dibujo de ayuda: no está a escala', 15, GRIS)
    return svg(900, 680, c)


def viaje():
    c = ''
    # computador
    c += f'<rect x="40" y="80" width="230" height="150" rx="10" fill="#22242C" stroke="{TXT}" stroke-width="3"/><rect x="54" y="94" width="202" height="122" fill="{LILA}"/>'
    c += ''.join(f'<rect x="68" y="{108 + i * 20}" width="{w}" height="9" rx="4" fill="{col}"/>' for i, (w, col) in enumerate(((120, VIO), (160, VIOP), (90, VIO), (140, VIOP), (70, VIO))))
    c += f'<path d="M20 232 L290 232 L310 262 L4 262 Z" fill="#C9CCD6" stroke="{TXT}" stroke-width="3" stroke-linejoin="round"/>'
    # cable
    c += f'<path d="M310 248 C380 248 380 160 450 160 S520 160 560 160" fill="none" stroke="{TXT}" stroke-width="7" stroke-linecap="round"/>'
    c += ''.join(f'<circle cx="{x}" cy="{y}" r="7" fill="{AMA}" stroke="{TXT}" stroke-width="2"/>' for x, y in ((362, 222), (408, 176), (468, 160), (520, 160)))
    # pico
    c += f'<rect x="560" y="120" width="230" height="84" rx="8" fill="#1F8A4C" stroke="#0E5A2E" stroke-width="4"/><rect x="540" y="142" width="34" height="40" rx="4" fill="#C9CCD6" stroke="{TXT}" stroke-width="2.5"/>'
    c += ''.join(f'<rect x="{584 + i * 20}" y="124" width="12" height="9" fill="#F2C94C"/><rect x="{584 + i * 20}" y="191" width="12" height="9" fill="#F2C94C"/>' for i in range(10))
    c += f'<rect x="660" y="146" width="44" height="34" rx="4" fill="#22242C"/><rect x="596" y="162" width="18" height="12" rx="3" fill="{AMA}" stroke="{TXT}" stroke-width="2"/>'
    c += ''.join(f'<line x1="{605 + dx}" y1="{156 + dy}" x2="{605 + dx * 1.6}" y2="{156 + dy * 1.6}" stroke="{AMA}" stroke-width="3" stroke-linecap="round"/>' for dx, dy in ((-12, -5), (0, -10), (12, -5)))
    for i, (x, tit, sub) in enumerate(((155, 'Escribes', 'el programa en Thonny'), (450, 'Viaja', 'por el cable USB'), (675, 'La Pico obedece', 'y el LED se enciende'))):
        c += insignia(x - 96, 324, i + 1)
        c += t(x - 62, 318, tit, 21, VIOP, 'bold', 'start') + t(x - 62, 346, sub, 16, GRIS, 'normal', 'start')
    return svg(900, 370, c)


def parpadeo():
    x0, y_on, y_off, paso = 90, 90, 190, 170
    c = t(40, y_on + 6, 'Encendido', 16, GRIS, 'normal', 'start') + t(40, y_off + 6, 'Apagado', 16, GRIS, 'normal', 'start')
    x0 = 150
    pts = [(x0, y_off)]
    for i in range(4):
        xa = x0 + i * paso
        est = y_on if i % 2 == 0 else y_off
        pts += [(xa, est), (xa + paso, est)]
        if i % 2 == 0:
            c += f'<rect x="{xa}" y="{y_on}" width="{paso}" height="{y_off - y_on}" fill="{AMA}" opacity="0.35"/>'
        c += t(xa + paso / 2, 242, '0,5 s', 17, VIOP, 'bold')
        c += f'<line x1="{xa}" y1="212" x2="{xa}" y2="222" stroke="{GRIS}" stroke-width="2"/>'
    pts.append((x0 + 4 * paso, y_off))
    c += f'<polyline points="{" ".join(f"{a},{b}" for a, b in pts)}" fill="none" stroke="{VIO}" stroke-width="5" stroke-linejoin="round"/>'
    c += flecha(x0, 212, x0 + 4 * paso + 30, 212, GRIS, 2) + t(x0 + 4 * paso + 34, 244, 'tiempo', 15, GRIS, 'normal', 'end')
    for i, txt in enumerate(('led.toggle()', 'led.toggle()', 'led.toggle()', 'led.toggle()')):
        xa = x0 + i * paso
        c += f'<line x1="{xa}" y1="72" x2="{xa}" y2="{y_on - 6}" stroke="{TXT}" stroke-width="2" stroke-dasharray="5 4"/>'
        c += f'<rect x="{xa - 71}" y="20" width="142" height="46" rx="8" fill="{LILA}" stroke="{VIO}" stroke-width="2"/>'
        c += f'<text x="{xa}" y="49" font-size="15" fill="{VIOP}" text-anchor="middle" font-family="Courier, monospace" font-weight="bold">{txt}</text>'
    c += t(x0 + paso / 2, 282, 'time.sleep(0.5) hace esperar al programa', 15, GRIS)
    return svg(900, 298, c)


# ---------------------------------------------------------------- bocetos y arte provisional
def bocetos():
    c = t(450, 44, 'Bocetos de Tón · para aprobar', 26, VIOP, 'bold')
    poses = (('Saluda', 'feliz', -55, 15, AMA), ('Duda', 'duda', 30, -70, '#2F7BE8'), ('Celebra', 'fiesta', -60, -60, AMA), ('Explica', 'serio', 10, -25, AMA))
    for i, (nombre, animo, bi, bd, led) in enumerate(poses):
        x = 125 + i * 217
        c += f'<rect x="{x - 100}" y="70" width="200" height="300" rx="14" fill="#FFFFFF" stroke="{VIO}" stroke-width="2"/>'
        c += ton(x, 310, 1.0, animo, bi, bd, led) + t(x, 352, nombre, 18, TXT, 'bold')
    c += t(450, 404, 'Caja de cartón kraft · ojos de sensor ultrasónico · cinta y placa violeta · brazos de cable rojo y azul · antena con LED', 15, GRIS)
    return svg(900, 425, c)


def portada():
    c = ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{VIO}" opacity="{o}"/>' for x, y, r, o in ((240, 380, 330, .22), (640, 250, 190, .18), (160, 980, 150, .14), (720, 900, 240, .16)))
    c += ''.join(f'<rect x="{x}" y="{y}" width="10" height="10" fill="{AMA}" opacity="0.8" transform="rotate(20 {x} {y})"/>' for x, y in ((120, 190), (760, 140), (690, 560), (90, 640), (800, 760), (330, 110), (560, 1040)))
    c += f'<ellipse cx="450" cy="960" rx="330" ry="46" fill="#000000" opacity="0.35"/>'
    c += ton(450, 950, 3.4, 'feliz', -55, 10)
    return svg(900, 1200, c, NOCHE)


def lamina(animo, bi, bd, led):
    c = ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{VIO}" opacity="{o}"/>' for x, y, r, o in ((700, 300, 300, .2), (200, 800, 260, .16)))
    c += ton(450, 880, 3.0, animo, bi, bd, led)
    return svg(900, 1165, c, NOCHE)


def retrato():
    return svg(600, 600, f'<rect width="600" height="600" fill="{LILA}"/>' + ton(300, 470, 2.3, 'feliz', -55, 15))


SALIDAS = {
    'parte1/diagramas/ciclo-sentir-decidir-actuar.svg': ciclo(),
    'parte1/diagramas/robot-o-no.svg': robot_o_no(),
    'parte2/diagramas/pico-desde-arriba.svg': pico_arriba(),
    'parte2/diagramas/viaje-del-programa.svg': viaje(),
    'parte2/diagramas/parpadeo.svg': parpadeo(),
    'arte/bocetos/bocetos-ton.svg': bocetos(),
    'arte/provisional/portada.svg': portada(),
    'arte/provisional/lamina-1.svg': lamina('feliz', -55, 15, AMA),
    'arte/provisional/lamina-2.svg': lamina('fiesta', -60, -60, AMA),
    'arte/provisional/retrato-ton.svg': retrato(),
}
for ruta, contenido in SALIDAS.items():
    p = RAIZ / ruta; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(contenido, encoding='utf-8')
print(len(SALIDAS), 'archivos')
