#!/usr/bin/env python3
"""Parte 1 en profundidad: sistemas de un robot, tipos, lazo abierto y cerrado, y cada pieza por dentro.
Uso: python3 dibujar6.py <carpeta del libro>"""
import math, sys
from pathlib import Path
import dibujar as d
from dibujar import svg, t, flecha, ton, marca, VIO, VIOP, LILA, AMA, KRAFT, KRAFT2, BORDE, TXT, GRIS
from dibujar2 import caja, mono, pila, pico_mini, VERDE, ROJO, AZUL

RAIZ = Path(sys.argv[1])
OK, MAL, NAR, COBRE = '#1E9E5A', '#D43D3D', '#E8862A', '#D98A4E'


def engranaje(cx, cy, r, dientes, color, giro=0):
    pts = []
    for i in range(dientes * 2):
        a = math.radians(giro + i * 180 / dientes); rr = r if i % 2 == 0 else r - max(5, r * 0.16)
        for da in (-0.5, 0.5):
            aa = a + math.radians(da * 180 / dientes * 0.55)
            pts.append(f'{cx + rr * math.cos(aa):.1f},{cy + rr * math.sin(aa):.1f}')
    return f'<polygon points="{" ".join(pts)}" fill="{color}" stroke="{TXT}" stroke-width="2.5" stroke-linejoin="round"/><circle cx="{cx}" cy="{cy}" r="{max(5, r * 0.16):.0f}" fill="#FFFFFF" stroke="{TXT}" stroke-width="2.5"/>'


# ---------------------------------------------------------------- Misión 1
def sistemas():
    familias = (('Cuerpo', 'sostiene todo y rueda', 'chasis de cartón, patín', 'MECÁNICA', '#7A5632'),
                ('Músculos', 'convierten electricidad en giro', 'motores, engranajes, ruedas', 'MECÁNICA Y ELECTRICIDAD', '#C0562B'),
                ('Energía', 'alimenta todo', '3 pilas AA, interruptor, diodo', 'ELECTRICIDAD', '#B8860B'),
                ('Nervios', 'llevan energía y señales', 'cables, protoboard, DRV8833', 'ELECTRÓNICA', '#555555'),
                ('Sentidos', 'miden el mundo', 'sensor de distancia y de línea', 'ELECTRÓNICA', '#1E7FB8'),
                ('Cerebro', 'ejecuta el programa', 'la Pico 2 W', 'PROGRAMACIÓN', VIO))
    c = ''
    for k, (titulo, hace, piezas_, ciencia, color) in enumerate(familias):
        x = 14 + (k % 3) * 296; y = 14 + (k // 3) * 166
        c += caja(x, y, 280, 150, '#FFFFFF', color, 3) + t(x + 140, y + 34, titulo, 19, color, 'bold') + t(x + 140, y + 62, hace, 14, TXT)
        c += t(x + 140, y + 86, piezas_, 13, GRIS)
        c += f'<rect x="{x + 30}" y="{y + 106}" width="220" height="28" rx="14" fill="{color}"/>' + t(x + 140, y + 125, ciencia, 13, '#FFFFFF', 'bold')
    return svg(900, 348, c)


def tipos():
    def tarjeta(i, nombre, siente, actua, dibujo):
        x = 20 + i * 220
        s = caja(x, 14, 200, 290, '#FFFFFF') + f'<g transform="translate({x + 100} 100)">{dibujo}</g>' + t(x + 100, 190, nombre, 17, VIOP, 'bold')
        return s + t(x + 100, 220, 'Siente:', 13, GRIS, 'bold') + t(x + 100, 238, siente, 13, TXT) + t(x + 100, 264, 'Actúa:', 13, GRIS, 'bold') + t(x + 100, 282, actua, 13, TXT)
    brazo = (f'<rect x="-40" y="40" width="80" height="16" rx="4" fill="#3A3D4A"/><line x1="0" y1="40" x2="-18" y2="-6" stroke="{NAR}" stroke-width="14" stroke-linecap="round"/>'
             f'<line x1="-18" y1="-6" x2="26" y2="-40" stroke="{NAR}" stroke-width="12" stroke-linecap="round"/><circle cx="-18" cy="-6" r="9" fill="#DADBE3" stroke="{TXT}" stroke-width="2.5"/>'
             f'<path d="M26 -40 l16 -6 M26 -40 l12 12" stroke="{TXT}" stroke-width="5" stroke-linecap="round"/>')
    aspi = (f'<ellipse cx="0" cy="18" rx="70" ry="26" fill="#3A3D4A" stroke="{TXT}" stroke-width="3"/><ellipse cx="0" cy="8" rx="70" ry="26" fill="#5B6072" stroke="{TXT}" stroke-width="3"/><ellipse cx="0" cy="4" rx="24" ry="9" fill="{VIO}"/>')
    rover = (f'<rect x="-50" y="-10" width="100" height="30" rx="6" fill="#DADBE3" stroke="{TXT}" stroke-width="3"/>' + ''.join(f'<circle cx="{x}" cy="34" r="15" fill="#2A2A30"/><circle cx="{x}" cy="34" r="5" fill="#DADBE3"/>' for x in (-40, 0, 40))
             + f'<line x1="20" y1="-10" x2="20" y2="-44" stroke="{TXT}" stroke-width="4"/><rect x="6" y="-58" width="30" height="16" rx="3" fill="#3A3D4A" stroke="{TXT}" stroke-width="2"/><rect x="-46" y="-26" width="44" height="12" fill="{AZUL}" stroke="{TXT}" stroke-width="2"/>')
    dron = (f'<rect x="-22" y="-8" width="44" height="22" rx="8" fill="#3A3D4A" stroke="{TXT}" stroke-width="3"/><line x1="-60" y1="-14" x2="60" y2="-14" stroke="{TXT}" stroke-width="5"/>'
            + ''.join(f'<ellipse cx="{x}" cy="-22" rx="26" ry="5" fill="#DADBE3" stroke="{TXT}" stroke-width="2"/>' for x in (-60, 60)) + f'<circle cx="0" cy="18" r="7" fill="{VIO}"/>')
    c = (tarjeta(0, 'Brazo de fábrica', 'posición de cada codo', 'motores en las uniones', brazo) + tarjeta(1, 'Aspiradora', 'choques y desniveles', 'ruedas y cepillos', aspi)
         + tarjeta(2, 'Explorador espacial', 'cámaras e inclinación', 'seis ruedas', rover) + tarjeta(3, 'Dron', 'giro y altura', 'cuatro hélices', dron))
    return svg(900, 320, c)


def lazos():
    def fila(y, titulo, color, cajas, vuelta):
        s = t(450, y, titulo, 18, color, 'bold')
        n = len(cajas); w = 190; esp = (860 - n * w) / (n - 1); xs = [20 + i * (w + esp) for i in range(n)]
        for i, (a, b) in enumerate(cajas):
            s += caja(xs[i], y + 18, w, 70, LILA if i else AMA, color if i else TXT, 3) + t(xs[i] + w / 2, y + 46, a, 16, TXT, 'bold') + t(xs[i] + w / 2, y + 70, b, 13, GRIS)
            if i < n - 1: s += flecha(xs[i] + w, y + 53, xs[i + 1], y + 53, color, 4)
        if vuelta:
            s += f'<path d="M{xs[-1] + w / 2} {y + 88} L{xs[-1] + w / 2} {y + 128} L{xs[1] + w / 2} {y + 128}" fill="none" stroke="{color}" stroke-width="4" stroke-dasharray="8 6"/>' + flecha(xs[1] + w / 2, y + 128, xs[1] + w / 2, y + 90, color, 4)
            s += t((xs[1] + xs[-1] + w) / 2, y + 150, 'mide el resultado y corrige', 14, color, 'bold')
        return s
    c = fila(30, 'Lazo abierto: ordenar y confiar', MAL, (('Programa', '«avanza 2 segundos»'), ('Motores', 'giran'), ('Resultado', '¿llegó? no se sabe')), False)
    c += fila(180, 'Lazo cerrado: ordenar, medir y corregir', OK, (('Programa', '«acércate a 20 cm»'), ('Motores', 'giran'), ('Sensor', 'mide la distancia')), True)
    return svg(900, 350, c)


def milisegundos():
    c = t(450, 32, 'Un segundo en la vida de Tón', 18, VIOP, 'bold') + f'<line x1="40" y1="150" x2="860" y2="150" stroke="{TXT}" stroke-width="3"/>'
    for i in range(20):
        x = 50 + i * 41
        for k, col in enumerate(('#1E7FB8', VIO, '#C0562B')):
            c += f'<rect x="{x + k * 12}" y="{96}" width="10" height="50" rx="2" fill="{col}"/>'
    c += ''.join(f'<line x1="{50 + k * 205}" y1="150" x2="{50 + k * 205}" y2="164" stroke="{TXT}" stroke-width="2.5"/>' + t(50 + k * 205, 184, f'{k * 0.25:.2f} s'.replace('.', ','), 14, GRIS) for k in range(5))
    for k, (col, nombre) in enumerate((('#1E7FB8', 'sentir'), (VIO, 'decidir'), ('#C0562B', 'actuar'))):
        c += f'<rect x="{300 + k * 120}" y="212" width="16" height="16" rx="3" fill="{col}"/>' + t(322 + k * 120, 226, nombre, 15, TXT, 'normal', 'start')
    c += t(450, 262, 'Ejemplo con veinte ciclos por segundo. El número real de tu Tón se mide en la Misión 17', 15, GRIS)
    return svg(900, 280, c)


# ---------------------------------------------------------------- Misión 2
def chip():
    c = f'<rect x="40" y="60" width="240" height="200" rx="10" fill="#22242C" stroke="{TXT}" stroke-width="3"/>' + ''.join(
        f'<rect x="{56 + k * 22}" y="44" width="10" height="18" fill="#C9CCD6"/><rect x="{56 + k * 22}" y="258" width="10" height="18" fill="#C9CCD6"/>' for k in range(10))
    c += t(160, 150, 'el chip', 22, '#FFFFFF', 'bold') + t(160, 178, 'del tamaño de una uña', 14, '#DADBE3')
    c += flecha(290, 160, 380, 160, VIO, 5) + t(335, 140, 'con lupa', 14, VIOP, 'bold')
    c += caja(390, 40, 490, 240, LILA)
    for i in range(8):
        for j in range(4):
            x, y = 416 + i * 56, 66 + j * 50; on = (i * 3 + j * 5) % 3 == 0
            c += f'<rect x="{x}" y="{y}" width="40" height="30" rx="5" fill="{AMA if on else "#FFFFFF"}" stroke="{TXT}" stroke-width="2"/>' + mono(x + 20, y + 21, '1' if on else '0', 16, TXT)
    c += t(635, 300, 'Millones de interruptores diminutos: encendido es 1, apagado es 0', 15, GRIS)
    return svg(900, 320, c)


def usb():
    c = f'<rect x="100" y="60" width="700" height="150" rx="75" fill="#3A3D4A"/>'
    filas = ((ROJO, 'energía +', '5 voltios'), ('#FFFFFF', 'datos', 'los programas viajan por aquí'), ('#3FB36B', 'datos', 'y por aquí'), (TXT, 'energía −', 'el regreso'))
    for i, (col, a, b) in enumerate(filas):
        y = 84 + i * 30
        c += f'<line x1="150" y1="{y}" x2="750" y2="{y}" stroke="{col}" stroke-width="12" stroke-linecap="round"/>'
        c += t(40, y + 5, a, 14, TXT, 'bold', 'start') if False else ''
    for i, (col, a, b) in enumerate(filas):
        y = 262 + i * 30
        c += f'<line x1="150" y1="{y - 5}" x2="210" y2="{y - 5}" stroke="{col}" stroke-width="10" stroke-linecap="round"/><rect x="146" y="{y - 12}" width="68" height="14" rx="7" fill="none" stroke="{TXT}" stroke-width="1"/>'
        c += t(230, y, a, 15, TXT, 'bold', 'start') + t(340, y, b, 14, GRIS, 'normal', 'start')
    c += t(450, 40, 'Un cable USB de datos por dentro: cuatro cables', 18, VIOP, 'bold')
    c += caja(580, 240, 300, 110, '#FFFFFF', MAL, 3) + t(730, 272, 'Cable de solo carga', 16, MAL, 'bold') + t(730, 298, 'Le faltan los dos del medio.', 14, TXT) + t(730, 320, 'Enciende la Pico, pero el', 14, TXT) + t(730, 340, 'computador nunca la ve.', 14, TXT)
    return svg(900, 372, c)


def motor():
    c = t(450, 30, 'Un motor de corriente continua por dentro', 18, VIOP, 'bold')
    c += f'<path d="M250 70 A110 110 0 0 0 250 290 L250 250 A70 70 0 0 1 250 110 Z" fill="{MAL}" stroke="{TXT}" stroke-width="3"/>' + t(160, 189, 'N', 26, '#FFFFFF', 'bold')
    c += f'<path d="M470 70 A110 110 0 0 1 470 290 L470 250 A70 70 0 0 0 470 110 Z" fill="{AZUL}" stroke="{TXT}" stroke-width="3"/>' + t(560, 189, 'S', 26, '#FFFFFF', 'bold')
    c += f'<rect x="300" y="140" width="120" height="60" rx="10" fill="#9A9CA8" stroke="{TXT}" stroke-width="3"/>' + ''.join(f'<line x1="{312 + k * 12}" y1="140" x2="{312 + k * 12}" y2="200" stroke="{COBRE}" stroke-width="6"/>' for k in range(9))
    c += f'<circle cx="360" cy="170" r="9" fill="#FFFFFF" stroke="{TXT}" stroke-width="3"/>'
    # conmutador (anillo partido) y escobillas abajo del eje
    c += f'<line x1="360" y1="200" x2="360" y2="236" stroke="{TXT}" stroke-width="5"/>'
    c += f'<path d="M342 236 A18 18 0 0 1 378 236" fill="none" stroke="{COBRE}" stroke-width="9"/><path d="M342 242 A18 18 0 0 0 378 242" fill="none" stroke="{COBRE}" stroke-width="9"/>'
    c += f'<rect x="318" y="232" width="18" height="12" fill="#3A3D4A"/><rect x="384" y="232" width="18" height="12" fill="#3A3D4A"/>'
    c += f'<line x1="300" y1="238" x2="318" y2="238" stroke="{ROJO}" stroke-width="4"/><line x1="402" y1="238" x2="420" y2="238" stroke="{TXT}" stroke-width="4"/>'
    c += f'<path d="M300 104 A80 80 0 0 1 420 104" fill="none" stroke="{VIO}" stroke-width="5"/>' + flecha(406, 90, 424, 108, VIO, 5)
    def num(x, y, n):
        return f'<circle cx="{x}" cy="{y}" r="14" fill="{VIO}" stroke="#FFFFFF" stroke-width="2"/>' + t(x, y + 5, str(n), 14, '#FFFFFF', 'bold')
    c += num(140, 84, 1) + num(560, 84, 1) + num(280, 126, 2) + num(360, 292, 3) + num(422, 272, 4)
    def rot(y, n, a, b):
        return caja(600, y, 290, 58, LILA) + num(626, y + 29, n) + t(650, y + 24, a, 15, VIOP, 'bold', 'start') + t(650, y + 44, b, 13, GRIS, 'normal', 'start')
    c += rot(46, 1, 'Estator: imanes fijos', 'la parte que no gira')
    c += rot(112, 2, 'Rotor: bobinas y eje', 'con corriente, electroimanes')
    c += rot(178, 3, 'Conmutador', 'anillo partido en el eje')
    c += rot(244, 4, 'Escobillas', 'llevan la corriente al rotor')
    c += t(360, 330, 'Dibujo simplificado: un motor real tiene varias bobinas', 15, GRIS)
    return svg(900, 350, c)


def electroiman():
    def panel(x, titulo, tipo):
        s = caja(x, 14, 210, 250, '#FFFFFF', VIO, 2.5) + t(x + 105, 42, titulo, 15, VIOP, 'bold')
        cx, cy = x + 105, 150
        if tipo == 'iman':
            s += f'<rect x="{cx - 70}" y="{cy - 22}" width="70" height="44" fill="{MAL}" stroke="{TXT}" stroke-width="2.5"/><rect x="{cx}" y="{cy - 22}" width="70" height="44" fill="{AZUL}" stroke="{TXT}" stroke-width="2.5"/>'
            s += t(cx - 35, cy + 8, 'N', 22, '#FFFFFF', 'bold') + t(cx + 35, cy + 8, 'S', 22, '#FFFFFF', 'bold')
            s += ''.join(f'<path d="M{cx + 70} {cy} C{cx + 90} {cy - 40 - k * 18} {cx - 90} {cy - 40 - k * 18} {cx - 70} {cy}" fill="none" stroke="{VIO}" stroke-width="2" stroke-dasharray="5 4"/>' for k in range(3))
            nota = 'campo sin pilas'
        else:
            s += f'<rect x="{cx - 70}" y="{cy - 14}" width="140" height="28" rx="6" fill="#9A9CA8" stroke="{TXT}" stroke-width="2.5"/>'
            s += ''.join(f'<ellipse cx="{cx - 60 + k * 15}" cy="{cy}" rx="5" ry="22" fill="none" stroke="{COBRE}" stroke-width="4"/>' for k in range(9))
            on = tipo != 'apagado'
            s += f'<line x1="{cx - 60}" y1="{cy + 22}" x2="{cx - 60}" y2="{cy + 70}" stroke="{TXT}" stroke-width="3"/><line x1="{cx + 60}" y1="{cy + 22}" x2="{cx + 60}" y2="{cy + 70}" stroke="{TXT}" stroke-width="3"/>'
            if on:
                n1, n2, c1, c2 = ('N', 'S', MAL, AZUL) if tipo == 'encendido' else ('S', 'N', AZUL, MAL)
                s += t(cx - 84, cy + 7, n1, 20, c1, 'bold') + t(cx + 84, cy + 7, n2, 20, c2, 'bold')
                s += ''.join(f'<path d="M{cx + 70} {cy} C{cx + 90} {cy - 40 - k * 18} {cx - 90} {cy - 40 - k * 18} {cx - 70} {cy}" fill="none" stroke="{VIO}" stroke-width="2" stroke-dasharray="5 4"/>' for k in range(3))
                a, b = (cx - 50, cx + 50) if tipo == 'encendido' else (cx + 50, cx - 50)
                s += flecha(a, cy + 82, b, cy + 82, '#D43D3D', 3)
                nota = 'corriente: hay campo' if tipo == 'encendido' else 'al revés: polos al revés'
            else:
                nota = 'sin corriente: sin campo'
        return s + t(x + 105, 252, nota, 13, GRIS)
    c = panel(14, 'Imán permanente', 'iman') + panel(236, 'Electroimán apagado', 'apagado') + panel(458, 'Electroimán encendido', 'encendido') + panel(680, 'Corriente invertida', 'invertido')
    return svg(900, 278, c)


def motor_giro():
    def panel(x, n, titulo, nota, ang, polo_izq, flecha_giro):
        import math as m
        s = caja(x, 14, 280, 300, '#FFFFFF', VIO, 2.5)
        s += f'<circle cx="{x + 30}" cy="44" r="16" fill="{VIO}"/>' + t(x + 30, 50, str(n), 16, '#FFFFFF', 'bold') + t(x + 150, 50, titulo, 15, VIOP, 'bold')
        cx, cy = x + 140, 170
        s += f'<rect x="{cx - 125}" y="{cy - 40}" width="32" height="80" rx="4" fill="{MAL}" stroke="{TXT}" stroke-width="2.5"/>' + t(cx - 109, cy + 7, 'N', 18, '#FFFFFF', 'bold')
        s += f'<rect x="{cx + 93}" y="{cy - 40}" width="32" height="80" rx="4" fill="{AZUL}" stroke="{TXT}" stroke-width="2.5"/>' + t(cx + 109, cy + 7, 'S', 18, '#FFFFFF', 'bold')
        a = m.radians(ang); dx, dy = 62 * m.cos(a), 62 * m.sin(a)
        s += f'<line x1="{cx - dx:.0f}" y1="{cy - dy:.0f}" x2="{cx + dx:.0f}" y2="{cy + dy:.0f}" stroke="#9A9CA8" stroke-width="26" stroke-linecap="round"/>'
        ci, cd = (AZUL, MAL) if polo_izq == 'S' else (MAL, AZUL)
        s += f'<circle cx="{cx - dx:.0f}" cy="{cy - dy:.0f}" r="15" fill="{ci}" stroke="{TXT}" stroke-width="2"/><circle cx="{cx + dx:.0f}" cy="{cy + dy:.0f}" r="15" fill="{cd}" stroke="{TXT}" stroke-width="2"/>'
        s += t(cx - dx, cy - dy + 6, polo_izq, 14, '#FFFFFF', 'bold') + t(cx + dx, cy + dy + 6, 'N' if polo_izq == 'S' else 'S', 14, '#FFFFFF', 'bold')
        s += f'<circle cx="{cx}" cy="{cy}" r="6" fill="#FFFFFF" stroke="{TXT}" stroke-width="2"/>'
        if flecha_giro:
            s += f'<path d="M{cx - 40} {cy - 78} A88 88 0 0 1 {cx + 40} {cy - 78}" fill="none" stroke="{OK}" stroke-width="4"/>' + flecha(cx + 26, cy - 84, cx + 44, cy - 74, OK, 4)
        return s + t(x + 140, 280, nota[0], 13, GRIS) + t(x + 140, 298, nota[1], 13, GRIS)
    c = panel(14, 1, 'Atracción y empuje', ('polos distintos se atraen,', 'iguales se empujan: gira'), -30, 'S', True)
    c += panel(310, 2, 'Casi alineado', ('si nada cambiara,', 'se quedaría quieto aquí'), 0, 'S', False)
    c += panel(606, 3, 'El conmutador invierte', ('la corriente cambia de sentido,', 'los polos también: sigue girando'), 0, 'N', True)
    return svg(900, 328, c)


def engranajes():
    c = t(450, 30, 'La caja de engranajes cambia velocidad por par', 18, VIOP, 'bold')
    c += engranaje(170, 180, 34, 8, AMA, 10) + engranaje(310, 180, 104, 26, '#DADBE3', 3)
    c += f'<path d="M140 132 A46 46 0 0 1 204 140" fill="none" stroke="{MAL}" stroke-width="4"/>' + flecha(196, 132, 208, 146, MAL, 4)
    c += f'<path d="M250 70 A122 122 0 0 0 232 96" fill="none" stroke="{OK}" stroke-width="4"/>' + flecha(240, 84, 230, 100, OK, 4)
    c += t(170, 250, 'piñón chico', 15, TXT, 'bold') + t(170, 270, 'gira rápido', 13, MAL) + t(310, 312, 'rueda grande', 15, TXT, 'bold') + t(310, 332, 'gira lento y con más par', 13, OK)
    c += caja(480, 60, 400, 250, LILA)
    for i, (a, b) in enumerate((('Motor solo', 'muy rápido, con muy poco par'), ('Con caja 1:48', 'el motor da 48 vueltas…'), ('', '…y la rueda da una sola'), ('Resultado', 'menos velocidad, más par'))):
        y = 96 + i * 54
        c += t(500, y, a, 16, VIOP, 'bold', 'start') + t(500, y + 22, b, 14, TXT, 'normal', 'start')
    return svg(900, 348, c)


def rueda():
    c = t(450, 30, 'Cuánto avanza Tón con una vuelta de rueda', 18, VIOP, 'bold')
    r = 60
    c += f'<line x1="60" y1="230" x2="840" y2="230" stroke="{TXT}" stroke-width="3"/>'
    for x, op in ((150, 1), (150 + 2 * math.pi * r, 0.45)):
        c += f'<circle cx="{x:.0f}" cy="{230 - r}" r="{r}" fill="#2A2A30" opacity="{op}"/><circle cx="{x:.0f}" cy="{230 - r}" r="{r * .6:.0f}" fill="{AMA}" opacity="{op}" stroke="{TXT}" stroke-width="2.5"/><line x1="{x:.0f}" y1="{230 - r}" x2="{x:.0f}" y2="230" stroke="{MAL}" stroke-width="4" opacity="{op}"/>'
    x2 = 150 + 2 * math.pi * r
    c += flecha(150, 256, x2, 256, VIO, 4) + flecha(x2, 256, 150, 256, VIO, 4) + t((150 + x2) / 2, 284, 'una vuelta = unos 20 centímetros', 17, VIOP, 'bold')
    c += f'<line x1="{150 - r}" y1="90" x2="{150 + r}" y2="90" stroke="{TXT}" stroke-width="2"/>' + t(150, 80, 'diámetro: unos 6,5 cm', 14, TXT)
    c += caja(590, 70, 290, 120, LILA) + t(735, 100, 'La cuenta', 16, VIOP, 'bold') + mono(735, 130, '6,5 × 3,14 = 20,4', 17, TXT) + t(735, 158, 'diámetro de la rueda por 3,14', 13, GRIS) + t(735, 176, '(el número pi), si no patina', 13, GRIS)
    return svg(900, 300, c)


def puente_h():
    def caso(x, titulo, cerr, sentido):
        s = caja(x, 14, 420, 330, '#FFFFFF') + t(x + 210, 40, titulo, 17, VIOP, 'bold')
        L, R, T, B = x + 90, x + 330, 80, 280
        s += f'<line x1="{L}" y1="{T}" x2="{R}" y2="{T}" stroke="{ROJO}" stroke-width="5"/><line x1="{L}" y1="{B}" x2="{R}" y2="{B}" stroke="{TXT}" stroke-width="5"/>' + t(x + 210, T - 12, '+ pilas', 13, ROJO, 'bold') + t(x + 210, B + 20, '− pilas', 13, TXT, 'bold')
        for k, (px, y1, y2) in enumerate(((L, T, 180), (R, T, 180), (L, 180, B), (R, 180, B))):
            on = k in cerr; my = (y1 + y2) / 2
            s += f'<line x1="{px}" y1="{y1}" x2="{px}" y2="{my - 16}" stroke="{TXT}" stroke-width="4"/><line x1="{px}" y1="{my + 16}" x2="{px}" y2="{y2}" stroke="{TXT}" stroke-width="4"/>'
            s += (f'<line x1="{px}" y1="{my - 16}" x2="{px}" y2="{my + 16}" stroke="{OK}" stroke-width="7"/>' if on else f'<line x1="{px}" y1="{my + 16}" x2="{px + 18}" y2="{my - 14}" stroke="{MAL}" stroke-width="5"/>')
            s += t(px + (-34 if px == L else 34), my + 5, str(k + 1), 15, OK if on else GRIS, 'bold')
        s += f'<line x1="{L}" y1="180" x2="{x + 170}" y2="180" stroke="{TXT}" stroke-width="4"/><line x1="{x + 250}" y1="180" x2="{R}" y2="180" stroke="{TXT}" stroke-width="4"/><circle cx="{x + 210}" cy="180" r="40" fill="{AMA}" stroke="{TXT}" stroke-width="3"/>' + t(x + 210, 187, 'motor', 15, TXT, 'bold')
        a, b = (x + 150, x + 270) if sentido > 0 else (x + 270, x + 150)
        return s + flecha(a, 236, b, 236, VIO, 4) + t(x + 210, 326, 'corriente convencional: del + al −, cruzando hacia la ' + ('derecha' if sentido > 0 else 'izquierda'), 13, GRIS)
    return svg(900, 360, caso(20, 'Cerrados 1 y 4: gira hacia adelante', (0, 3), 1) + caso(460, 'Cerrados 2 y 3: gira hacia atrás', (1, 2), -1))


SALIDAS = {'parte1/diagramas/sistemas.svg': sistemas(), 'parte1/diagramas/tipos-de-robots.svg': tipos(), 'parte1/diagramas/lazos.svg': lazos(), 'parte1/diagramas/milisegundos.svg': milisegundos(),
           'parte1/diagramas/chip.svg': chip(), 'parte1/diagramas/usb.svg': usb(), 'parte1/diagramas/motor-por-dentro.svg': motor(), 'parte1/diagramas/engranajes.svg': engranajes(),
           'parte1/diagramas/rueda-vuelta.svg': rueda(), 'parte1/diagramas/puente-h.svg': puente_h(),
           'parte1/diagramas/electroiman.svg': electroiman(), 'parte1/diagramas/motor-giro.svg': motor_giro()}
for ruta, contenido in SALIDAS.items():
    p = RAIZ / ruta; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(contenido, encoding='utf-8')
print(len(SALIDAS), 'archivos')
