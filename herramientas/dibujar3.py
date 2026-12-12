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
PEST_A, PEST_L = 60, 30            # pestaña de los 3 sensores de línea (paso ~15 mm)
MOLDE_W, MOLDE_H = 196, 272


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
    x0, y0 = 10, 52
    px = x0 + (ANCHO - PEST_A) / 2
    c = tm(W / 2, 8, 'Molde del chasis de Tón · BORRADOR 0.3', 4.6, VIOP, 'bold')
    c += tm(W / 2, 14.5, 'Medidas estimadas: comprueba con tus piezas antes de cortar. Imprime al 100 %, sin «ajustar a la página».', 2.7, GRIS)
    # placa + pestaña (una sola pieza)
    c += (f'<path d="M{x0} {y0} L{px} {y0} L{px} {y0 - PEST_L} L{px + PEST_A} {y0 - PEST_L} L{px + PEST_A} {y0} L{x0 + ANCHO} {y0} '
          f'L{x0 + ANCHO} {y0 + LARGO} L{x0} {y0 + LARGO} Z" {corte}/>')
    c += f'<line x1="{px}" y1="{y0}" x2="{px + PEST_A}" y2="{y0}" {doblez}/>'
    c += tm(px + PEST_A / 2, y0 - PEST_L + 9, 'Pestaña', 3, TXT, 'bold') + tm(px + PEST_A / 2, y0 - PEST_L + 15, '3 sensores, 15 mm entre centros', 2.4, GRIS) + tm(px + PEST_A / 2, y0 - 4, 'dobla hacia abajo', 2.4, VIO)
    c += tm(x0 + 6, y0 + 7, 'FRENTE', 3.4, VIOP, 'bold', 'start') + tm(x0 + 6, y0 + LARGO - 4, 'ATRÁS', 3.4, VIOP, 'bold', 'start')
    # zonas de pegado (cara de arriba)
    c += f'<rect x="{x0 + 11}" y="{y0 + 12}" width="83" height="55" rx="1.5" {zona}/>' + tm(x0 + ANCHO / 2, y0 + 38, 'Protoboard', 3.4, TXT, 'bold') + tm(x0 + ANCHO / 2, y0 + 43, 'encima', 2.6, GRIS)
    c += f'<rect x="{x0 + 24.5}" y="{y0 + 88}" width="56" height="62" rx="1.5" {zona}/>' + tm(x0 + ANCHO / 2, y0 + 116, 'Portapilas 3 AA', 3.2, TXT, 'bold') + tm(x0 + ANCHO / 2, y0 + 122, 'ENCIMA del cartón', 2.6, GRIS)
    # motores (debajo) y eje
    for mx in (x0, x0 + ANCHO - 22):
        c += f'<rect x="{mx}" y="{y0 + 80}" width="22" height="70" fill="{AMA}" fill-opacity="0.25" stroke="{BORDE}" stroke-width="0.35" stroke-dasharray="1.2 1.2"/>'
        c += tm(mx + 11, y0 + 112, 'Motor: DEBAJO', 2.6, BORDE, 'bold', 'middle', -90 if mx == x0 else 90)
    c += f'<line x1="{x0 - 6}" y1="{y0 + 139}" x2="{x0 + ANCHO + 6}" y2="{y0 + 139}" stroke="{ROJO}" stroke-width="0.35" stroke-dasharray="4 1.5 1 1.5"/>' + tm(x0 + ANCHO + 7, y0 + 136.5, 'eje', 2.5, ROJO, 'normal', 'start')
    # pasacables y dirección de las ondas
    c += f'<circle cx="{x0 + ANCHO / 2}" cy="{y0 + 77}" r="4" fill="#FFFFFF" stroke="{TXT}" stroke-width="0.5"/>' + tm(x0 + ANCHO / 2 + 6, y0 + 75.5, 'agujero para cables', 2.4, GRIS, 'normal', 'start') + tm(x0 + ANCHO / 2 + 6, y0 + 80.5, '(con un lápiz)', 2.4, GRIS, 'normal', 'start')
    c += (f'<line x1="{x0 + 40}" y1="{y0 + 162}" x2="{x0 + 85}" y2="{y0 + 162}" stroke="{VIO}" stroke-width="0.5"/>'
          f'<polygon points="{x0 + 85},{y0 + 160.8} {x0 + 88},{y0 + 162} {x0 + 85},{y0 + 163.2}" fill="{VIO}"/><polygon points="{x0 + 40},{y0 + 160.8} {x0 + 37},{y0 + 162} {x0 + 40},{y0 + 163.2}" fill="{VIO}"/>')
    c += tm(x0 + 62.5, y0 + 158.5, 'las ondas del cartón van en esta dirección', 2.4, VIO)
    # cotas
    c += tm(x0 + ANCHO / 2, y0 + LARGO + 5, f'{ANCHO} mm', 3, GRIS) + tm(x0 - 3, y0 + LARGO / 2, f'{LARGO} mm', 3, GRIS, 'normal', 'middle', -90)
    # soporte de los ojos
    sx, sy = (135, 45) if libro else (128, 45)
    c += f'<rect x="{sx}" y="{sy}" width="56" height="72" {corte}/><line x1="{sx}" y1="{sy + 47}" x2="{sx + 56}" y2="{sy + 47}" {doblez}/>'
    c += tm(sx + 28, sy + 20, 'Soporte de los ojos', 3.2, TXT, 'bold') + tm(sx + 28, sy + 25, 'aquí va el sensor de distancia', 2.5, GRIS) + tm(sx + 28, sy + 44.5, 'dobla en ángulo recto', 2.4, VIO) + tm(sx + 28, sy + 61, 'base: se pega al frente', 2.5, GRIS)
    c += tm(sx + 28, sy + 77, '56 × 72 mm', 2.8, GRIS)
    c += (f'<line x1="{sx + 14}" y1="{sy + 36}" x2="{sx + 42}" y2="{sy + 36}" stroke="{VIO}" stroke-width="0.5"/>' f'<polygon points="{sx + 42},{sy + 36 - 1.2} {sx + 42 + 3},{sy + 36} {sx + 42},{sy + 36 + 1.2}" fill="{VIO}"/><polygon points="{sx + 14},{sy + 36 - 1.2} {sx + 14 - 3},{sy + 36} {sx + 14},{sy + 36 + 1.2}" fill="{VIO}"/>') + tm(sx + 28, sy + 33, 'ondas en esta dirección', 2.3, VIO)
    # tira del patín
    tx, ty = (215, 45) if libro else (128, 135)
    c += f'<rect x="{tx}" y="{ty}" width="25" height="118" {corte}/>'
    for k in (28, 56, 84):
        c += f'<line x1="{tx}" y1="{ty + k}" x2="{tx + 25}" y2="{ty + k}" {doblez}/>'
    c += tm(tx + 12.5, ty + 14, 'Patín', 3.2, TXT, 'bold') + tm(tx + 12.5, ty + 104, 'pega aquí', 2.5, GRIS)
    c += tm(tx + 30, ty + 20, 'Tira del patín', 3.2, TXT, 'bold', 'start') + tm(tx + 30, ty + 25.5, 'Dobla en las tres líneas,', 2.6, GRIS, 'normal', 'start') + tm(tx + 30, ty + 31, 'forma un triángulo y', 2.6, GRIS, 'normal', 'start') + tm(tx + 30, ty + 36.5, 'ciérralo con cinta.', 2.6, GRIS, 'normal', 'start')
    c += tm(tx + 30, ty + 44, '25 × 118 mm', 2.8, GRIS, 'normal', 'start')
    c += (f'<line x1="{tx + 6}" y1="{ty + 44}" x2="{tx + 19}" y2="{ty + 44}" stroke="{VIO}" stroke-width="0.5"/>' f'<polygon points="{tx + 19},{ty + 44 - 1.2} {tx + 19 + 3},{ty + 44} {tx + 19},{ty + 44 + 1.2}" fill="{VIO}"/><polygon points="{tx + 6},{ty + 44 - 1.2} {tx + 6 - 3},{ty + 44} {tx + 6},{ty + 44 + 1.2}" fill="{VIO}"/>') + tm(tx + 12.5, ty + 40, 'ondas', 2.3, VIO)
    # leyenda y regla de control
    lx, ly = (135, 182) if libro else (10, 232)
    c += f'<line x1="{lx}" y1="{ly}" x2="{lx + 14}" y2="{ly}" stroke="{TXT}" stroke-width="0.6"/>' + tm(lx + 17, ly + 1, 'corta', 2.8, TXT, 'normal', 'start')
    c += f'<line x1="{lx + 34}" y1="{ly}" x2="{lx + 48}" y2="{ly}" {doblez}/>' + tm(lx + 51, ly + 1, 'dobla', 2.8, TXT, 'normal', 'start')
    c += f'<line x1="{lx + 68}" y1="{ly}" x2="{lx + 82}" y2="{ly}" stroke="{GRIS}" stroke-width="0.35" stroke-dasharray="1.2 1.2"/>' + tm(lx + 85, ly + 1, 'pegado: no cortes', 2.8, TXT, 'normal', 'start')
    c += f'<rect x="{lx}" y="{ly + 4.5}" width="14" height="4" fill="{AMA}" fill-opacity="0.25" stroke="{BORDE}" stroke-width="0.35" stroke-dasharray="1.2 1.2"/>' + tm(lx + 17, ly + 8, 'amarillo: se pega por DEBAJO del cartón', 2.8, TXT, 'normal', 'start')
    c += f'<rect x="{lx}" y="{ly + 10.5}" width="14" height="4" fill="none" stroke="{GRIS}" stroke-width="0.35" stroke-dasharray="1.2 1.2"/>' + tm(lx + 17, ly + 14, 'gris: se pega por ENCIMA del cartón', 2.8, TXT, 'normal', 'start')
    ry = 206 if libro else 256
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
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 232" width="1360" height="928">'
            f'<rect width="340" height="232" fill="#FFFFFF"/>{cuerpo}</svg>')


# ---------------------------------------------------------------- vistas del robot (3 px por mm)
def vista_lateral(rotulos=True):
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
    if not rotulos:
        return c
    def num(cx, cy, n):
        return f'<circle cx="{cx}" cy="{cy}" r="14" fill="{VIO}" stroke="#FFFFFF" stroke-width="2"/>' + t(cx, cy + 5, str(n), 15, '#FFFFFF', 'bold')
    puntos = ((112, 196), (290, 238), (392, 252), (692, 200), (104, 332), (212, 394), (495, 394))
    nombres = ('Ojos y su soporte', 'Pico y DRV8833 en la protoboard', 'Portapilas 3 AA', 'Rueda motriz, por fuera del chasis', '3 sensores de línea', 'Patín', 'Motor, por debajo')
    for n, (px, py) in enumerate(puntos): c += num(px, py, n + 1)
    for n, a in enumerate(nombres):
        lx = 40 + (n % 2) * 440; ly = 450 + (n // 2) * 36
        c += num(lx + 14, ly, n + 1) + t(lx + 40, ly + 6, a, 16, VIOP, 'bold', 'start')
    c += t(xf - 60, y_placa + 4, 'FRENTE', 14, GRIS, 'bold') + t(xr + 62, y_placa + 4, 'ATRÁS', 14, GRIS, 'bold')
    return svg(900, 580, c)


def vista_inferior():
    E, x0, y0 = 2.6, 280, 70
    w, h = ANCHO * E, LARGO * E
    c = f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="{KRAFT}" stroke="{BORDE}" stroke-width="3"/>'
    px = x0 + (ANCHO - PEST_A) / 2 * E
    c += f'<rect x="{px}" y="{y0 - 14}" width="{PEST_A * E}" height="14" fill="{KRAFT2}" stroke="{BORDE}" stroke-width="2.5"/>' + ''.join(f'<rect x="{px + PEST_A * E / 2 - 13 + (k - 1) * 20 * E}" y="{y0 - 12}" width="26" height="10" rx="2" fill="{AZUL}" stroke="{TXT}" stroke-width="1.5"/>' for k in range(3))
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
    def num(cx, cy, n):
        return f'<circle cx="{cx}" cy="{cy}" r="14" fill="{VIO}" stroke="#FFFFFF" stroke-width="2"/>' + t(cx, cy + 5, str(n), 15, '#FFFFFF', 'bold')
    for n, (px_, py_) in enumerate(((316, 40), (452, 250), (250, 300), (600, 326))): c += num(px_, py_, n + 1)
    for n, (a, b) in enumerate((('Sensores de línea', 'en la pestaña doblada'), ('Agujero', 'los cables suben por aquí'), ('Motor', 'pegado con cinta doble faz'), ('Las dos ruedas', 'en la misma línea'))):
        ly = 80 + n * 70
        c += num(690, ly, n + 1) + t(714, ly - 2, a, 16, VIOP, 'bold', 'start') + t(714, ly + 18, b, 13, GRIS, 'normal', 'start')
    c += t(x0 + w / 2, y0 + h - 16, 'ATRÁS', 14, BORDE, 'bold') + t(x0 + w / 2, y0 + 56 + 25 * E, 'FRENTE', 14, BORDE, 'bold')
    c += t(450, y0 + h + 34, 'Tón visto desde abajo', 16, VIOP, 'bold')
    return svg(900, y0 + h + 50, c)


def real_y_mascota():
    import dibujar as dd
    c = f'<g transform="translate(-10 40) scale(0.62)">{vista_lateral(False)}</g>'
    c += t(270, 30, 'El Tón real que vas a construir', 18, VIOP, 'bold')
    for x, y, txt, col, px, py in ((20, 300, 'SIENTE: ojos y 3 sensores de línea', '#1E7FB8', 80, 250), (20, 340, 'DECIDE: la Pico 2 W', VIO, 150, 180), (20, 380, 'ACTÚA: 2 motores y 2 ruedas', '#C0562B', 290, 210)):
        c += f'<circle cx="{x + 8}" cy="{y - 6}" r="8" fill="{col}"/>' + t(x + 24, y, txt, 16, col, 'bold', 'start')
    c += f'<line x1="560" y1="20" x2="560" y2="400" stroke="{GRIS}" stroke-width="2" stroke-dasharray="6 6"/>'
    c += dd.ton(735, 330, 0.95, 'feliz') + t(735, 30, 'Tón mascota', 18, VIOP, 'bold') + t(735, 372, 'te habla en los globos;', 14, GRIS) + t(735, 392, 'el robot real no tiene brazos', 14, GRIS)
    return svg(900, 410, c)


# ---------------------------------------------------------------- energía y cableado
def energia():
    c = caja(30, 104, 170, 102, '#22242C', TXT, 3) + pila(48, 114, 120, 24) + pila(48, 142, 120, 24) + pila(48, 170, 120, 24) + t(115, 232, '3 pilas AA', 17, TXT, 'bold') + t(115, 254, 'unos 3,6 a 4,8 V', 14, GRIS)
    c += f'<path d="M200 140 L330 140 L330 60 L470 60" fill="none" stroke="{ROJO}" stroke-width="9" stroke-linejoin="round"/>' + flecha(470, 60, 500, 60, ROJO, 9)
    c += caja(505, 25, 170, 70, '#C23B3B', TXT, 3) + t(590, 56, 'DRV8833', 17, '#FFFFFF', 'bold') + t(590, 78, 'controlador', 14, '#FFFFFF')
    c += flecha(675, 60, 730, 60, ROJO, 9) + caja(735, 25, 145, 70, AMA, TXT, 3) + t(807, 66, 'Motores', 17, TXT, 'bold')
    c += t(400, 44, 'camino ancho: mucha corriente', 13, ROJO, 'bold')
    c += f'<path d="M200 170 L330 170 L330 250 L372 250" fill="none" stroke="{ROJO}" stroke-width="4" stroke-linejoin="round"/>'
    c += f'<rect x="208" y="118" width="70" height="74" rx="8" fill="#FFFFFF" stroke="{TXT}" stroke-width="2.5"/><rect x="226" y="128" width="34" height="50" rx="6" fill="#DADBE3" stroke="{TXT}" stroke-width="2"/><rect x="231" y="133" width="24" height="20" rx="3" fill="#1E9E5A"/>' + t(243, 212, 'interruptor', 13, TXT, 'bold')
    c += f'<rect x="372" y="236" width="58" height="28" rx="5" fill="#22242C" stroke="{TXT}" stroke-width="2"/><rect x="412" y="236" width="9" height="28" fill="#DADBE3"/>' + t(401, 226, 'diodo', 14, GRIS)
    c += flecha(430, 250, 500, 250, ROJO, 4)
    c += caja(505, 215, 170, 70, VERDE, '#0E5A2E', 3) + t(590, 246, 'Pico', 17, '#FFFFFF', 'bold') + t(590, 268, 'la baja a 3,3 V', 14, '#FFFFFF')
    c += flecha(675, 250, 730, 250, AZUL, 4) + caja(735, 215, 145, 70, LILA, VIO, 3) + t(807, 256, 'Sensores', 17, VIOP, 'bold')
    c += t(220, 292, 'camino fino: poca corriente', 13, GRIS, 'bold', 'start')
    c += f'<path d="M590 95 L590 215" fill="none" stroke="{VIO}" stroke-width="3" stroke-dasharray="7 5"/>' + t(600, 160, 'órdenes', 14, VIOP, 'bold', 'start')
    return svg(900, 305, c)


def diodo():
    c = f'<line x1="120" y1="80" x2="780" y2="80" stroke="#9A9CA8" stroke-width="8"/>'
    c += f'<rect x="330" y="40" width="240" height="80" rx="12" fill="#22242C" stroke="{TXT}" stroke-width="3"/><rect x="505" y="40" width="34" height="80" fill="#DADBE3"/>'
    c += flecha(150, 150, 760, 150, ROJO, 5) + t(450, 180, 'la corriente solo pasa en este sentido', 16, ROJO, 'bold')
    c += caja(20, 45, 110, 70, '#22242C', TXT, 3) + t(75, 87, 'Pilas +', 17, '#FFFFFF', 'bold')
    c += caja(770, 45, 110, 70, VERDE, '#0E5A2E', 3) + t(825, 78, 'Pico', 17, '#FFFFFF', 'bold') + t(825, 100, 'pin 39', 14, '#FFFFFF')
    c += flecha(522, 6, 522, 36, VIO, 3) + t(640, 22, 'la franja mira hacia la Pico', 16, VIOP, 'bold')
    return svg(900, 195, c)


def cableado():
    NAR, CEL, MOR, AMR, ROS = '#E8862A', '#2BA6C9', '#8E44D6', '#C9A400', '#D9468F'
    c = ''
    def num(x, y, n):
        return f'<circle cx="{x}" cy="{y}" r="14" fill="#FFFFFF" stroke="{TXT}" stroke-width="2"/>' + t(x, y + 4.5, str(n), 12, TXT, 'bold')
    # Pico (USB arriba): pines 1–20 a la izquierda, 21–40 a la derecha
    c += f'<rect x="360" y="70" width="170" height="470" rx="10" fill="{VERDE}" stroke="#0E5A2E" stroke-width="4"/><rect x="415" y="52" width="60" height="44" rx="5" fill="#C9CCD6" stroke="{TXT}" stroke-width="3"/>' + t(445, 230, 'Pico 2 W', 20, '#FFFFFF', 'bold') + t(445, 254, 'USB arriba', 13, '#D8F0E0')
    def pad(lado, y, nombre, pin):
        x = 360 if lado == 'izq' else 530
        s = f'<rect x="{x - 9}" y="{y - 9}" width="18" height="18" rx="4" fill="#F2C94C" stroke="#7A5C00" stroke-width="2"/>'
        etiqueta = t(x - 18, y - 12, f'pin {pin}', 11, GRIS, 'normal', 'end') if lado == 'izq' else t(x - 16, y - 15, f'pin {pin}', 11, '#D8F0E0', 'normal', 'end')
        return s + (mono(x + 16, y + 5, nombre, 14, '#FFFFFF', 'start') if lado == 'izq' else mono(x - 16, y + 5, nombre, 14, '#FFFFFF', 'end')) + etiqueta
    ys = {10: 310, 11: 350, 12: 390, 13: 430, 14: 470}
    for gp, pin in ((10, 14), (11, 15), (12, 16), (13, 17), (14, 19)):
        c += pad('izq', ys[gp], f'GP{gp}', pin)
    c += pad('der', 120, 'VSYS', 39) + pad('der', 165, 'GND', 38)
    # rieles
    c += f'<line x1="690" y1="40" x2="690" y2="560" stroke="{ROJO}" stroke-width="7" stroke-linecap="round"/><line x1="640" y1="40" x2="640" y2="560" stroke="{TXT}" stroke-width="7" stroke-linecap="round"/>'
    c += t(690, 584, 'riel +', 14, ROJO, 'bold') + t(640, 584, 'riel −', 14, TXT, 'bold')
    # portapilas con interruptor
    c += caja(740, 250, 140, 120, '#22242C', TXT, 3) + pila(752, 262, 96, 22) + pila(752, 292, 96, 22) + pila(752, 322, 96, 22)
    c += f'<rect x="856" y="296" width="18" height="26" rx="3" fill="#FFFFFF" stroke="{TXT}" stroke-width="2"/><rect x="859" y="299" width="12" height="10" fill="#1E9E5A"/>' + t(810, 392, '3 AA e interruptor', 14, TXT, 'bold')
    c += f'<path d="M740 280 L690 280" stroke="{ROJO}" stroke-width="5" fill="none"/><path d="M740 340 L640 340" stroke="{TXT}" stroke-width="5" fill="none"/>'
    c += f'<circle cx="690" cy="280" r="7" fill="{ROJO}"/><circle cx="640" cy="340" r="7" fill="{TXT}"/>' + num(716, 266, 1) + num(716, 326, 2)
    # diodo: riel + → VSYS ; GND → riel −
    c += f'<path d="M690 120 L539 120" stroke="{ROJO}" stroke-width="5" fill="none"/><rect x="560" y="107" width="46" height="26" rx="5" fill="#22242C" stroke="{TXT}" stroke-width="2"/><rect x="566" y="107" width="8" height="26" fill="#DADBE3"/><circle cx="690" cy="120" r="7" fill="{ROJO}"/>'
    c += t(583, 98, 'diodo', 13, GRIS, 'bold') + num(666, 144, 3) + num(583, 66, 4)
    c += f'<path d="M539 165 L640 165" stroke="{TXT}" stroke-width="5" fill="none"/><circle cx="640" cy="165" r="7" fill="{TXT}"/>' + num(590, 185, 5)
    # controlador
    c += caja(50, 270, 190, 240, '#C23B3B', TXT, 3) + t(108, 410, 'DRV8833', 16, '#FFFFFF', 'bold')
    for k, (gp, col, nombre) in enumerate(((10, NAR, 'AIN1'), (11, AMR, 'AIN2'), (12, CEL, 'BIN1'), (13, MOR, 'BIN2'), (14, ROS, 'SLP'))):
        y = ys[gp]
        c += f'<path d="M240 {y} L351 {y}" stroke="{col}" stroke-width="5" fill="none"/><rect x="231" y="{y - 9}" width="18" height="18" rx="4" fill="#F2C94C" stroke="#7A5C00" stroke-width="2"/>' + mono(226, y + 5, nombre, 13, '#FFFFFF', 'end') + num(268, y - 16, 8 + k)
    # alimentación del controlador por arriba
    c += f'<path d="M110 270 L110 22 L690 22 L690 40" stroke="{ROJO}" stroke-width="5" fill="none" stroke-linejoin="round"/><path d="M190 270 L190 40 L640 40" stroke="{TXT}" stroke-width="5" fill="none" stroke-linejoin="round"/>'
    c += f'<rect x="101" y="261" width="18" height="18" rx="4" fill="#F2C94C" stroke="#7A5C00" stroke-width="2"/><rect x="181" y="261" width="18" height="18" rx="4" fill="#F2C94C" stroke="#7A5C00" stroke-width="2"/>' + mono(110, 298, 'VM', 13, '#FFFFFF') + mono(190, 298, 'GND', 13, '#FFFFFF')
    c += num(110, 160, 6) + num(190, 160, 7)
    # motores
    nombres = (('AOUT1', 'AOUT2'), ('BOUT1', 'BOUT2'))
    for k, (x, nombre) in enumerate(((20, 'Motor izquierdo'), (170, 'Motor derecho'))):
        c += caja(x, 580, 130, 46, AMA, TXT, 3) + t(x + 65, 609, nombre, 14, TXT, 'bold')
        for j, col in enumerate((ROJO, TXT)):
            xx = 80 + k * 70 + j * 28
            c += f'<path d="M{xx} 510 L{xx} 548 L{x + 45 + j * 40} 548 L{x + 45 + j * 40} 580" stroke="{col}" stroke-width="4" fill="none" stroke-linejoin="round"/><rect x="{xx - 8}" y="494" width="16" height="16" rx="3" fill="#F2C94C" stroke="#7A5C00" stroke-width="2"/>'
            c += f'<text x="{xx + 4}" y="488" font-size="10" fill="#FFFFFF" font-weight="bold" font-family="Courier, monospace" transform="rotate(-90 {xx + 4} 488)">{nombres[k][j]}</text>'
            c += num(x + 45 + j * 40 + (-16 if j == 0 else 16), 564, 13 + k * 2 + j)
    c += t(296, 258, 'cinco cables', 12, GRIS, 'bold') + t(296, 274, 'de órdenes', 12, GRIS, 'bold')
    c += t(450, 650, 'Los números de los círculos son los 16 conductores de la tabla. Busca los nombres impresos en TU plaquita.', 13, GRIS)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 10 900 655" width="900" height="655">'
            f'<rect y="10" width="900" height="655" fill="#FFFFFF"/>{c}</svg>')


SALIDAS = {
    'parte3/diagramas/molde-chasis.svg': molde(),
    'moldes/molde-chasis-borrador.svg': molde(True),
    'parte3/diagramas/vista-lateral.svg': vista_lateral(),
    'parte1/diagramas/anatomia-de-ton.svg': real_y_mascota(),
    'parte3/diagramas/vista-inferior.svg': vista_inferior(),
    'parte3/diagramas/energia.svg': energia(),
    'parte3/diagramas/diodo.svg': diodo(),
    'parte3/diagramas/cableado.svg': cableado(),
}
for ruta, contenido in SALIDAS.items():
    p = RAIZ / ruta; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(contenido, encoding='utf-8')
print(len(SALIDAS), 'archivos')
