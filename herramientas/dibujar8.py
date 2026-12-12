#!/usr/bin/env python3
"""Parte 3 en profundidad: mecánica del chasis y electrónica del cableado.
Uso: python3 dibujar8.py <carpeta del libro>"""
import math, sys
from pathlib import Path
import dibujar as d
from dibujar import svg, t, flecha, ton, marca, VIO, VIOP, LILA, AMA, KRAFT, KRAFT2, BORDE, TXT, GRIS
from dibujar2 import caja, mono, pila, pico_mini, VERDE, ROJO, AZUL

RAIZ = Path(sys.argv[1])
OK, MAL, NAR = '#1E9E5A', '#D43D3D', '#E8862A'


def tarjeta2(x, titulo, color, cuerpo, nota, w=420, h=300):
    return caja(x, 14, w, h, '#FFFFFF', color, 3) + t(x + w / 2, 46, titulo, 18, color, 'bold') + cuerpo + t(x + w / 2, h - 6, nota, 14, GRIS)


# ---------------------------------------------------------------- Misión 8
def ondas():
    def canto(x, y, w):
        s = f'<rect x="{x}" y="{y}" width="{w}" height="6" fill="{BORDE}"/><rect x="{x}" y="{y + 34}" width="{w}" height="6" fill="{BORDE}"/>'
        pts = ' '.join(f'{x + k * 10},{y + 6 if k % 2 else y + 34}' for k in range(int(w / 10) + 1))
        return s + f'<polyline points="{pts}" fill="none" stroke="{KRAFT2}" stroke-width="5" stroke-linejoin="round"/>'
    a = canto(70, 80, 320) + t(230, 150, 'El cartón visto de canto', 15, TXT, 'bold') + t(230, 174, 'dos capas lisas y una ondulada en medio', 13, GRIS)
    a += f'<rect x="90" y="200" width="280" height="52" fill="{KRAFT}" stroke="{BORDE}" stroke-width="3"/>' + ''.join(f'<line x1="{100 + k * 14}" y1="204" x2="{100 + k * 14}" y2="248" stroke="{BORDE}" stroke-width="1.5" opacity="0.5"/>' for k in range(20))
    def hoja(x, y, paralelo):
        h = f'<rect x="{x}" y="{y}" width="150" height="110" fill="{KRAFT}" stroke="{BORDE}" stroke-width="3"/>'
        h += ''.join(f'<line x1="{x + 8}" y1="{y + 10 + k * 10}" x2="{x + 142}" y2="{y + 10 + k * 10}" stroke="{BORDE}" stroke-width="1.5" opacity="0.5"/>' for k in range(10))
        if paralelo:
            h += f'<line x1="{x}" y1="{y + 55}" x2="{x + 150}" y2="{y + 55}" stroke="{VIO}" stroke-width="4" stroke-dasharray="10 6"/>'
        else:
            h += f'<line x1="{x + 75}" y1="{y}" x2="{x + 75}" y2="{y + 110}" stroke="{VIO}" stroke-width="4" stroke-dasharray="10 6"/>'
        return h
    b = hoja(495, 78, True) + t(570, 216, 'Pliegue paralelo', 14, OK, 'bold') + t(570, 236, 'a las flautas:', 13, GRIS) + t(570, 254, 'sale limpio', 13, GRIS)
    b += hoja(695, 78, False) + t(770, 216, 'Pliegue que las cruza:', 14, NAR, 'bold') + t(770, 236, 'hay que marcarlo', 13, GRIS) + t(770, 254, 'con fuerza', 13, GRIS)
    b += t(670, 284, 'Líneas finas: flautas. Línea violeta: pliegue.', 12, GRIS)
    c = caja(20, 14, 420, 290, '#FFFFFF') + t(230, 46, 'Por dentro', 18, VIOP, 'bold') + a + caja(460, 14, 420, 290, '#FFFFFF') + t(670, 46, 'Ensayo 1: el pliegue', 18, VIOP, 'bold') + b
    return svg(900, 320, c)


def viga():
    def caso(x, titulo, color, plano, nota):
        s = ''
        for sx in (x + 60, x + 360):
            s += f'<polygon points="{sx - 22},250 {sx + 22},250 {sx},210" fill="#9A9CA8" stroke="{TXT}" stroke-width="2"/>'
        if plano:
            s += f'<path d="M{x + 50} 204 Q{x + 210} 252 {x + 370} 204" fill="none" stroke="{KRAFT2}" stroke-width="10" stroke-linecap="round"/>'
        else:
            s += f'<rect x="{x + 50}" y="196" width="320" height="10" fill="{KRAFT2}" stroke="{BORDE}" stroke-width="2"/><rect x="{x + 50}" y="156" width="10" height="46" fill="{KRAFT2}" stroke="{BORDE}" stroke-width="2"/><rect x="{x + 360}" y="156" width="10" height="46" fill="{KRAFT2}" stroke="{BORDE}" stroke-width="2"/>'
        s += f'<rect x="{x + 170}" y="{150 if plano else 140}" width="80" height="50" rx="6" fill="#22242C"/>' + t(x + 210, (182 if plano else 172), 'pilas', 14, '#FFFFFF', 'bold')
        return tarjeta2(x, titulo, color, s, nota)
    return svg(900, 320, caso(20, 'Placa plana y delgada', MAL, True, 'el peso la curva en el medio') + caso(460, 'Con un borde doblado', OK, False, 'se curva mucho menos: rigidez de sección'))


def pesos():
    filas = (('2 ruedas', 76, '#3A3D4A'), ('3 pilas AA', 70, '#22242C'), ('2 motores', 61, AMA), ('Portapilas vacío', 30, '#555555'), ('Protoboard y placas', 35, VERDE), ('Cartón y sensores', 30, KRAFT2))
    c = t(450, 30, 'Cuánto pesa cada parte de Tón, en gramos (estimación)', 18, VIOP, 'bold')
    for i, (n, g, col) in enumerate(filas):
        y = 56 + i * 44
        c += t(30, y + 20, n, 16, TXT, 'bold', 'start') + f'<rect x="250" y="{y}" width="{g * 5.6:.0f}" height="28" rx="5" fill="{col}" stroke="{TXT}" stroke-width="2"/>' + t(250 + g * 5.6 + 12, y + 20, f'unos {g} g', 15, GRIS, 'normal', 'start')
    c += t(450, 334, 'Valores típicos: pesa tus piezas. Las pilas van cerca de las ruedas para cargarlas.', 15, GRIS)
    return svg(900, 350, c)


# ---------------------------------------------------------------- Misión 9
def tres_apoyos():
    def mesa(x, titulo, color, patas, coja, nota):
        s = f'<polygon points="{x + 90},120 {x + 330},120 {x + 370},180 {x + 50},180" fill="{KRAFT}" stroke="{BORDE}" stroke-width="3"/>'
        for px, py, toca in patas:
            s += f'<line x1="{x + px}" y1="{py}" x2="{x + px}" y2="{py + (70 if toca else 56)}" stroke="{BORDE}" stroke-width="9" stroke-linecap="round"/>'
            s += f'<circle cx="{x + px}" cy="{py + 76}" r="7" fill="{OK if toca else MAL}"/>'
        return tarjeta2(x, titulo, color, s, nota)
    c = mesa(20, 'Tres apoyos', OK, ((90, 176, True), (330, 176, True), (210, 124, True)), False, 'siempre tocan los tres: nunca cojea')
    c += mesa(460, 'Cuatro apoyos', MAL, ((60, 176, True), (360, 176, True), (100, 124, True), (320, 124, False)), True, 'si el piso no es perfecto, uno queda en el aire')
    return svg(900, 320, c)


def gravedad():
    def robot_lado(x, cg, titulo, color, nota):
        suelo = 230
        s = f'<line x1="{x + 30}" y1="{suelo}" x2="{x + 390}" y2="{suelo}" stroke="{TXT}" stroke-width="3"/>'
        s += f'<circle cx="{x + 300}" cy="{suelo - 44}" r="44" fill="#2A2A30"/><circle cx="{x + 300}" cy="{suelo - 44}" r="24" fill="{AMA}" stroke="{TXT}" stroke-width="2"/>'
        s += f'<rect x="{x + 70}" y="{suelo - 60}" width="290" height="10" fill="{KRAFT}" stroke="{BORDE}" stroke-width="2"/><polygon points="{x + 86},{suelo - 50} {x + 126},{suelo - 50} {x + 106},{suelo}" fill="{KRAFT2}" stroke="{BORDE}" stroke-width="2"/>'
        s += f'<rect x="{x + cg - 45}" y="{suelo - 100}" width="90" height="40" rx="5" fill="#22242C"/>' + t(x + cg, suelo - 74, 'pilas', 13, '#FFFFFF', 'bold')
        s += flecha(x + cg, suelo - 56, x + cg, suelo - 8, color, 6)
        return tarjeta2(x, titulo, color, s, nota)
    c = robot_lado(20, 205, 'Peso cerca de las ruedas', OK, 'las ruedas aprietan el suelo y agarran')
    c += robot_lado(460, 110, 'Peso sobre el patín', MAL, 'las ruedas patinan y el patín se clava')
    return svg(900, 320, c)


def roce():
    def caso(x, titulo, color, dibujo, nota):
        return tarjeta2(x, titulo, color, dibujo, nota)
    a = f'<line x1="60" y1="230" x2="400" y2="230" stroke="{TXT}" stroke-width="3"/><circle cx="230" cy="170" r="60" fill="#2A2A30"/><circle cx="230" cy="170" r="34" fill="{AMA}" stroke="{TXT}" stroke-width="2"/>'
    a += f'<path d="M180 130 A62 62 0 0 1 280 130" fill="none" stroke="{VIO}" stroke-width="4"/>' + flecha(270, 122, 284, 136, VIO, 4) + flecha(250, 246, 170, 246, OK, 5) + t(210, 270, 'el suelo empuja a la rueda', 13, OK, 'bold')
    b = f'<line x1="500" y1="230" x2="840" y2="230" stroke="{TXT}" stroke-width="3"/><polygon points="630,130 710,130 670,230" fill="{KRAFT2}" stroke="{BORDE}" stroke-width="3"/><rect x="560" y="118" width="220" height="12" fill="{KRAFT}" stroke="{BORDE}" stroke-width="2"/>'
    b += flecha(600, 200, 540, 200, VIO, 5) + t(570, 186, 'avanza', 13, VIOP, 'bold') + flecha(690, 246, 760, 246, MAL, 5) + t(735, 270, 'el suelo lo frena un poco', 13, MAL, 'bold')
    return svg(900, 320, caso(20, 'Roce que ayuda: la rueda', OK, a, 'sin roce, la rueda giraría en el mismo lugar') + caso(460, 'Roce que estorba: el patín', MAL, b, 'por eso la punta se cubre con cinta lisa'))


def alineacion():
    def caso(x, titulo, color, ang, curva, nota):
        cx = x + 210
        s = f'<rect x="{cx - 50}" y="130" width="100" height="130" fill="{KRAFT}" stroke="{BORDE}" stroke-width="3"/>'
        s += f'<rect x="{cx - 74}" y="190" width="20" height="56" rx="6" fill="#2A2A30"/><g transform="rotate({ang} {cx + 64} 218)"><rect x="{cx + 54}" y="190" width="20" height="56" rx="6" fill="#2A2A30"/></g>'
        s += f'<path d="{curva.format(cx=cx)}" fill="none" stroke="{color}" stroke-width="5" stroke-dasharray="9 6"/>'
        return tarjeta2(x, titulo, color, s, nota)
    c = caso(20, 'Motores en espejo', OK, 0, 'M{cx} 124 L{cx} 60', 'las dos ruedas apuntan igual: avanza derecho')
    c += caso(460, 'Un motor torcido', MAL, 14, 'M{cx} 124 Q{cx} 80 880 62'.replace('880', '{cx}').replace('{cx} 62', '{cx} 62') if False else 'M{cx} 124 Q{cx} 84 ' + '%d 64', 'una rueda empuja de lado: dibuja una curva')
    return c


def alineacion_svg():
    def caso(x, titulo, color, ang, fin, nota):
        cx = x + 210
        s = f'<rect x="{cx - 50}" y="130" width="100" height="130" fill="{KRAFT}" stroke="{BORDE}" stroke-width="3"/>'
        s += f'<rect x="{cx - 74}" y="190" width="20" height="56" rx="6" fill="#2A2A30"/><g transform="rotate({ang} {cx + 64} 218)"><rect x="{cx + 54}" y="190" width="20" height="56" rx="6" fill="#2A2A30"/></g>'
        s += f'<path d="M{cx} 124 Q{cx} 84 {cx + fin} 64" fill="none" stroke="{color}" stroke-width="5" stroke-dasharray="9 6"/>'
        return tarjeta2(x, titulo, color, s, nota)
    return svg(900, 320, caso(20, 'Motores en espejo', OK, 0, 0, 'las dos ruedas apuntan igual: avanza derecho') + caso(460, 'Un motor torcido', MAL, 14, -90, 'una rueda empuja de lado: dibuja una curva'))


# ---------------------------------------------------------------- Misión 10
def regulador():
    c = t(450, 30, 'El regulador entrega un voltaje parejo, dentro de su rango', 18, VIOP, 'bold')
    for i, (v, nota) in enumerate((('unos 4,4 V', 'alcalinas nuevas, tras el diodo'), ('unos 3,6 V', 'a medio uso'), ('unos 3,0 V', 'casi gastadas'))):
        y = 70 + i * 70
        c += caja(20, y, 280, 50, AMA, TXT) + mono(160, y + 22, v, 15, TXT) + t(160, y + 41, nota, 12, TXT) + flecha(300, y + 25, 378, 165, TXT, 3)
    c += f'<rect x="380" y="110" width="170" height="110" rx="14" fill="{VIO}" stroke="{VIOP}" stroke-width="4"/>' + t(465, 160, 'Regulador', 18, '#FFFFFF', 'bold') + t(465, 184, 'dentro de la Pico', 13, '#D7C4FF')
    c += flecha(550, 165, 668, 165, OK, 5) + caja(670, 130, 200, 70, '#FFFFFF', OK, 3) + mono(770, 174, '3,3 V nominal', 20, TXT)
    c += t(770, 224, 'para el chip', 14, OK, 'bold') + t(770, 244, 'y para los sensores', 14, OK, 'bold') + t(450, 278, 'Valores aproximados. Por debajo del rango de entrada, el regulador ya no puede mantener los 3,3 V.', 13, GRIS)
    return svg(900, 296, c)


def tierra():
    c = t(450, 30, 'Todos los negativos se juntan en un mismo riel', 18, VIOP, 'bold')
    c += f'<line x1="60" y1="250" x2="840" y2="250" stroke="{TXT}" stroke-width="10" stroke-linecap="round"/>' + t(450, 284, 'riel negativo, también llamado tierra o GND', 15, TXT, 'bold')
    for i, (n, col, tx) in enumerate((('Pilas', '#22242C', '#FFFFFF'), ('Pico', VERDE, '#FFFFFF'), ('DRV8833', '#C23B3B', '#FFFFFF'), ('Sensores', LILA, VIOP))):
        x = 80 + i * 200
        c += f'<rect x="{x}" y="70" width="150" height="80" rx="10" fill="{col}" stroke="{TXT}" stroke-width="3"/>' + t(x + 75, 116, n, 17, tx, 'bold') + f'<line x1="{x + 75}" y1="150" x2="{x + 75}" y2="245" stroke="{TXT}" stroke-width="5"/>' + mono(x + 100, 200, 'GND', 13, GRIS, 'start')
    c += t(450, 316, 'Es el «piso» desde donde todas las piezas miden el voltaje', 15, GRIS)
    return svg(900, 334, c)


def capacidad():
    c = t(450, 30, 'La capacidad es cuánta carga puede entregar la pila', 18, VIOP, 'bold')
    c += f'<rect x="80" y="70" width="170" height="190" fill="#4AA3E8" opacity="0.55" stroke="{TXT}" stroke-width="3"/>' + t(165, 150, '2.000', 26, VIOP, 'bold') + t(165, 178, 'mAh', 18, VIOP, 'bold') + t(165, 286, 'una pila AA recargable típica', 14, GRIS)
    c += f'<rect x="250" y="232" width="70" height="14" fill="#4AA3E8" stroke="{TXT}" stroke-width="2"/>' + flecha(320, 239, 380, 239, AZUL, 5) + t(350, 220, '400 mA', 15, AZUL, 'bold')
    c += caja(420, 70, 440, 190, LILA) + t(640, 104, 'La cuenta de cuánto dura', 17, VIOP, 'bold') + mono(640, 146, '2.000 mAh ÷ 400 mA = 5 horas', 16, TXT) + t(640, 186, 'si Tón gastara siempre 400 mA (estimación)', 14, GRIS) + t(640, 206, 'y la pila entregara toda su carga', 14, GRIS) + t(640, 240, 'Modelo ideal: en la práctica dura menos', 13, MAL, 'bold')
    return svg(900, 304, c)


# ---------------------------------------------------------------- Misión 11
def numeracion():
    x, y, w, h = 330, 44, 240, 486
    c = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{VERDE}" stroke="#0E5A2E" stroke-width="4"/><rect x="{x + 80}" y="{y - 22}" width="80" height="56" rx="6" fill="#C9CCD6" stroke="{TXT}" stroke-width="3"/>' + t(x + 120, y + 250, 'Pico 2 W', 24, '#FFFFFF', 'bold') + t(x + 120, y + 276, 'vista desde arriba', 13, '#D8F0E0')
    usados = {4: ('GP2', 'eco', AZUL), 5: ('GP3', 'chillido', AZUL), 14: ('GP10', 'motor', NAR), 15: ('GP11', 'motor', NAR), 16: ('GP12', 'motor', NAR), 17: ('GP13', 'motor', NAR),
              18: ('GND', 'negativo', TXT), 19: ('GP14', 'armar', '#D9468F'),
              21: ('GP16', 'línea izq.', '#8E44D6'), 22: ('GP17', 'línea centro', '#8E44D6'), 24: ('GP18', 'línea der.', '#8E44D6'), 36: ('3V3', 'sensores', ROJO), 37: ('3V3_EN', '¡no conectar!', MAL), 38: ('GND', 'negativo', TXT), 39: ('VSYS', 'pilas', ROJO)}
    for i in range(20):
        yy = y + 38 + i * 22.4; izq = i + 1; der = 40 - i
        for n, px, lado in ((izq, x, -1), (der, x + w, 1)):
            u = usados.get(n)
            c += f'<rect x="{px - 9}" y="{yy - 7:.1f}" width="18" height="14" rx="3" fill="{u[2] if u else "#F2C94C"}" stroke="{TXT}" stroke-width="1.5"/>'
            c += t(px + lado * 24, yy + 4.5, str(n), 12, TXT if u else GRIS, 'bold' if u else 'normal')
            if u:
                c += mono(px + lado * 46, yy + 4.5, u[0], 13, u[2], 'end' if lado < 0 else 'start') + t(px + lado * 106, yy + 4.5, u[1], 12, GRIS, 'normal', 'end' if lado < 0 else 'start')
    c += flecha(110, 90, 110, 230, VIO, 4) + t(110, 74, 'del 1 al 20, bajando', 14, VIOP, 'bold') + flecha(790, 470, 790, 330, VIO, 4) + t(790, 538, 'del 21 al 40, subiendo', 14, VIOP, 'bold')
    c += t(450, 558, 'Los pines con color son los que usa Tón. Esta numeración es la misma en toda la familia Pico.', 15, GRIS)
    return svg(900, 574, c)


def pico_protoboard():
    x0, y0, paso = 130, 60, 22
    c = caja(x0 - 26, y0 - 24, 30 * paso + 30, 300, '#F7F5EF', TXT, 3, 10)
    filas = [0, 1, 2, 3, 4, 6, 7, 8, 9, 10]; ys = {f: y0 + 20 + f * 22 for f in filas}
    c += f'<rect x="{x0 - 14}" y="{ys[4] + 10}" width="{29 * paso + 28}" height="{ys[6] - ys[4] - 20}" rx="4" fill="#DAD6CA"/>'
    for f in filas:
        for k in range(30):
            c += f'<circle cx="{x0 + k * paso}" cy="{ys[f]}" r="3.6" fill="#3A3D4A"/>'
    px = x0 + 4 * paso - 12
    c += f'<rect x="{px}" y="{ys[2] - 10}" width="{19 * paso + 24}" height="{ys[8] - ys[2] + 20}" rx="6" fill="{VERDE}" stroke="#0E5A2E" stroke-width="3" opacity="0.92"/><rect x="{px - 16}" y="{(ys[4] + ys[6]) / 2 - 14}" width="26" height="28" rx="3" fill="#C9CCD6" stroke="{TXT}" stroke-width="2"/>' + t(px + 220, (ys[4] + ys[6]) / 2 + 6, 'Pico', 18, '#FFFFFF', 'bold')
    for k in range(4, 24):
        c += f'<rect x="{x0 + k * paso - 5}" y="{ys[2] - 6}" width="10" height="12" fill="#F2C94C"/><rect x="{x0 + k * paso - 5}" y="{ys[8] - 6}" width="10" height="12" fill="#F2C94C"/>'
    k = 10
    def num(cx, cy, n):
        return f'<circle cx="{cx}" cy="{cy}" r="14" fill="{VIO}" stroke="#FFFFFF" stroke-width="2"/>' + t(cx, cy + 5, str(n), 15, '#FFFFFF', 'bold')
    c += f'<rect x="{x0 + k * paso - 9}" y="{ys[0] - 9}" width="18" height="{ys[1] - ys[0] + 18}" rx="9" fill="{VIO}" opacity="0.45"/>'
    c = f'<g transform="translate(0 30)">{c}</g>'
    c += num(x0 + k * paso, 30, 1) + num(x0 + 30 * paso + 26, (ys[4] + ys[6]) / 2 + 30, 2)
    for n, (a, b) in enumerate((('Dos agujeros libres', 'unidos a ese pin: ahí va el cable'), ('A caballo sobre el canal', 'así las dos filas de pines no se tocan'))):
        lx = 60 + n * 420
        c += num(lx + 14, 392, n + 1) + t(lx + 40, 390, a, 17, VIOP, 'bold', 'start') + t(lx + 40, 412, b, 14, GRIS, 'normal', 'start')
    return svg(900, 432, c)


SALIDAS = {'ondas-carton': ondas(), 'viga-doblez': viga(), 'pesos': pesos(), 'tres-apoyos': tres_apoyos(), 'centro-gravedad': gravedad(), 'roce': roce(), 'alineacion': alineacion_svg(),
           'regulador': regulador(), 'tierra-comun': tierra(), 'capacidad': capacidad(), 'numeracion-pines': numeracion(), 'pico-en-protoboard': pico_protoboard()}
for nombre, contenido in SALIDAS.items():
    p = RAIZ / 'parte3' / 'diagramas' / f'{nombre}.svg'; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(contenido, encoding='utf-8')
print(len(SALIDAS), 'archivos')
