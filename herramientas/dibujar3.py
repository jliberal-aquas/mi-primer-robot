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


def molde_libro():
    """Versión del libro (no a escala): formas del molde en mm ampliadas ×2,6 y rótulos de 8 pt o más a tamaño final."""
    k = 2.6
    corte = f'fill="{KRAFT}" fill-opacity="0.35" stroke="{TXT}" stroke-width="0.7" stroke-linejoin="round"'
    doblez = f'stroke="{VIO}" stroke-width="0.8" stroke-dasharray="3 2"'
    zona = f'fill="none" stroke="{GRIS}" stroke-width="0.5" stroke-dasharray="1.5 1.5"'
    x0, y0 = 8, 40
    px = x0 + (ANCHO - PEST_A) / 2
    g = (f'<path d="M{x0} {y0} L{px} {y0} L{px} {y0 - PEST_L} L{px + PEST_A} {y0 - PEST_L} L{px + PEST_A} {y0} L{x0 + ANCHO} {y0} '
         f'L{x0 + ANCHO} {y0 + LARGO} L{x0} {y0 + LARGO} Z" {corte}/>')
    g += f'<line x1="{px}" y1="{y0}" x2="{px + PEST_A}" y2="{y0}" {doblez}/>'
    g += f'<rect x="{x0 + 11}" y="{y0 + 12}" width="83" height="55" rx="1.5" {zona}/>'
    g += f'<rect x="{x0 + 24.5}" y="{y0 + 88}" width="56" height="62" rx="1.5" {zona}/>'
    for mx in (x0, x0 + ANCHO - 22):
        g += f'<rect x="{mx}" y="{y0 + 80}" width="22" height="70" fill="{AMA}" fill-opacity="0.25" stroke="{BORDE}" stroke-width="0.5" stroke-dasharray="1.5 1.5"/>'
    g += f'<circle cx="{x0 + ANCHO / 2}" cy="{y0 + 77}" r="4" fill="#FFFFFF" stroke="{TXT}" stroke-width="0.6"/>'
    sx, sy = 140, 40
    g += f'<rect x="{sx}" y="{sy}" width="56" height="72" {corte}/><line x1="{sx}" y1="{sy + 47}" x2="{sx + 56}" y2="{sy + 47}" {doblez}/>'
    tx, ty = 140, 130
    g += f'<rect x="{tx}" y="{ty}" width="118" height="25" {corte}/>' + ''.join(f'<line x1="{tx + q}" y1="{ty}" x2="{tx + q}" y2="{ty + 25}" {doblez}/>' for q in (28, 56, 84))
    c = f'<g transform="scale({k})">{g}</g>'
    def K(v): return v * k
    c += t(K(x0 + ANCHO / 2), K(y0 - PEST_L / 2) + 6, 'Pestaña', 15, TXT, 'bold')
    c += t(K(x0 + ANCHO / 2), K(y0 + 40) + 6, 'Protoboard', 15, TXT, 'bold')
    c += t(K(x0 + ANCHO / 2), K(y0 + 112) + 6, 'Portapilas', 15, TXT, 'bold')
    c += t(K(x0 + ANCHO / 2), K(y0 + 128) + 6, '(encima)', 14.5, GRIS)
    for mx in (x0 + 11, x0 + ANCHO - 11):
        c += f'<text x="{K(mx)}" y="{K(y0 + 115)}" font-size="14.5" fill="{BORDE}" font-weight="bold" text-anchor="middle" {F} transform="rotate(-90 {K(mx)} {K(y0 + 115)})">motor: debajo</text>'
    c += t(K(sx + 28), K(sy + 18) + 6, 'Soporte', 15, TXT, 'bold') + t(K(sx + 28), K(sy + 32) + 6, 'de los ojos', 15, TXT, 'bold')
    c += t(K(sx + 28), K(sy + 60) + 6, 'base', 14.5, GRIS)
    c += t(K(tx + 14), K(ty + 12.5) + 6, 'Patín', 15, TXT, 'bold')
    # leyenda
    lx, ly = K(140), K(175)
    c += f'<line x1="{lx}" y1="{ly}" x2="{lx + 40}" y2="{ly}" stroke="{TXT}" stroke-width="2"/>' + t(lx + 52, ly + 5, 'corta', 15, TXT, 'normal', 'start')
    c += f'<line x1="{lx + 150}" y1="{ly}" x2="{lx + 190}" y2="{ly}" stroke="{VIO}" stroke-width="2" stroke-dasharray="8 5"/>' + t(lx + 202, ly + 5, 'dobla', 15, TXT, 'normal', 'start')
    c += f'<rect x="{lx}" y="{ly + 26}" width="40" height="18" fill="{AMA}" fill-opacity="0.25" stroke="{BORDE}" stroke-width="1.3" stroke-dasharray="4 4"/>' + t(lx + 52, ly + 41, 'motor, por debajo', 15, TXT, 'normal', 'start')
    c += f'<rect x="{lx}" y="{ly + 60}" width="40" height="18" fill="none" stroke="{GRIS}" stroke-width="1.3" stroke-dasharray="4 4"/>' + t(lx + 52, ly + 75, 'pieza pegada por encima', 15, TXT, 'normal', 'start')
    H = K(y0 + LARGO) + 16
    return svg(900, round(H), c)


def molde(para_imprimir=False):
    global FK
    if para_imprimir:
        FK = 1.0
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {MOLDE_W} {MOLDE_H}" width="{MOLDE_W}mm" height="{MOLDE_H}mm">{molde_cuerpo()}</svg>'
    return molde_libro()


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
        return d.insignia(cx, cy, n, VIO, '#FFFFFF', '#FFFFFF')
    puntos = ((112, 196), (290, 238), (392, 252), (692, 200), (104, 332), (212, 394), (495, 394))
    nombres = ('Ojos y su soporte', 'Pico y DRV8833 en la protoboard', 'Portapilas 3 AA', 'Rueda motriz, por fuera del chasis', '3 sensores de línea', 'Patín', 'Motor, por debajo')
    for n, (px, py) in enumerate(puntos): c += num(px, py, n + 1)
    for n, a in enumerate(nombres):
        lx = 30 + (n % 2) * 440; ly = 448 + (n // 2) * 48
        c += num(lx + 20, ly, n + 1) + t(lx + 54, ly + 6, a, 16, VIOP, 'bold', 'start')
    c += t(xf - 60, y_placa + 4, 'FRENTE', 14.5, GRIS, 'bold') + t(xr + 62, y_placa + 4, 'ATRÁS', 14.5, GRIS, 'bold')
    return svg(900, 616, c)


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
        return d.insignia(cx, cy, n, VIO, '#FFFFFF', '#FFFFFF')
    for n, (px_, py_) in enumerate(((316, 40), (452, 250), (250, 300), (600, 326))): c += num(px_, py_, n + 1)
    c += t(x0 + w / 2, y0 + h - 16, 'ATRÁS', 14.5, BORDE, 'bold') + t(x0 + w / 2, y0 + 56 + 25 * E, 'FRENTE', 14.5, BORDE, 'bold')
    c = f'<g transform="translate(-90 0)">{c}</g>'
    for n, (a, b) in enumerate((('Sensores de línea', 'en la pestaña doblada'), ('Agujero', 'los cables suben por aquí'), ('Motor', 'pegado con cinta doble faz'), ('Las dos ruedas', 'en la misma línea'))):
        ly = 80 + n * 76
        c += num(640, ly, n + 1) + t(674, ly - 3, a, 16, VIOP, 'bold', 'start') + t(674, ly + 21, b, 14.5, GRIS, 'normal', 'start')
    return svg(900, y0 + h + 20, c)


def real_y_mascota():
    import dibujar as dd
    c = f'<g transform="translate(-10 40) scale(0.62)">{vista_lateral(False)}</g>'
    c += t(270, 30, 'El Tón real que vas a construir', 18, VIOP, 'bold')
    for x, y, txt, col, px, py in ((20, 300, 'SIENTE: ojos y 3 sensores de línea', '#1E7FB8', 80, 250), (20, 340, 'DECIDE: la Pico 2 W', VIO, 150, 180), (20, 380, 'ACTÚA: 2 motores y 2 ruedas', '#C0562B', 290, 210)):
        c += f'<circle cx="{x + 8}" cy="{y - 6}" r="8" fill="{col}"/>' + t(x + 28, y, txt, 16, col, 'bold', 'start')
    c += f'<line x1="560" y1="20" x2="560" y2="400" stroke="{GRIS}" stroke-width="2" stroke-dasharray="6 6"/>'
    c += dd.ton(735, 330, 0.95, 'feliz') + t(735, 30, 'Tón mascota', 18, VIOP, 'bold') + t(735, 372, 'te habla en los globos;', 14, GRIS) + t(735, 392, 'el robot real no tiene brazos', 14, GRIS)
    return svg(900, 410, c)


# ---------------------------------------------------------------- energía y cableado
def energia():
    c = caja(30, 104, 170, 102, '#22242C', TXT, 3) + pila(48, 114, 120, 24) + pila(48, 142, 120, 24) + pila(48, 170, 120, 24) + t(115, 232, '3 pilas AA', 17, TXT, 'bold') + t(115, 254, 'unos 3,6 a 4,8 V', 14, GRIS)
    c += f'<path d="M200 140 L330 140 L330 60 L470 60" fill="none" stroke="{ROJO}" stroke-width="9" stroke-linejoin="round"/>' + flecha(470, 60, 500, 60, ROJO, 9)
    c += caja(505, 25, 170, 70, '#C23B3B', TXT, 3) + t(590, 56, 'DRV8833', 17, '#FFFFFF', 'bold') + t(590, 78, 'controlador', 14, '#FFFFFF')
    c += flecha(675, 60, 730, 60, ROJO, 9) + caja(735, 25, 145, 70, AMA, TXT, 3) + t(807, 66, 'Motores', 17, TXT, 'bold')
    c += t(400, 22, 'camino ancho:\nmucha corriente', 14.5, ROJO, 'bold')
    c += f'<path d="M200 170 L330 170 L330 250 L372 250" fill="none" stroke="{ROJO}" stroke-width="4" stroke-linejoin="round"/>'
    c += f'<rect x="208" y="118" width="70" height="74" rx="8" fill="#FFFFFF" stroke="{TXT}" stroke-width="2.5"/><rect x="226" y="128" width="34" height="50" rx="6" fill="#DADBE3" stroke="{TXT}" stroke-width="2"/><rect x="231" y="133" width="24" height="20" rx="3" fill="#1E9E5A"/>' + t(264, 102, 'interruptor', 14.5, TXT, 'bold')
    c += f'<rect x="372" y="236" width="58" height="28" rx="5" fill="#22242C" stroke="{TXT}" stroke-width="2"/><rect x="412" y="236" width="9" height="28" fill="#DADBE3"/>' + t(401, 222, 'diodo', 14.5, GRIS)
    c += flecha(430, 250, 500, 250, ROJO, 4)
    c += caja(505, 215, 170, 70, VERDE, '#0E5A2E', 3) + t(590, 246, 'Pico', 17, '#FFFFFF', 'bold') + t(590, 268, 'la baja a 3,3 V', 14, '#FFFFFF')
    c += flecha(675, 250, 730, 250, AZUL, 4) + caja(735, 215, 145, 70, LILA, VIO, 3) + t(807, 256, 'Sensores', 17, VIOP, 'bold')
    c += t(220, 292, 'camino fino: poca corriente', 13, GRIS, 'bold', 'start')
    c += f'<path d="M590 95 L590 215" fill="none" stroke="{VIO}" stroke-width="3" stroke-dasharray="7 5"/>' + t(605, 160, 'órdenes', 14.5, VIOP, 'bold', 'start')
    return svg(900, 305, c)


def diodo():
    c = f'<line x1="120" y1="80" x2="780" y2="80" stroke="#9A9CA8" stroke-width="8"/>'
    c += f'<rect x="330" y="40" width="240" height="80" rx="12" fill="#22242C" stroke="{TXT}" stroke-width="3"/><rect x="505" y="40" width="34" height="80" fill="#DADBE3"/>'
    c += flecha(150, 150, 760, 150, ROJO, 5) + t(450, 180, 'la corriente solo pasa en este sentido', 16, ROJO, 'bold')
    c += caja(20, 45, 110, 70, '#22242C', TXT, 3) + t(75, 87, 'Pilas +', 17, '#FFFFFF', 'bold')
    c += caja(770, 42, 110, 80, VERDE, '#0E5A2E', 3) + t(825, 76, 'Pico', 17, '#FFFFFF', 'bold') + t(825, 100, 'pin 39', 14, '#FFFFFF')
    c += flecha(522, 6, 522, 36, VIO, 3) + t(640, 22, 'la franja mira hacia la Pico', 16, VIOP, 'bold')
    return svg(900, 195, c)


def cableado():
    """Los 16 conductores de la etapa «moverse», redibujados para rótulos de 8 pt y 5 pt de aire a tamaño final."""
    NAR, CEL, MOR, AMR, ROS = '#E8862A', '#2BA6C9', '#8E44D6', '#C9A400', '#D9468F'
    MAS, MENOS = 650, 704                    # rieles: + adentro, − afuera
    c = ''
    def num(x, y, n): return d.insignia(x, y, n, '#FFFFFF', TXT, TXT)
    def pad(x, y): return f'<rect x="{x - 9}" y="{y - 9}" width="18" height="18" rx="4" fill="#F2C94C" stroke="#7A5C00" stroke-width="2"/>'
    def cable(pts, col, g=5): return f'<path d="M{" L".join(f"{a} {b}" for a, b in pts)}" stroke="{col}" stroke-width="{g}" fill="none" stroke-linejoin="round"/>'
    def salto(x, y, col):
        """Cable horizontal que salta sobre un riel vertical sin tocarlo."""
        return (f'<rect x="{x - 12}" y="{y - 4}" width="24" height="8" fill="#FFFFFF"/>'
                f'<path d="M{x - 12} {y} A12 12 0 0 1 {x + 12} {y}" stroke="{col}" stroke-width="5" fill="none"/>')
    # rieles
    c += f'<line x1="{MAS}" y1="64" x2="{MAS}" y2="700" stroke="{ROJO}" stroke-width="7" stroke-linecap="round"/><line x1="{MENOS}" y1="64" x2="{MENOS}" y2="700" stroke="{TXT}" stroke-width="7" stroke-linecap="round"/>'
    c += t(MAS - 14, 730, 'riel +', 15, ROJO, 'bold', 'end') + t(MENOS + 14, 730, 'riel −', 15, TXT, 'bold', 'start')
    # Pico
    c += f'<rect x="380" y="96" width="170" height="560" rx="10" fill="{VERDE}" stroke="#0E5A2E" stroke-width="4"/><rect x="435" y="76" width="60" height="44" rx="5" fill="#C9CCD6" stroke="{TXT}" stroke-width="3"/>'
    c += t(465, 290, 'Pico 2 W', 20, '#FFFFFF', 'bold') + t(465, 316, 'USB arriba', 14.5, '#D8F0E0')
    ys = {10: 360, 11: 426, 12: 492, 13: 558, 14: 624}
    for gp, pin in ((10, 14), (11, 15), (12, 16), (13, 17), (14, 19)):
        c += pad(380, ys[gp]) + mono(401, ys[gp] + 5, f'GP{gp}·{pin}', 14.5, '#FFFFFF', 'start')
    for y, nom, pin in ((150, 'VSYS', 39), (230, 'GND', 38)):
        c += pad(550, y) + mono(529, y + 5, f'{pin}·{nom}', 14.5, '#FFFFFF', 'end')
    # VSYS: riel + -> diodo -> pin 39
    c += cable(((MAS, 150), (559, 150)), ROJO) + f'<circle cx="{MAS}" cy="150" r="7" fill="{ROJO}"/>'
    c += f'<rect x="582" y="137" width="46" height="26" rx="5" fill="#22242C" stroke="{TXT}" stroke-width="2"/><rect x="588" y="137" width="8" height="26" fill="#DADBE3"/>'
    c += t(605, 190, 'diodo', 14.5, GRIS, 'bold') + num(566, 104, 4) + num(MAS - 10, 104, 3)
    # GND de la Pico -> riel −, saltando el riel +
    c += cable(((559, 230), (MENOS, 230)), TXT) + salto(MAS, 230, TXT) + f'<circle cx="{MENOS}" cy="230" r="7" fill="{TXT}"/>' + num(600, 266, 5)
    # portapilas
    c += caja(764, 300, 126, 120, '#22242C', TXT, 3) + pila(774, 312, 94, 22) + pila(774, 344, 94, 22) + pila(774, 376, 94, 22)
    c += t(827, 446, '3 AA', 15, TXT, 'bold') + t(827, 468, 'e interruptor', 14.5, TXT)
    c += cable(((764, 330), (MAS, 330)), ROJO) + salto(MENOS, 330, ROJO) + f'<circle cx="{MAS}" cy="330" r="7" fill="{ROJO}"/>' + num(734, 296, 1)
    c += cable(((764, 392), (MENOS, 392)), TXT) + f'<circle cx="{MENOS}" cy="392" r="7" fill="{TXT}"/>' + num(734, 426, 2)
    # controlador
    c += caja(30, 290, 260, 420, '#C23B3B', TXT, 3) + t(120, 470, 'DRV8833', 18, '#FFFFFF', 'bold')
    for k, (gp, col, nombre) in enumerate(((10, NAR, 'AIN1'), (11, AMR, 'AIN2'), (12, CEL, 'BIN1'), (13, MOR, 'BIN2'), (14, ROS, 'SLP'))):
        y = ys[gp]
        c += cable(((299, y), (371, y)), col) + pad(290, y) + mono(269, y + 5, nombre, 14.5, '#FFFFFF', 'end') + num(335, y - 36, 8 + k)
    # alimentación del controlador por arriba
    c += pad(70, 290) + pad(140, 290) + mono(70, 326, 'VM', 14.5, '#FFFFFF') + mono(140, 326, 'GND', 14.5, '#FFFFFF')
    c += cable(((70, 281), (70, 30), (MAS, 30), (MAS, 64)), ROJO) + cable(((140, 281), (140, 56), (MENOS, 56), (MENOS, 64)), TXT) + salto(MAS, 56, TXT)
    c += num(36, 180, 6) + num(176, 180, 7)
    # motores: cables desde abajo del controlador, cada número a la derecha de su cable
    pads = (60, 120, 190, 250)
    nombres = ('AOUT1', 'AOUT2', 'BOUT1', 'BOUT2')
    for j, x in enumerate(pads):
        col = ROJO if j % 2 == 0 else TXT
        c += cable(((x, 719), (x, 790)), col, 4) + pad(x, 710)
        c += f'<text x="{x + 5}" y="690" font-size="14.5" fill="#FFFFFF" font-weight="bold" font-family="Courier, monospace" transform="rotate(-90 {x + 5} 690)">{nombres[j]}</text>'
        c += num(x + 30, 752, 13 + j)
    for x, nombre in ((16, 'Motor izquierdo'), (180, 'Motor derecho')):
        c += caja(x, 790, 158, 52, AMA, TXT, 3) + t(x + 79, 822, nombre, 14.5, TXT, 'bold')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 860" width="900" height="860">'
            f'<rect width="900" height="860" fill="#FFFFFF"/>{c}</svg>')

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
