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
    c = ton(450, 392, 1.5, 'saluda')
    def rot(x, y, titulo, hace, ciencia, color, px, py):
        s = caja(x, y, 268, 104, '#FFFFFF', color, 3) + t(x + 134, y + 28, titulo, 18, color, 'bold') + t(x + 134, y + 52, hace, 14, TXT)
        s += f'<rect x="{x + 34}" y="{y + 66}" width="200" height="26" rx="13" fill="{color}"/>' + t(x + 134, y + 84, ciencia, 13, '#FFFFFF', 'bold')
        return s + flecha(x + 268 if x < 300 else x, y + 52, px, py, color, 3)
    c += rot(10, 20, 'Cuerpo', 'sostiene todo y rueda', 'MECÁNICA', '#7A5632', 392, 250)
    c += rot(622, 20, 'Sentidos', 'miden el mundo', 'ELECTRÓNICA', '#1E7FB8', 470, 250)
    c += rot(10, 160, 'Músculos', 'motores que mueven', 'MECÁNICA Y ELECTRICIDAD', '#C0562B', 366, 350)
    c += rot(622, 160, 'Cerebro', 'ejecuta el programa', 'PROGRAMACIÓN', VIO, 520, 290)
    c += rot(10, 300, 'Energía', 'pilas que alimentan', 'ELECTRICIDAD', '#B8860B', 400, 372)
    c += rot(622, 300, 'Nervios', 'cables y conexiones', 'ELECTRÓNICA', '#555555', 540, 340)
    return svg(900, 420, c)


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
    c += t(450, 262, 'Veinte ciclos completos cada segundo: por eso parece que reacciona al instante', 15, GRIS)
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
    c = t(450, 30, 'Un motor por dentro', 18, VIOP, 'bold')
    c += f'<path d="M250 70 A110 110 0 0 0 250 290 L250 250 A70 70 0 0 1 250 110 Z" fill="{MAL}" stroke="{TXT}" stroke-width="3"/>' + t(170, 186, 'N', 26, '#FFFFFF', 'bold')
    c += f'<path d="M470 70 A110 110 0 0 1 470 290 L470 250 A70 70 0 0 0 470 110 Z" fill="{AZUL}" stroke="{TXT}" stroke-width="3"/>' + t(550, 186, 'S', 26, '#FFFFFF', 'bold')
    c += f'<rect x="300" y="150" width="120" height="60" rx="10" fill="#9A9CA8" stroke="{TXT}" stroke-width="3"/>' + ''.join(f'<line x1="{312 + k * 12}" y1="150" x2="{312 + k * 12}" y2="210" stroke="{COBRE}" stroke-width="6"/>' for k in range(9))
    c += f'<circle cx="360" cy="180" r="9" fill="#FFFFFF" stroke="{TXT}" stroke-width="3"/>'
    c += f'<path d="M300 110 A80 80 0 0 1 420 110" fill="none" stroke="{VIO}" stroke-width="5"/>' + flecha(406, 96, 424, 114, VIO, 5)
    def rot(x, y, w, a, b, px, py):
        return caja(x, y, w, 64, LILA) + t(x + w / 2, y + 26, a, 16, VIOP, 'bold') + t(x + w / 2, y + 48, b, 13, GRIS) + flecha(x, y + 32, px, py, VIO, 3)
    c += rot(640, 60, 240, 'Imanes fijos', 'pegados a la carcasa', 566, 130)
    c += rot(640, 150, 240, 'Bobina: cable enrollado', 'con corriente se vuelve imán', 424, 180)
    c += rot(640, 240, 240, 'El eje', 'gira junto con la bobina', 372, 186)
    c += t(360, 330, 'Los imanes se empujan y se atraen: la bobina gira', 15, GRIS)
    return svg(900, 350, c)


def engranajes():
    c = t(450, 30, 'La caja de engranajes cambia velocidad por fuerza', 18, VIOP, 'bold')
    c += engranaje(170, 180, 34, 8, AMA, 10) + engranaje(310, 180, 104, 26, '#DADBE3', 3)
    c += f'<path d="M140 132 A46 46 0 0 1 204 140" fill="none" stroke="{MAL}" stroke-width="4"/>' + flecha(196, 132, 208, 146, MAL, 4)
    c += f'<path d="M250 70 A122 122 0 0 0 232 96" fill="none" stroke="{OK}" stroke-width="4"/>' + flecha(240, 84, 230, 100, OK, 4)
    c += t(170, 250, 'piñón chico', 15, TXT, 'bold') + t(170, 270, 'gira rápido', 13, MAL) + t(310, 312, 'rueda grande', 15, TXT, 'bold') + t(310, 332, 'gira lento y con fuerza', 13, OK)
    c += caja(480, 60, 400, 250, LILA)
    for i, (a, b) in enumerate((('Motor solo', 'miles de vueltas por minuto, casi sin fuerza'), ('Con caja 1:48', 'el motor da 48 vueltas…'), ('', '…y la rueda da una sola'), ('Resultado', 'unas 3 vueltas de rueda por segundo'))):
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
    c += f'<line x1="{150 - r}" y1="90" x2="{150 + r}" y2="90" stroke="{TXT}" stroke-width="2"/>' + t(150, 80, '6,5 cm de ancho', 14, TXT)
    c += caja(590, 70, 290, 120, LILA) + t(735, 100, 'La cuenta', 16, VIOP, 'bold') + mono(735, 130, '6,5 × 3,14 = 20,4', 17, TXT) + t(735, 158, 'ancho de la rueda por 3,14', 13, GRIS) + t(735, 176, '(el número pi)', 13, GRIS)
    return svg(900, 300, c)


def puente_h():
    def caso(x, titulo, cerr, sentido):
        s = caja(x, 14, 420, 316, '#FFFFFF') + t(x + 210, 44, titulo, 17, VIOP, 'bold')
        L, R, T, B = x + 90, x + 330, 80, 280
        s += f'<line x1="{L}" y1="{T}" x2="{R}" y2="{T}" stroke="{ROJO}" stroke-width="5"/><line x1="{L}" y1="{B}" x2="{R}" y2="{B}" stroke="{TXT}" stroke-width="5"/>' + t(x + 210, T - 8, '+ pilas', 13, ROJO, 'bold') + t(x + 210, B + 20, '− pilas', 13, TXT, 'bold')
        for k, (px, y1, y2) in enumerate(((L, T, 180), (R, T, 180), (L, 180, B), (R, 180, B))):
            on = k in cerr; my = (y1 + y2) / 2
            s += f'<line x1="{px}" y1="{y1}" x2="{px}" y2="{my - 16}" stroke="{TXT}" stroke-width="4"/><line x1="{px}" y1="{my + 16}" x2="{px}" y2="{y2}" stroke="{TXT}" stroke-width="4"/>'
            s += (f'<line x1="{px}" y1="{my - 16}" x2="{px}" y2="{my + 16}" stroke="{OK}" stroke-width="7"/>' if on else f'<line x1="{px}" y1="{my + 16}" x2="{px + 18}" y2="{my - 14}" stroke="{MAL}" stroke-width="5"/>')
            s += t(px + (-34 if px == L else 34), my + 5, str(k + 1), 15, OK if on else GRIS, 'bold')
        s += f'<line x1="{L}" y1="180" x2="{x + 170}" y2="180" stroke="{TXT}" stroke-width="4"/><line x1="{x + 250}" y1="180" x2="{R}" y2="180" stroke="{TXT}" stroke-width="4"/><circle cx="{x + 210}" cy="180" r="40" fill="{AMA}" stroke="{TXT}" stroke-width="3"/>' + t(x + 210, 187, 'motor', 15, TXT, 'bold')
        a, b = (x + 150, x + 270) if sentido > 0 else (x + 270, x + 150)
        return s + flecha(a, 236, b, 236, VIO, 4) + t(x + 210, 312, 'la corriente cruza hacia la ' + ('derecha' if sentido > 0 else 'izquierda'), 13, GRIS)
    return svg(900, 346, caso(20, 'Cerrados 1 y 4: gira hacia adelante', (0, 3), 1) + caso(460, 'Cerrados 2 y 3: gira hacia atrás', (1, 2), -1))


SALIDAS = {'parte1/diagramas/sistemas.svg': sistemas(), 'parte1/diagramas/tipos-de-robots.svg': tipos(), 'parte1/diagramas/lazos.svg': lazos(), 'parte1/diagramas/milisegundos.svg': milisegundos(),
           'parte1/diagramas/chip.svg': chip(), 'parte1/diagramas/usb.svg': usb(), 'parte1/diagramas/motor-por-dentro.svg': motor(), 'parte1/diagramas/engranajes.svg': engranajes(),
           'parte1/diagramas/rueda-vuelta.svg': rueda(), 'parte1/diagramas/puente-h.svg': puente_h()}
for ruta, contenido in SALIDAS.items():
    p = RAIZ / ruta; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(contenido, encoding='utf-8')
print(len(SALIDAS), 'archivos')
