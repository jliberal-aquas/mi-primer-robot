#!/usr/bin/env python3
"""Diagramas de las misiones 2, 3, 4, 6 y 7, y la Pico en horizontal. Uso: python3 dibujar2.py <carpeta del libro>"""
import sys
from pathlib import Path
import dibujar as d
from dibujar import svg, t, flecha, ton, marca, VIO, VIOP, LILA, AMA, KRAFT, KRAFT2, BORDE, TXT, GRIS

RAIZ = Path(sys.argv[1])
VERDE, ROJO, AZUL = '#1F8A4C', '#E23B3B', '#2F7BE8'
MONO = 'font-family="Courier, monospace"'


def mono(x, y, s, tam=17, color=VIOP, ancla='middle', peso='bold'):
    tam = max(tam, 14.5)
    return f'<text x="{x}" y="{y}" font-size="{tam}" fill="{color}" text-anchor="{ancla}" font-weight="{peso}" {MONO}>{s}</text>'


def caja(x, y, w, h, relleno='#FFFFFF', borde=VIO, g=2.5, r=12):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{relleno}" stroke="{borde}" stroke-width="{g}"/>'


def pico_mini(x, y, w=150, h=56):
    """Pico tumbada, con el USB a la izquierda."""
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="{VERDE}" stroke="#0E5A2E" stroke-width="3"/>'
    s += f'<rect x="{x - 12}" y="{y + h / 2 - 13}" width="24" height="26" rx="3" fill="#C9CCD6" stroke="{TXT}" stroke-width="2"/>'
    n = int((w - 24) / 13)
    s += ''.join(f'<rect x="{x + 18 + i * 13}" y="{y + 3}" width="7" height="6" fill="#F2C94C"/><rect x="{x + 18 + i * 13}" y="{y + h - 9}" width="7" height="6" fill="#F2C94C"/>' for i in range(n))
    s += f'<rect x="{x + w * .52}" y="{y + h / 2 - 11}" width="26" height="22" rx="3" fill="#22242C"/>'
    s += f'<rect x="{x + 24}" y="{y + h / 2 - 5}" width="12" height="9" rx="2" fill="{AMA}" stroke="{TXT}" stroke-width="1.5"/>'
    s += f'<circle cx="{x + 52}" cy="{y + h / 2}" r="7" fill="#F4F4F7" stroke="{TXT}" stroke-width="2"/>'
    return s


def pila(x, y, w=92, h=30, color='#3A3D4A'):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{color}" stroke="{TXT}" stroke-width="2.5"/>'
            f'<rect x="{x + w}" y="{y + h / 2 - 6}" width="7" height="12" rx="2" fill="#C9CCD6" stroke="{TXT}" stroke-width="2"/>'
            f'<rect x="{x + w * .62}" y="{y}" width="{w * .38}" height="{h}" rx="6" fill="{AMA}" stroke="{TXT}" stroke-width="2.5"/>'
            + _signo(x + w * .81, y + h / 2, h * .32, True, TXT) + _signo(x + w * .2, y + h / 2, h * .32, False, '#FFFFFF'))


def _signo(cx, cy, r, mas, color):
    """Polaridad dibujada como símbolo (no como texto): + y − de la pila."""
    g = max(2.0, r * .38)
    s = f'<line x1="{cx - r:.1f}" y1="{cy:.1f}" x2="{cx + r:.1f}" y2="{cy:.1f}" stroke="{color}" stroke-width="{g:.1f}" stroke-linecap="round"/>'
    if mas: s += f'<line x1="{cx:.1f}" y1="{cy - r:.1f}" x2="{cx:.1f}" y2="{cy + r:.1f}" stroke="{color}" stroke-width="{g:.1f}" stroke-linecap="round"/>'
    return s


# ---------------------------------------------------------------- Misión 5 (rehecha en horizontal)
def pico_horizontal():
    x, y, w, h = 170, 150, 560, 190
    c = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{VERDE}" stroke="#0E5A2E" stroke-width="4"/>'
    c += f'<rect x="{x - 30}" y="{y + 55}" width="70" height="80" rx="6" fill="#C9CCD6" stroke="{TXT}" stroke-width="3"/>'
    for i in range(20):
        xx = x + 26 + i * 26.5
        c += f'<rect x="{xx:.0f}" y="{y + 8}" width="15" height="18" rx="3" fill="#F2C94C" stroke="#7A5C00" stroke-width="1.5"/><rect x="{xx:.0f}" y="{y + h - 26}" width="15" height="18" rx="3" fill="#F2C94C" stroke="#7A5C00" stroke-width="1.5"/>'
    c += f'<rect x="{x + 300}" y="{y + 50}" width="92" height="92" rx="6" fill="#22242C" stroke="{TXT}" stroke-width="2"/>' + t(x + 346, y + 102, 'chip', 17, '#DADBE3')
    c += f'<rect x="{x + 62}" y="{y + 74}" width="24" height="16" rx="3" fill="{AMA}" stroke="{TXT}" stroke-width="2"/>'
    c += ''.join(f'<line x1="{x + 74 + dx}" y1="{y + 68 + dy}" x2="{x + 74 + dx * 1.9}" y2="{y + 68 + dy * 1.9}" stroke="{AMA}" stroke-width="3" stroke-linecap="round"/>' for dx, dy in ((-14, -5), (0, -10), (14, -5)))
    c += f'<rect x="{x + 130}" y="{y + 68}" width="56" height="56" rx="6" fill="#F4F4F7" stroke="{TXT}" stroke-width="2.5"/><circle cx="{x + 158}" cy="{y + 96}" r="14" fill="#FFFFFF" stroke="{TXT}" stroke-width="2.5"/>'
    def num(cx, cy, n):
        return d.insignia(cx, cy, n, VIO, '#FFFFFF', '#FFFFFF')
    y = y - 110
    c = f'<g transform="translate(0 -110)">{c}</g>'
    c += num(110, y + 95, 1) + num(x + 74, y + 122, 2) + num(x + 220, y + 96, 3) + num(x + 420, y + 96, 4) + num(x + w + 30, y + 17, 5)
    items = (('Conector USB', 'entran energía y programas'), ('LED', 'la lucecita que vas a encender'), ('Botón BOOTSEL', 'se usa para instalar MicroPython'),
             ('El chip', 'aquí se ejecuta tu programa'), ('Pines: 20 por lado', 'aquí conectarás motores y sensores'))
    for k, (a, b) in enumerate(items):
        lx = 20 + (k % 2) * 450; ly = 280 + (k // 2) * 64
        c += num(lx + 20, ly + 12, k + 1) + t(lx + 54, ly + 6, a, 17, VIOP, 'bold', 'start') + t(lx + 54, ly + 30, b, 14.5, GRIS, 'normal', 'start')
    return svg(900, 462, c)


# ---------------------------------------------------------------- Misión 2
def piezas():
    COL = {'DECIDIR': VIO, 'ACTUAR': '#C0562B', 'SENTIR': '#1E7FB8', 'ENERGÍA': '#B8860B', 'CONECTAR': '#555555', 'CUERPO': '#7A5632'}
    def tarjeta(i, nombre, rol, dibujo):
        x = 10 + (i % 4) * 222; y = 12 + (i // 4) * 196
        s = caja(x, y, 214, 186, '#FFFFFF', COL[rol], 3)
        s += f'<g transform="translate({x + 107} {y + 62})">{dibujo}</g>'
        s += t(x + 107, y + 124, nombre, 15, TXT, 'bold')
        s += f'<rect x="{x + 42}" y="{y + 138}" width="130" height="40" rx="20" fill="{COL[rol]}"/>' + t(x + 107, y + 164, rol, 14.5, '#FFFFFF', 'bold')
        return s
    pico = pico_mini(-70, -26, 140, 52)
    cable = (f'<path d="M-60 10 C-20 -40 20 40 60 -10" fill="none" stroke="{TXT}" stroke-width="6" stroke-linecap="round"/>'
             f'<rect x="-78" y="0" width="22" height="18" rx="3" fill="#C9CCD6" stroke="{TXT}" stroke-width="2"/><rect x="56" y="-20" width="26" height="20" rx="3" fill="#C9CCD6" stroke="{TXT}" stroke-width="2"/>')
    proto = f'<rect x="-76" y="-34" width="152" height="68" rx="5" fill="#F7F5EF" stroke="{TXT}" stroke-width="2.5"/>' + ''.join(
        f'<circle cx="{-66 + cx * 9.4:.1f}" cy="{-24 + cy * 9.5 + (8 if cy > 2 else 0):.1f}" r="2" fill="#555"/>' for cx in range(15) for cy in range(6))
    cables = ''.join(f'<path d="M-64 {-20 + k * 16} C-20 {-50 + k * 22} 20 {30 - k * 8} 64 {-14 + k * 14}" fill="none" stroke="{col}" stroke-width="5" stroke-linecap="round"/>'
                     f'<rect x="-76" y="{-24 + k * 16}" width="14" height="8" fill="#22242C"/><rect x="62" y="{-18 + k * 14}" width="14" height="8" fill="#22242C"/>' for k, col in enumerate((ROJO, AZUL, AMA)))
    motor = (f'<rect x="-66" y="-20" width="100" height="40" rx="8" fill="{AMA}" stroke="{TXT}" stroke-width="2.5"/><rect x="34" y="-13" width="30" height="26" rx="6" fill="#DADBE3" stroke="{TXT}" stroke-width="2.5"/>'
             f'<rect x="-22" y="-34" width="14" height="16" fill="#FFFFFF" stroke="{TXT}" stroke-width="2"/><path d="M58 -6 C74 -20 80 -30 86 -40" fill="none" stroke="{ROJO}" stroke-width="3.5"/><path d="M58 6 C76 0 84 -8 92 -20" fill="none" stroke="{TXT}" stroke-width="3.5"/>')
    rueda = f'<circle cx="0" cy="0" r="40" fill="#2A2A30"/><circle cx="0" cy="0" r="25" fill="{AMA}" stroke="{TXT}" stroke-width="2.5"/><circle cx="0" cy="0" r="6" fill="#FFFFFF" stroke="{TXT}" stroke-width="2"/>' + ''.join(
        f'<line x1="0" y1="0" x2="{25 * __import__("math").cos(a):.1f}" y2="{25 * __import__("math").sin(a):.1f}" stroke="{TXT}" stroke-width="2"/>' for a in (0.5, 2.6, 4.7))
    driver = (f'<rect x="-52" y="-34" width="104" height="68" rx="5" fill="#C23B3B" stroke="{TXT}" stroke-width="2.5"/><rect x="-18" y="-14" width="36" height="28" rx="3" fill="#22242C"/>'
              + ''.join(f'<rect x="{-46 + k * 13}" y="-30" width="7" height="7" fill="#F2C94C"/><rect x="{-46 + k * 13}" y="23" width="7" height="7" fill="#F2C94C"/>' for k in range(8)))
    porta = f'<rect x="-70" y="-36" width="140" height="72" rx="6" fill="#22242C" stroke="{TXT}" stroke-width="2.5"/>' + ''.join(pila(-62, -30 + k * 22, 96, 18) for k in range(3)) + f'<rect x="48" y="-12" width="18" height="24" rx="3" fill="#FFFFFF" stroke="{TXT}" stroke-width="2"/><rect x="51" y="-9" width="12" height="9" fill="#1E9E5A"/>'
    diodo = (f'<line x1="-70" y1="0" x2="70" y2="0" stroke="#9A9CA8" stroke-width="5"/><rect x="-30" y="-15" width="60" height="30" rx="5" fill="#22242C" stroke="{TXT}" stroke-width="2"/>'
             f'<rect x="12" y="-15" width="10" height="30" fill="#DADBE3"/>')
    ojos = (f'<rect x="-66" y="-30" width="132" height="60" rx="5" fill="{VIO}" stroke="{VIOP}" stroke-width="2.5"/>' + ''.join(
        f'<circle cx="{cx}" cy="0" r="22" fill="#DADBE3" stroke="{TXT}" stroke-width="2.5"/><circle cx="{cx}" cy="0" r="14" fill="#4A4E5E"/>' for cx in (-34, 34)))
    linea = ''.join(f'<g transform="translate({dx} 0)"><rect x="-22" y="-34" width="44" height="68" rx="4" fill="{AZUL}" stroke="{TXT}" stroke-width="2.5"/>'
                    f'<circle cx="-9" cy="18" r="7" fill="#22242C"/><circle cx="9" cy="18" r="7" fill="#DCEBFF" stroke="{TXT}" stroke-width="1.5"/><rect x="-10" y="-24" width="20" height="14" fill="#F4F4F7" stroke="{TXT}" stroke-width="1.5"/></g>' for dx in (-50, 0, 50))
    carton = (f'<rect x="-74" y="-30" width="104" height="64" fill="{KRAFT}" stroke="{BORDE}" stroke-width="2.5"/>' + ''.join(f'<line x1="{-66 + k * 12}" y1="30" x2="{-60 + k * 12}" y2="30" stroke="{BORDE}" stroke-width="2"/>' for k in range(8))
              + f'<circle cx="46" cy="6" r="30" fill="{LILA}" stroke="{VIO}" stroke-width="3"/><circle cx="46" cy="6" r="13" fill="#FFFFFF" stroke="{VIO}" stroke-width="3"/>')
    lista = (('Pico 2 W con pines', 'DECIDIR', pico), ('Cable USB de datos', 'CONECTAR', cable), ('Protoboard', 'CONECTAR', proto), ('Cables con punta', 'CONECTAR', cables),
             ('2 motores con cables', 'ACTUAR', motor), ('2 ruedas', 'ACTUAR', rueda), ('Controlador DRV8833', 'ACTUAR', driver), ('Portapilas 3 AA', 'ENERGÍA', porta),
             ('1 diodo', 'ENERGÍA', diodo), ('Sensor de distancia', 'SENTIR', ojos), ('3 sensores de línea', 'SENTIR', linea), ('Cartón y cinta', 'CUERPO', carton))
    return svg(900, 602, ''.join(tarjeta(i, *p) for i, p in enumerate(lista)))


def protoboard():
    x0, y0, paso = 130, 70, 22
    c = caja(x0 - 26, y0 - 30, 30 * paso + 30, 370, '#F7F5EF', TXT, 3, 10)
    filas = [0, 1, 3, 4, 5, 6, 7, 9, 10, 11, 12, 13, 15, 16]
    ys = {f: y0 + f * 19.5 for f in filas}
    # rieles
    for f, col in ((0, ROJO), (1, AZUL), (15, ROJO), (16, AZUL)):
        c += f'<line x1="{x0 - 8}" y1="{ys[f]}" x2="{x0 + 29 * paso + 8}" y2="{ys[f]}" stroke="{col}" stroke-width="9" opacity="0.28" stroke-linecap="round"/>'
    # un grupo de 5 resaltado
    c += f'<rect x="{x0 + 8 * paso - 9}" y="{ys[3] - 9}" width="18" height="{ys[7] - ys[3] + 18}" rx="9" fill="{VIO}" opacity="0.35"/>'
    c += f'<rect x="{x0 + 20 * paso - 9}" y="{ys[9] - 9}" width="18" height="{ys[13] - ys[9] + 18}" rx="9" fill="{VIO}" opacity="0.35"/>'
    c += f'<rect x="{x0 - 14}" y="{ys[7] + 9}" width="{29 * paso + 28}" height="{ys[9] - ys[7] - 18}" rx="4" fill="#DAD6CA"/>'
    for f in filas:
        for k in range(30):
            c += f'<circle cx="{x0 + k * paso}" cy="{ys[f]:.1f}" r="3.6" fill="#3A3D4A"/>'
    for bx, tit, sub, px, py in ((20, '5 agujeros unidos', 'son un solo cable', x0 + 8 * paso, ys[7] + 8), (315, 'Canal del medio', 'separa las mitades', 450, ys[9] - 12), (610, 'Rieles largos', 'reparten la energía', 700, ys[16] + 8)):
        c += caja(bx, 425, 270, 100, LILA) + t(bx + 135, 466, tit, 25, VIOP, 'bold') + t(bx + 135, 502, sub, 21, GRIS) + flecha(bx + 135, 425, px, py, VIO, 4)
    return svg(900, 540, c)


# ---------------------------------------------------------------- Misión 3
def circuito():
    def lazo(x, cerrado):
        s = caja(x, 20, 410, 330, '#FFFFFF', VIO if cerrado else GRIS)
        col = VIO if cerrado else '#9A9CA8'
        s += f'<path d="M{x + 95} 250 L{x + 60} 250 L{x + 60} 90 L{x + 175} 90" fill="none" stroke="{col}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/>'
        s += f'<path d="M{x + 235} 90 L{x + 350} 90 L{x + 350} 250 L{x + 195} 250" fill="none" stroke="{col}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/>'
        if not cerrado:
            s += f'<rect x="{x + 328}" y="150" width="44" height="44" fill="#FFFFFF"/><line x1="{x + 350}" y1="150" x2="{x + 372}" y2="130" stroke="{col}" stroke-width="6" stroke-linecap="round"/>'
        s += pila(x + 95, 235, 100, 30)
        led_col = AMA if cerrado else '#E5E5EA'
        s += f'<circle cx="{x + 205}" cy="90" r="30" fill="{led_col}" stroke="{TXT}" stroke-width="3"/>'
        if cerrado:
            s += ''.join(f'<line x1="{x + 205 + dx}" y1="{90 + dy}" x2="{x + 205 + dx * 1.5}" y2="{90 + dy * 1.5}" stroke="{AMA}" stroke-width="4" stroke-linecap="round"/>' for dx, dy in ((-34, -22), (0, -40), (34, -22)))
            # corriente convencional: sale del + (derecha de la pila), sube por la derecha, cruza la luz y vuelve al − por la izquierda
            s += flecha(x + 290, 250, x + 340, 250, '#D43D3D', 4) + flecha(x + 350, 220, x + 350, 140, '#D43D3D', 4)
            s += flecha(x + 300, 90, x + 250, 90, '#D43D3D', 4) + flecha(x + 60, 130, x + 60, 220, '#D43D3D', 4)
            s += t(x + 205, 160, 'corriente: del + al −', 15, '#D43D3D', 'bold')
        s += t(x + 205, 310, 'Circuito cerrado: la luz enciende' if cerrado else 'Circuito abierto: no pasa nada', 18, VIOP if cerrado else GRIS, 'bold')
        return s
    return svg(900, 370, lazo(25, True) + lazo(465, False))


def pilas_suma():
    c = t(450, 26, 'Lo que cuenta es el voltaje más alto: pilas recién compradas o recién cargadas', 16, VIOP, 'bold')
    x0, esc = 530, 50
    filas = (('3 alcalinas', 'unos 1,6 V cada una', 4.8, True, 3, '#3A3D4A'), ('3 recargables', 'unos 1,4 V cada una', 4.2, True, 3, '#1E7FB8'),
             ('4 recargables', 'unos 1,4 V cada una', 5.6, False, 4, '#1E7FB8'), ('4 alcalinas', 'unos 1,6 V cada una', 6.4, False, 4, '#3A3D4A'))
    for i, (nombre, suma, v, ok, n, col) in enumerate(filas):
        y = 70 + i * 74
        c += t(20, y + 2, nombre, 18, TXT, 'bold', 'start') + t(20, y + 28, suma, 14.5, GRIS, 'normal', 'start')
        c += ''.join(pila(170 + k * 66, y - 12, 50, 22, col) for k in range(n))
        c += f'<rect x="{x0}" y="{y - 18}" width="{v * esc:.0f}" height="40" rx="6" fill="{"#1E9E5A" if ok else "#D43D3D"}"/>'
        c += t(x0 + 16, y + 8, f'unos {str(v).replace(".", ",")} V', 16, '#FFFFFF', 'bold', 'start') + marca(ok, x0 - 34, y + 1)
    xl = x0 + 5 * esc
    c += f'<line x1="{xl}" y1="44" x2="{xl}" y2="340" stroke="{TXT}" stroke-width="3" stroke-dasharray="8 6"/>'
    c += t(xl - 8, 362, 'Rango de la placa: hasta 5 V', 16, TXT, 'bold', 'end')
    c += t(450, 392, 'Valores típicos aproximados. Tón usa 3 pilas: nunca 4.', 15, GRIS)
    return svg(900, 410, c)


def bootsel():
    c = ''
    pasos = (('Aprieta BOOTSEL', 'y no lo sueltes'), ('Enchufa el cable', 'sin soltar el botón'), ('Suelta', 'aparece un disco nuevo'))
    for i, (a, b) in enumerate(pasos):
        x = 20 + i * 295
        c += caja(x, 20, 270, 290, '#FFFFFF')
        c += f'<circle cx="{x + 38}" cy="58" r="26" fill="{VIO}"/>' + t(x + 38, 66, str(i + 1), 22, '#FFFFFF', 'bold')
        c += pico_mini(x + 80, 120, 150, 56)
        if i >= 1:
            c += f'<path d="M{x + 68} 148 C{x + 30} 148 {x + 40} 200 {x + 10} 205" fill="none" stroke="{TXT}" stroke-width="6" stroke-linecap="round"/>'
        if i <= 1:
            c += f'<circle cx="{x + 132}" cy="148" r="20" fill="{AMA}" opacity="0.55"/><path d="M{x + 132} 148 L{x + 150} 100 L{x + 170} 108 Z" fill="{KRAFT}" stroke="{BORDE}" stroke-width="2.5" stroke-linejoin="round"/>'
        else:
            c += f'<rect x="{x + 146}" y="68" width="112" height="46" rx="6" fill="{LILA}" stroke="{VIO}" stroke-width="2.5"/><rect x="{x + 154}" y="81" width="28" height="20" rx="3" fill="#C9CCD6" stroke="{TXT}" stroke-width="2"/>'
            c += t(x + 220, 96, 'disco', 14.5, VIOP, 'bold')
        c += t(x + 135, 240, a, 20, VIOP, 'bold') + t(x + 135, 268, b, 16, GRIS)
    return svg(900, 330, c)


def thonny_limpio():
    """Ventana de Thonny esquemática, con cuatro rótulos numerados debajo para no tapar el dibujo."""
    c = caja(110, 16, 680, 410, '#FFFFFF', TXT, 3, 10)
    c += f'<rect x="111.5" y="17.5" width="677" height="42" rx="9" fill="#E5E5EA"/>' + t(140, 43, 'Thonny', 15, TXT, 'bold', 'start')
    c += ''.join(f'<rect x="{140 + k * 36}" y="68" width="24" height="24" rx="4" fill="#DADBE3"/>' for k in range(2))
    c += f'<circle cx="250" cy="80" r="15" fill="#1E9E5A"/><path d="M245 72 L259 80 L245 88 Z" fill="#FFFFFF"/><rect x="290" y="66" width="28" height="28" rx="5" fill="#D43D3D"/><rect x="298" y="74" width="12" height="12" fill="#FFFFFF"/>'
    c += f'<rect x="126" y="106" width="648" height="160" fill="{LILA}"/>' + ''.join(f'<rect x="146" y="{124 + k * 24}" width="{w}" height="10" rx="5" fill="{col}"/>' for k, (w, col) in enumerate(((220, VIO), (300, VIOP), (160, VIO), (260, VIOP), (120, VIO))))
    c += f'<rect x="126" y="274" width="648" height="96" fill="#0B0714"/>' + mono(146, 306, 'MicroPython v1.xx ...', 15, '#D7C4FF', 'start', 'normal') + mono(146, 340, '&gt;&gt;&gt;', 17, '#FFFFFF', 'start')
    c += f'<rect x="560" y="378" width="214" height="40" rx="6" fill="{AMA}"/>' + t(667, 403, 'MicroPython · Pico', 14.5, TXT, 'bold')
    c += d.insignia(366, 80, 1) + d.insignia(730, 186, 2) + d.insignia(730, 322, 3) + d.insignia(522, 398, 4)
    textos = (('Botones', 'verde ejecuta, rojo detiene'), ('Editor', 'aquí escribes el programa'), ('Consola', 'aquí responde la Pico'), ('Esquina', 'aquí eliges la Pico'))
    for i, (a, b) in enumerate(textos):
        x, y = 12 + (i % 2) * 446, 446 + (i // 2) * 96
        c += caja(x, y, 430, 80, LILA) + d.insignia(x + 38, y + 40, i + 1) + t(x + 76, y + 34, a, 17, VIOP, 'bold', 'start') + t(x + 76, y + 60, b, 14.5, GRIS, 'normal', 'start')
    return svg(900, 640, c)

# ---------------------------------------------------------------- Misión 6
def variables():
    c = ''
    for i, (nombre, valor, nota) in enumerate((('veces', '3', 'un número entero'), ('pausa', '0.2', 'un número con decimales'), ('nombre', '"Tón"', 'un texto, entre comillas'))):
        x = 60 + i * 280
        c += f'<path d="M{x} 120 L{x + 26} 92 L{x + 226} 92 L{x + 200} 120 Z" fill="{KRAFT2}" stroke="{BORDE}" stroke-width="3" stroke-linejoin="round"/>'
        c += f'<rect x="{x}" y="120" width="200" height="130" fill="{KRAFT}" stroke="{BORDE}" stroke-width="3"/>'
        c += f'<path d="M{x + 200} 120 L{x + 226} 92 L{x + 226} 222 L{x + 200} 250 Z" fill="{KRAFT2}" stroke="{BORDE}" stroke-width="3" stroke-linejoin="round"/>'
        c += f'<rect x="{x + 30}" y="150" width="140" height="40" rx="6" fill="#FFFFFF" stroke="{VIO}" stroke-width="2.5"/>' + mono(x + 100, 177, nombre, 20)
        c += f'<circle cx="{x + 113}" cy="56" r="40" fill="{AMA}" stroke="{TXT}" stroke-width="3"/>' + mono(x + 113, 63, valor, 20, TXT)
        c += flecha(x + 113, 100, x + 113, 132, TXT, 3)
        c += t(x + 100, 225, 'la etiqueta', 14, BORDE) + t(x + 113, 285, nota, 15, GRIS)
    return svg(900, 305, c)


def vueltas():
    import math
    c = f'<ellipse cx="250" cy="170" rx="190" ry="120" fill="none" stroke="{LILA}" stroke-width="44"/><ellipse cx="250" cy="170" rx="190" ry="120" fill="none" stroke="{VIO}" stroke-width="3" stroke-dasharray="10 8"/>'
    for k, ang in enumerate((-90, 30, 150)):
        a = math.radians(ang); x = 250 + 190 * math.cos(a); y = 170 + 120 * math.sin(a)
        c += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="34" fill="{VIO}"/>' + mono(x, y + 6, f'i={k}', 16, '#FFFFFF')
    c += ton(250, 240, 0.72, 'corre')
    c += t(250, 340, 'Tres vueltas a la pista', 18, VIOP, 'bold')
    c += caja(500, 30, 380, 280, '#FFFFFF')
    c += mono(520, 68, 'for i in range(3):', 19, VIOP, 'start')
    for k in range(3):
        y = 100 + k * 64
        c += f'<rect x="520" y="{y}" width="340" height="52" rx="8" fill="{LILA}"/>' + t(540, y + 32, f'Vuelta {k + 1}', 17, TXT, 'bold', 'start') + mono(700, y + 32, f'i vale {k}', 17, VIOP, 'start')
    c += t(690, 336, 'range(3) cuenta 0, 1, 2: empieza en cero', 15, GRIS)
    return svg(900, 350, c)


# ---------------------------------------------------------------- Misión 7
def decision():
    c = caja(330, 14, 240, 54, AMA, TXT) + mono(450, 48, 'distancia = 8', 19, TXT)
    c += flecha(450, 68, 450, 104, TXT, 3)
    c += f'<polygon points="450,108 640,190 450,272 260,190" fill="{LILA}" stroke="{VIO}" stroke-width="4"/>' + mono(450, 186, '¿distancia', 19) + mono(450, 212, '&lt; 10?', 19)
    c += flecha(260, 190, 150, 190, '#1E9E5A', 4) + flecha(640, 190, 750, 190, '#D43D3D', 4)
    c += t(205, 176, 'Sí', 19, '#1E9E5A', 'bold') + t(695, 176, 'No', 19, '#D43D3D', 'bold')
    c += caja(20, 240, 260, 110, '#FFFFFF', '#1E9E5A', 3) + mono(150, 276, 'led.on()', 19) + t(150, 306, 'Muy cerca: aviso', 16, GRIS) + f'<circle cx="150" cy="330" r="9" fill="{AMA}" stroke="{TXT}" stroke-width="2"/>'
    c += caja(620, 240, 260, 110, '#FFFFFF', '#D43D3D', 3) + mono(750, 276, 'led.off()', 19) + t(750, 306, 'Lejos: sigo tranquilo', 16, GRIS) + f'<circle cx="750" cy="330" r="9" fill="#E5E5EA" stroke="{TXT}" stroke-width="2"/>'
    c += flecha(150, 196, 150, 238, '#1E9E5A', 4) + flecha(750, 196, 750, 238, '#D43D3D', 4)
    c += t(450, 330, 'Solo se ejecuta uno de los dos caminos', 16, VIOP, 'bold')
    return svg(900, 365, c)


def maquina():
    c = ''
    c += caja(40, 40, 190, 52, AMA, TXT) + mono(135, 73, 'veces = 3', 18, TXT)
    c += caja(40, 118, 190, 52, AMA, TXT) + mono(135, 151, 'pausa = 0.2', 18, TXT)
    c += flecha(230, 66, 318, 108, TXT, 3) + flecha(230, 144, 318, 132, TXT, 3)
    c += f'<rect x="320" y="50" width="260" height="150" rx="18" fill="{VIO}" stroke="{VIOP}" stroke-width="4"/>'
    c += f'<circle cx="372" cy="100" r="24" fill="#DADBE3" stroke="{TXT}" stroke-width="3"/><circle cx="372" cy="100" r="7" fill="{TXT}"/>'
    c += ''.join(f'<rect x="{367 + dx}" y="{95 + dy}" width="10" height="10" fill="#DADBE3" stroke="{TXT}" stroke-width="2"/>' for dx, dy in ((0, -30), (0, 30), (-30, 0), (30, 0)))
    c += mono(482, 112, 'parpadear', 22, '#FFFFFF') + t(482, 150, 'la función', 15, '#D7C4FF')
    c += f'<rect x="300" y="200" width="300" height="16" rx="6" fill="{VIOP}"/>'
    c += flecha(580, 125, 656, 125, TXT, 3)
    for k in range(3):
        x = 700 + k * 62
        c += f'<circle cx="{x}" cy="125" r="20" fill="{AMA}" stroke="{TXT}" stroke-width="3"/>' + ''.join(
            f'<line x1="{x + dx}" y1="{125 + dy}" x2="{x + dx * 1.45}" y2="{125 + dy * 1.45}" stroke="{AMA}" stroke-width="3.5" stroke-linecap="round"/>' for dx, dy in ((-20, -18), (0, -27), (20, -18)))
    c += t(135, 205, 'Lo que le das', 16, GRIS) + t(762, 205, 'Lo que hace', 16, GRIS)
    c += t(450, 262, 'Una función es una máquina con nombre: le das datos y hace su trabajo', 16, VIOP, 'bold')
    return svg(900, 280, c)


def retrato_pico():
    return svg(600, 600, f'<rect width="600" height="600" fill="{LILA}"/><g transform="rotate(-12 300 300)">' + pico_mini(110, 228, 400, 144) + '</g>')


SALIDAS = {
    'arte/provisional/retrato-pico.svg': retrato_pico(),
    'parte2/diagramas/pico-desde-arriba.svg': pico_horizontal(),
    'parte1/diagramas/piezas.svg': piezas(),
    'parte1/diagramas/protoboard.svg': protoboard(),
    'parte1/diagramas/circuito.svg': circuito(),
    'parte1/diagramas/pilas-suma.svg': pilas_suma(),
    'parte2/diagramas/bootsel.svg': bootsel(),
    'parte2/diagramas/thonny-ventana.svg': thonny_limpio(),
    'parte2/diagramas/vueltas-for.svg': vueltas(),
    'parte2/diagramas/decision-if.svg': decision(),
    'parte2/diagramas/funcion-maquina.svg': maquina(),
}
for ruta, contenido in SALIDAS.items():
    p = RAIZ / ruta; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(contenido, encoding='utf-8')
print(len(SALIDAS), 'archivos')
