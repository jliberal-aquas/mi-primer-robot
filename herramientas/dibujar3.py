#!/usr/bin/env python3
"""Parte 3 (borrador): molde del chasis en milímetros, vistas del robot, energía y cableado.
Uso: python3 dibujar3.py <carpeta del libro>"""
import sys
from pathlib import Path
import dibujar as d
from dibujar import svg, t, flecha, VIO, VIOP, LILA, AMA, KRAFT, KRAFT2, BORDE, TXT, GRIS
from dibujar2 import caja, mono, pila, pico_mini, VERDE, ROJO, AZUL

RAIZ = Path(sys.argv[1])
F = 'font-family="Helvetica, Arial, sans-serif"'

# ---------------------------------------------------------------- molde (unidades: milímetros)
# Medidas ESTIMADAS a partir de las hojas de datos de las piezas; el prototipo debe confirmarlas.
ANCHO, LARGO = 105, 165            # placa del chasis
PEST_A, PEST_L = 40, 30            # pestaña de los sensores de línea
MOLDE_W, MOLDE_H = 196, 262


FK = 1.0                           # factor de letra: la versión del libro se imprime reducida y la agranda


def tm(x, y, s, tam=3.2, color=TXT, peso='normal', ancla='middle', rot=None):
    tam = round(tam * FK, 2)
    tr = f' transform="rotate({rot} {x} {y})"' if rot is not None else ''
    return f'<text x="{x}" y="{y}" font-size="{tam}" fill="{color}" font-weight="{peso}" text-anchor="{ancla}" {F}{tr}>{s}</text>'


def molde_cuerpo(libro=False):
    W = 340 if libro else MOLDE_W
    corte = f'fill="{KRAFT}" fill-opacity="0.35" stroke="{TXT}" stroke-width="0.6" stroke-linejoin="round"'
    doblez = f'stroke="{VIO}" stroke-width="0.5" stroke-dasharray="2.5 1.5"'
    zona = f'fill="none" stroke="{GRIS}" stroke-width="0.35" stroke-dasharray="1.2 1.2"'
    x0, y0 = 10, 45
    px = x0 + (ANCHO - PEST_A) / 2
    c = tm(W / 2, 8, 'Molde del chasis de Tón · BORRADOR 0.1', 4.6, VIOP, 'bold')
    c += tm(W / 2, 14.5, 'Medidas estimadas: comprueba con tus piezas antes de cortar. Imprime al 100 %, sin «ajustar a la página».', 2.7, GRIS)
    # placa + pestaña (una sola pieza)
    c += (f'<path d="M{x0} {y0} L{px} {y0} L{px} {y0 - PEST_L} L{px + PEST_A} {y0 - PEST_L} L{px + PEST_A} {y0} L{x0 + ANCHO} {y0} '
          f'L{x0 + ANCHO} {y0 + LARGO} L{x0} {y0 + LARGO} Z" {corte}/>')
    c += f'<line x1="{px}" y1="{y0}" x2="{px + PEST_A}" y2="{y0}" {doblez}/>'
    c += tm(px + PEST_A / 2, y0 - PEST_L / 2 - 2, 'Pestaña', 3, TXT, 'bold') + tm(px + PEST_A / 2, y0 - PEST_L / 2 + 2.5, 'sensores de línea', 2.6, GRIS) + tm(px + PEST_A / 2, y0 - 2, 'dobla hacia abajo', 2.4, VIO)
    c += tm(x0 + 6, y0 + 7, 'FRENTE', 3.4, VIOP, 'bold', 'start') + tm(x0 + 6, y0 + LARGO - 4, 'ATRÁS', 3.4, VIOP, 'bold', 'start')
    # zonas de pegado (cara de arriba)
    c += f'<rect x="{x0 + 11}" y="{y0 + 12}" width="83" height="55" rx="1.5" {zona}/>' + tm(x0 + ANCHO / 2, y0 + 38, 'Protoboard', 3.4, TXT, 'bold') + tm(x0 + ANCHO / 2, y0 + 43, 'encima', 2.6, GRIS)
    c += f'<rect x="{x0 + 20.5}" y="{y0 + 88}" width="64" height="70" rx="1.5" {zona}/>' + tm(x0 + ANCHO / 2, y0 + 118, 'Portapilas', 3.4, TXT, 'bold') + tm(x0 + ANCHO / 2, y0 + 123, 'ENCIMA del cartón', 2.6, GRIS)
    # motores (debajo) y eje
    for mx in (x0, x0 + ANCHO - 22):
        c += f'<rect x="{mx}" y="{y0 + 80}" width="22" height="70" fill="{AMA}" fill-opacity="0.25" stroke="{BORDE}" stroke-width="0.35" stroke-dasharray="1.2 1.2"/>'
        c += tm(mx + 11, y0 + 112, 'Motor: DEBAJO', 2.6, BORDE, 'bold', 'middle', -90 if mx == x0 else 90)
    c += f'<line x1="{x0 - 6}" y1="{y0 + 139}" x2="{x0 + ANCHO + 6}" y2="{y0 + 139}" stroke="{ROJO}" stroke-width="0.35" stroke-dasharray="4 1.5 1 1.5"/>' + tm(x0 + ANCHO + 7, y0 + 137.5, 'eje', 2.5, ROJO, 'normal', 'start')
    # pasacables y dirección de las ondas
    c += f'<circle cx="{x0 + ANCHO / 2}" cy="{y0 + 77}" r="4" fill="#FFFFFF" stroke="{TXT}" stroke-width="0.5"/>' + tm(x0 + ANCHO / 2 + 6, y0 + 78.2, 'agujero para cables (con un lápiz)', 2.4, GRIS, 'normal', 'start')
    c += (f'<line x1="{x0 + 30}" y1="{y0 + 162}" x2="{x0 + 75}" y2="{y0 + 162}" stroke="{VIO}" stroke-width="0.5"/>'
          f'<polygon points="{x0 + 75},{y0 + 160.8} {x0 + 78},{y0 + 162} {x0 + 75},{y0 + 163.2}" fill="{VIO}"/><polygon points="{x0 + 30},{y0 + 160.8} {x0 + 27},{y0 + 162} {x0 + 30},{y0 + 163.2}" fill="{VIO}"/>')
    c += tm(x0 + ANCHO / 2, y0 + 160, 'las ondas del cartón van en esta dirección', 2.4, VIO)
    # cotas
    c += tm(x0 + ANCHO / 2, y0 + LARGO + 5, f'{ANCHO} mm', 3, GRIS) + tm(x0 - 3, y0 + LARGO / 2, f'{LARGO} mm', 3, GRIS, 'normal', 'middle', -90)
    # soporte de los ojos
    sx, sy = (135, 45) if libro else (128, 45)
    c += f'<rect x="{sx}" y="{sy}" width="56" height="72" {corte}/><line x1="{sx}" y1="{sy + 47}" x2="{sx + 56}" y2="{sy + 47}" {doblez}/>'
    c += tm(sx + 28, sy + 20, 'Soporte de los ojos', 3.2, TXT, 'bold') + tm(sx + 28, sy + 25, 'aquí va el sensor de distancia', 2.5, GRIS) + tm(sx + 28, sy + 45.5, 'dobla en ángulo recto', 2.4, VIO) + tm(sx + 28, sy + 61, 'base: se pega al frente', 2.5, GRIS)
    c += tm(sx + 28, sy + 77, '56 × 72 mm', 2.8, GRIS)
    # tira del patín
    tx, ty = (215, 45) if libro else (128, 135)
    c += f'<rect x="{tx}" y="{ty}" width="25" height="118" {corte}/>'
    for k in (28, 56, 84):
        c += f'<line x1="{tx}" y1="{ty + k}" x2="{tx + 25}" y2="{ty + k}" {doblez}/>'
    c += tm(tx + 12.5, ty + 14, 'Patín', 3.2, TXT, 'bold') + tm(tx + 12.5, ty + 104, 'pega aquí', 2.5, GRIS)
    c += tm(tx + 30, ty + 20, 'Tira del patín', 3.2, TXT, 'bold', 'start') + tm(tx + 30, ty + 25.5, 'Dobla en las tres líneas,', 2.6, GRIS, 'normal', 'start') + tm(tx + 30, ty + 30, 'forma un triángulo y', 2.6, GRIS, 'normal', 'start') + tm(tx + 30, ty + 34.5, 'ciérralo con cinta.', 2.6, GRIS, 'normal', 'start')
    c += tm(tx + 30, ty + 42, '25 × 118 mm', 2.8, GRIS, 'normal', 'start')
    # leyenda y regla de control
    lx, ly = (135, 182) if libro else (10, 222)
    c += f'<line x1="{lx}" y1="{ly}" x2="{lx + 14}" y2="{ly}" stroke="{TXT}" stroke-width="0.6"/>' + tm(lx + 17, ly + 1, 'corta', 2.8, TXT, 'normal', 'start')
    c += f'<line x1="{lx + 34}" y1="{ly}" x2="{lx + 48}" y2="{ly}" {doblez}/>' + tm(lx + 51, ly + 1, 'dobla', 2.8, TXT, 'normal', 'start')
    c += f'<line x1="{lx + 68}" y1="{ly}" x2="{lx + 82}" y2="{ly}" stroke="{GRIS}" stroke-width="0.35" stroke-dasharray="1.2 1.2"/>' + tm(lx + 85, ly + 1, 'pegado: no cortes', 2.8, TXT, 'normal', 'start')
    c += f'<rect x="{lx}" y="{ly + 4.5}" width="14" height="4" fill="{AMA}" fill-opacity="0.25" stroke="{BORDE}" stroke-width="0.35" stroke-dasharray="1.2 1.2"/>' + tm(lx + 17, ly + 8, 'amarillo: se pega por DEBAJO del cartón', 2.8, TXT, 'normal', 'start')
    c += f'<rect x="{lx}" y="{ly + 10.5}" width="14" height="4" fill="none" stroke="{GRIS}" stroke-width="0.35" stroke-dasharray="1.2 1.2"/>' + tm(lx + 17, ly + 14, 'gris: se pega por ENCIMA del cartón', 2.8, TXT, 'normal', 'start')
    ry = 206 if libro else 246
    c += f'<line x1="{lx}" y1="{ry}" x2="{lx + 50}" y2="{ry}" stroke="{TXT}" stroke-width="0.5"/>' + ''.join(
        f'<line x1="{lx + k * 10}" y1="{ry - 2.5}" x2="{lx + k * 10}" y2="{ry + 2.5}" stroke="{TXT}" stroke-width="0.5"/>' for k in range(6)) + ''.join(
        f'<line x1="{lx + k * 5}" y1="{ry - 1.2}" x2="{lx + k * 5}" y2="{ry + 1.2}" stroke="{TXT}" stroke-width="0.3"/>' for k in range(1, 10, 2))
    c += tm(lx, ry + 7, 'Regla de control: esta línea debe medir 5 cm exactos', 2.8, TXT, 'bold', 'start')
    return c


def molde(para_imprimir=False):
    global FK
    if para_imprimir:
        FK = 1.0
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {MOLDE_W} {MOLDE_H}" width="{MOLDE_W}mm" height="{MOLDE_H}mm">{molde_cuerpo()}</svg>'
    FK = 1.3                       # versión apaisada para la página del libro (no está a escala)
    cuerpo = molde_cuerpo(libro=True); FK = 1.0
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 222" width="1360" height="888">'
            f'<rect width="340" height="222" fill="#FFFFFF"/>{cuerpo}</svg>')


# ---------------------------------------------------------------- vistas del robot (3 px por mm)
def vista_lateral():
    E, suelo, xf = 3.0, 360, 150           # xf: borde delantero de la placa
    xr = xf + LARGO * E
    y_placa = suelo - 22 * E
    c = f'<line x1="40" y1="{suelo}" x2="860" y2="{suelo}" stroke="{TXT}" stroke-width="3"/>' + ''.join(f'<line x1="{60 + k * 40}" y1="{suelo}" x2="{48 + k * 40}" y2="{suelo + 12}" stroke="{GRIS}" stroke-width="1.5"/>' for k in range(21))
    eje_x = xf + 139 * E
    # motor y rueda
    c += f'<rect x="{xf + 80 * E}" y="{y_placa + 3 * E}" width="{70 * E}" height="{18 * E}" rx="6" fill="{AMA}" stroke="{TXT}" stroke-width="2.5"/>'
    c += f'<circle cx="{eje_x}" cy="{suelo - 32.5 * E}" r="{32.5 * E}" fill="#2A2A30" opacity="0.92"/><circle cx="{eje_x}" cy="{suelo - 32.5 * E}" r="{19 * E}" fill="{AMA}" stroke="{TXT}" stroke-width="2.5"/><circle cx="{eje_x}" cy="{suelo - 32.5 * E}" r="6" fill="#FFFFFF" stroke="{TXT}" stroke-width="2"/>'
    # placa
    c += f'<rect x="{xf}" y="{y_placa}" width="{LARGO * E}" height="{3 * E}" fill="{KRAFT}" stroke="{BORDE}" stroke-width="2.5"/>'
    # patín (triángulo) y pestaña
    c += f'<polygon points="{xf + 20},{y_placa + 3 * E} {xf + 20 + 28 * E},{y_placa + 3 * E} {xf + 20 + 14 * E},{suelo}" fill="{KRAFT2}" stroke="{BORDE}" stroke-width="2.5" stroke-linejoin="round"/>'
    c += f'<rect x="{xf - 3 * E}" y="{y_placa}" width="{3 * E}" height="{17 * E}" fill="{KRAFT}" stroke="{BORDE}" stroke-width="2.5"/><rect x="{xf - 3 * E - 14}" y="{suelo - 5 * E - 30}" width="14" height="30" rx="2" fill="{AZUL}" stroke="{TXT}" stroke-width="2"/>'
    # encima: soporte de ojos, protoboard con Pico, portapilas
    c += f'<rect x="{xf + 4}" y="{y_placa - 47 * E}" width="{3 * E}" height="{47 * E}" fill="{KRAFT}" stroke="{BORDE}" stroke-width="2.5"/><rect x="{xf - 14}" y="{y_placa - 42 * E}" width="20" height="{20 * E}" rx="3" fill="{VIO}" stroke="{VIOP}" stroke-width="2"/>'
    c += f'<rect x="{xf + 12 * E + 20}" y="{y_placa - 9 * E}" width="{55 * E}" height="{9 * E}" rx="3" fill="#F7F5EF" stroke="{TXT}" stroke-width="2.5"/><rect x="{xf + 12 * E + 34}" y="{y_placa - 9 * E - 14}" width="{51 * E - 20}" height="12" rx="2" fill="{VERDE}" stroke="#0E5A2E" stroke-width="2"/>'
    c += f'<rect x="{xf + 88 * E}" y="{y_placa - 19 * E}" width="{70 * E}" height="{19 * E}" rx="4" fill="#22242C" stroke="{TXT}" stroke-width="2.5"/>' + pila(xf + 88 * E + 20, y_placa - 19 * E + 12, 150, 30)
    def rot(x, y, w, a, px, py, abajo=True):
        return caja(x, y, w, 40, LILA) + t(x + w / 2, y + 27, a, 16, VIOP, 'bold') + flecha(x + w / 2, y + (40 if abajo else 0), px, py, VIO, 2.5)
    c += rot(20, 20, 190, 'Ojos y su soporte', xf - 4, y_placa - 34 * E)
    c += rot(240, 20, 200, 'Protoboard y Pico', xf + 12 * E + 100, y_placa - 9 * E - 16)
    c += rot(470, 20, 190, 'Portapilas', xf + 88 * E + 110, y_placa - 19 * E - 2)
    c += rot(690, 110, 190, 'Rueda motriz', eje_x + 60, suelo - 150)
    c += rot(20, 400, 220, 'Sensores de línea', xf - 3 * E - 8, suelo - 5 * E + 4, False)
    c += rot(260, 400, 160, 'Patín', xf + 20 + 14 * E, suelo - 6, False)
    c += rot(440, 400, 210, 'Motor, por debajo', xf + 100 * E, y_placa + 21 * E, False)
    c += t(xf - 60, y_placa + 4, 'FRENTE', 14, GRIS, 'bold') + t(xr + 62, y_placa + 4, 'ATRÁS', 14, GRIS, 'bold')
    return svg(900, 455, c)


def vista_inferior():
    E, x0, y0 = 2.6, 280, 70
    w, h = ANCHO * E, LARGO * E
    c = f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="{KRAFT}" stroke="{BORDE}" stroke-width="3"/>'
    px = x0 + (ANCHO - PEST_A) / 2 * E
    c += f'<rect x="{px}" y="{y0 - 14}" width="{PEST_A * E}" height="14" fill="{KRAFT2}" stroke="{BORDE}" stroke-width="2.5"/>' + ''.join(f'<rect x="{px + 12 + k * 50}" y="{y0 - 12}" width="30" height="10" rx="2" fill="{AZUL}" stroke="{TXT}" stroke-width="1.5"/>' for k in range(2))
    c += f'<rect x="{x0 + w / 2 - 14 * E}" y="{y0 + 12}" width="{28 * E}" height="{25 * E}" fill="{KRAFT2}" stroke="{BORDE}" stroke-width="2.5"/>' + t(x0 + w / 2, y0 + 12 + 14 * E, 'Patín', 15, BORDE, 'bold')
    for lado in (0, 1):
        mx = x0 + (0 if lado == 0 else w - 22 * E)
        c += f'<rect x="{mx}" y="{y0 + 80 * E}" width="{22 * E}" height="{70 * E}" rx="6" fill="{AMA}" stroke="{TXT}" stroke-width="2.5"/>'
        rx = x0 - 29 * E - 8 if lado == 0 else x0 + w + 8
        c += f'<rect x="{rx}" y="{y0 + 139 * E - 32.5 * E}" width="{29 * E}" height="{65 * E}" rx="10" fill="#2A2A30"/>'
        c += f'<rect x="{min(rx + 29 * E, mx) if lado == 0 else mx + 22 * E}" y="{y0 + 139 * E - 5}" width="8" height="10" fill="#FFFFFF" stroke="{TXT}" stroke-width="1.5"/>'
        cx = mx + 22 * E if lado == 0 else mx
        for k, col in enumerate((ROJO, TXT)):
            c += f'<path d="M{cx} {y0 + 92 * E + k * 10} C{x0 + w / 2} {y0 + 92 * E + k * 10} {x0 + w / 2 + (-6 if lado == 0 else 6)} {y0 + 86 * E} {x0 + w / 2 + (-4 if lado == 0 else 4)} {y0 + 77 * E}" fill="none" stroke="{col}" stroke-width="3.5"/>'
    c += f'<circle cx="{x0 + w / 2}" cy="{y0 + 77 * E}" r="{4 * E}" fill="#FFFFFF" stroke="{TXT}" stroke-width="2.5"/>'
    c += f'<line x1="{x0 - 110}" y1="{y0 + 139 * E}" x2="{x0 + w + 110}" y2="{y0 + 139 * E}" stroke="{ROJO}" stroke-width="1.5" stroke-dasharray="10 5 2 5"/>'
    def rot(x, y, wd, a, b, px_, py_, lado):
        return caja(x, y, wd, 62, LILA) + t(x + wd / 2, y + 26, a, 16, VIOP, 'bold') + t(x + wd / 2, y + 48, b, 13, GRIS) + flecha(x + wd if lado == 'izq' else x, y + 31, px_, py_, VIO, 2.5)
    c += rot(10, 40, 180, 'Sensores de línea', 'en la pestaña doblada', px + 20, y0 - 8, 'izq')
    c += rot(710, 60, 180, 'Agujero', 'los cables suben por aquí', x0 + w / 2 + 12, y0 + 77 * E, 'der')
    c += rot(10, 200, 180, 'Motor', 'pegado con cinta doble faz', x0 + 8, y0 + 100 * E, 'izq')
    c += rot(710, 330, 180, 'Las dos ruedas', 'en la misma línea', x0 + w + 8 + 29 * E, y0 + 139 * E, 'der')
    c += t(x0 + w / 2, y0 + h - 16, 'ATRÁS', 14, BORDE, 'bold') + t(x0 + w / 2, y0 + 56 + 25 * E, 'FRENTE', 14, BORDE, 'bold')
    c += t(450, y0 + h + 34, 'Tón visto desde abajo', 16, VIOP, 'bold')
    return svg(900, y0 + h + 50, c)


# ---------------------------------------------------------------- energía y cableado
def energia():
    c = caja(30, 110, 170, 90, '#22242C', TXT, 3) + pila(48, 124, 120, 24) + pila(48, 158, 120, 24) + t(115, 232, 'Pilas AA', 17, TXT, 'bold') + t(115, 254, '4,5 a 4,8 V', 14, GRIS)
    c += f'<path d="M200 140 L330 140 L330 60 L470 60" fill="none" stroke="{ROJO}" stroke-width="9" stroke-linejoin="round"/>' + flecha(470, 60, 500, 60, ROJO, 9)
    c += caja(505, 25, 170, 70, '#C23B3B', TXT, 3) + t(590, 56, 'Controlador', 17, '#FFFFFF', 'bold') + t(590, 78, 'de motores', 14, '#FFFFFF')
    c += flecha(675, 60, 730, 60, ROJO, 9) + caja(735, 25, 145, 70, AMA, TXT, 3) + t(807, 66, 'Motores', 17, TXT, 'bold')
    c += t(400, 44, 'camino ancho: mucha corriente', 13, ROJO, 'bold')
    c += f'<path d="M200 170 L330 170 L330 250 L372 250" fill="none" stroke="{ROJO}" stroke-width="4" stroke-linejoin="round"/>'
    c += f'<rect x="372" y="236" width="58" height="28" rx="5" fill="#22242C" stroke="{TXT}" stroke-width="2"/><rect x="412" y="236" width="9" height="28" fill="#DADBE3"/>' + t(401, 290, 'diodo', 14, GRIS)
    c += flecha(430, 250, 500, 250, ROJO, 4)
    c += caja(505, 215, 170, 70, VERDE, '#0E5A2E', 3) + t(590, 246, 'Pico', 17, '#FFFFFF', 'bold') + t(590, 268, 'la baja a 3,3 V', 14, '#FFFFFF')
    c += flecha(675, 250, 730, 250, AZUL, 4) + caja(735, 215, 145, 70, LILA, VIO, 3) + t(807, 256, 'Sensores', 17, VIOP, 'bold')
    c += t(400, 224, 'camino fino: poca corriente', 13, GRIS, 'bold')
    c += f'<path d="M590 95 L590 215" fill="none" stroke="{VIO}" stroke-width="3" stroke-dasharray="7 5"/>' + t(600, 160, 'órdenes', 14, VIOP, 'bold', 'start')
    return svg(900, 305, c)


def diodo():
    c = f'<line x1="120" y1="80" x2="780" y2="80" stroke="#9A9CA8" stroke-width="8"/>'
    c += f'<rect x="330" y="40" width="240" height="80" rx="12" fill="#22242C" stroke="{TXT}" stroke-width="3"/><rect x="505" y="40" width="34" height="80" fill="#DADBE3"/>'
    c += flecha(150, 150, 760, 150, ROJO, 5) + t(450, 180, 'la electricidad solo pasa en este sentido', 16, ROJO, 'bold')
    c += caja(20, 45, 110, 70, '#22242C', TXT, 3) + t(75, 87, 'Pilas +', 17, '#FFFFFF', 'bold')
    c += caja(770, 45, 110, 70, VERDE, '#0E5A2E', 3) + t(825, 78, 'Pico', 17, '#FFFFFF', 'bold') + t(825, 100, 'pin 39', 14, '#FFFFFF')
    c += flecha(522, 6, 522, 36, VIO, 3) + t(640, 22, 'la franja mira hacia la Pico', 16, VIOP, 'bold')
    return svg(900, 195, c)


def cableado():
    NAR, CEL, MOR, AMR = '#E8862A', '#2BA6C9', '#8E44D6', '#C9A400'
    c = ''
    # Pico (USB arriba): pines 1–20 a la izquierda, 21–40 a la derecha
    c += f'<rect x="360" y="70" width="170" height="470" rx="10" fill="{VERDE}" stroke="#0E5A2E" stroke-width="4"/><rect x="415" y="52" width="60" height="44" rx="5" fill="#C9CCD6" stroke="{TXT}" stroke-width="3"/>' + t(445, 320, 'Pico', 22, '#FFFFFF', 'bold') + t(445, 345, 'USB arriba', 13, '#D8F0E0')
    def pad(lado, y, nombre, pin):
        x = 360 if lado == 'izq' else 530
        s = f'<rect x="{x - 9}" y="{y - 9}" width="18" height="18" rx="4" fill="#F2C94C" stroke="#7A5C00" stroke-width="2"/>'
        return s + (mono(x + 16, y + 5, nombre, 14, '#FFFFFF', 'start') if lado == 'izq' else mono(x - 16, y + 5, nombre, 14, '#FFFFFF', 'end')) + t(x - 18 if lado == 'izq' else x + 18, y - 12, f'pin {pin}', 11, GRIS, 'normal', 'end' if lado == 'izq' else 'start')
    ys = {10: 330, 11: 370, 12: 410, 13: 450}
    for gp, pin in ((10, 14), (11, 15), (12, 16), (13, 17)):
        c += pad('izq', ys[gp], f'GP{gp}', pin)
    c += pad('der', 120, 'VSYS', 39) + pad('der', 165, 'GND', 38)
    # rieles
    c += f'<line x1="690" y1="40" x2="690" y2="560" stroke="{ROJO}" stroke-width="7" stroke-linecap="round"/><line x1="640" y1="40" x2="640" y2="560" stroke="{TXT}" stroke-width="7" stroke-linecap="round"/>'
    c += t(690, 584, 'riel +', 14, ROJO, 'bold') + t(640, 584, 'riel −', 14, TXT, 'bold')
    # pilas
    c += caja(740, 250, 140, 110, '#22242C', TXT, 3) + pila(752, 266, 106, 22) + pila(752, 296, 106, 22) + pila(752, 326, 106, 22) + t(810, 384, 'Portapilas', 15, TXT, 'bold')
    c += f'<path d="M740 280 L690 280" stroke="{ROJO}" stroke-width="5" fill="none"/><path d="M740 330 L640 330" stroke="{TXT}" stroke-width="5" fill="none"/>'
    c += f'<circle cx="690" cy="280" r="7" fill="{ROJO}"/><circle cx="640" cy="330" r="7" fill="{TXT}"/>'
    # diodo: riel + → VSYS ; GND → riel −
    c += f'<path d="M690 120 L539 120" stroke="{ROJO}" stroke-width="5" fill="none"/><rect x="578" y="107" width="46" height="26" rx="5" fill="#22242C" stroke="{TXT}" stroke-width="2"/><rect x="584" y="107" width="8" height="26" fill="#DADBE3"/><circle cx="690" cy="120" r="7" fill="{ROJO}"/>'
    c += t(601, 98, 'diodo', 13, GRIS, 'bold')
    c += f'<path d="M539 165 L640 165" stroke="{TXT}" stroke-width="5" fill="none"/><circle cx="640" cy="165" r="7" fill="{TXT}"/>'
    # controlador
    c += caja(70, 290, 170, 200, '#C23B3B', TXT, 3) + t(155, 400, 'Controlador', 17, '#FFFFFF', 'bold') + t(155, 422, 'de motores', 14, '#FFFFFF')
    for k, (gp, col) in enumerate(((10, NAR), (11, AMR), (12, CEL), (13, MOR))):
        y = ys[gp]
        c += f'<path d="M240 {y} L351 {y}" stroke="{col}" stroke-width="5" fill="none"/><rect x="231" y="{y - 9}" width="18" height="18" rx="4" fill="#F2C94C" stroke="#7A5C00" stroke-width="2"/>' + mono(226, y + 5, f'IN{k + 1}', 13, '#FFFFFF', 'end')
    # alimentación del controlador por arriba
    c += f'<path d="M110 290 L110 22 L690 22 L690 40" stroke="{ROJO}" stroke-width="5" fill="none" stroke-linejoin="round"/><path d="M190 290 L190 40 L640 40" stroke="{TXT}" stroke-width="5" fill="none" stroke-linejoin="round"/>'
    c += f'<rect x="101" y="281" width="18" height="18" rx="4" fill="#F2C94C" stroke="#7A5C00" stroke-width="2"/><rect x="181" y="281" width="18" height="18" rx="4" fill="#F2C94C" stroke="#7A5C00" stroke-width="2"/>' + mono(110, 318, 'VM', 13, '#FFFFFF') + mono(190, 318, 'GND', 13, '#FFFFFF')
    # motores
    for k, (x, nombre) in enumerate(((20, 'Motor izquierdo'), (170, 'Motor derecho'))):
        c += caja(x, 540, 130, 50, AMA, TXT, 3) + t(x + 65, 571, nombre, 14, TXT, 'bold')
        for j, col in enumerate((ROJO, TXT)):
            xx = 95 + k * 80 + j * 30
            c += f'<path d="M{xx} 490 L{xx} 515 L{x + 45 + j * 40} 515 L{x + 45 + j * 40} 540" stroke="{col}" stroke-width="4" fill="none" stroke-linejoin="round"/><rect x="{xx - 8}" y="474" width="16" height="16" rx="3" fill="#F2C94C" stroke="#7A5C00" stroke-width="2"/>'
    c += mono(110, 468, 'MOTOR A', 11, '#FFFFFF') + mono(190, 468, 'MOTOR B', 11, '#FFFFFF')
    c += t(300, 486, 'cuatro cables de órdenes', 13, GRIS, 'bold')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 14 900 583" width="900" height="583">'
            f'<rect y="14" width="900" height="583" fill="#FFFFFF"/>{c}</svg>')


SALIDAS = {
    'parte3/diagramas/molde-chasis.svg': molde(),
    'moldes/molde-chasis-borrador.svg': molde(True),
    'parte3/diagramas/vista-lateral.svg': vista_lateral(),
    'parte3/diagramas/vista-inferior.svg': vista_inferior(),
    'parte3/diagramas/energia.svg': energia(),
    'parte3/diagramas/diodo.svg': diodo(),
    'parte3/diagramas/cableado.svg': cableado(),
}
for ruta, contenido in SALIDAS.items():
    p = RAIZ / ruta; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(contenido, encoding='utf-8')
print(len(SALIDAS), 'archivos')
