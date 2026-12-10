#!/usr/bin/env python3
"""Misión 3 en profundidad: electrones, conductores, voltaje, corriente y resistencia.
Uso: python3 dibujar5.py <carpeta del libro>"""
import sys
from pathlib import Path
import dibujar as d
from dibujar import svg, t, flecha, ton, marca, VIO, VIOP, LILA, AMA, KRAFT, KRAFT2, BORDE, TXT, GRIS
from dibujar2 import caja, mono, pila, VERDE, ROJO, AZUL

RAIZ = Path(sys.argv[1])
COBRE, AGUA = '#D98A4E', '#4AA3E8'


def electrones():
    def cable(y, titulo, nota, mueve):
        s = t(450, y - 16, titulo, 18, VIOP, 'bold')
        s += f'<rect x="60" y="{y}" width="780" height="84" rx="42" fill="{ROJO}" opacity="0.9"/><rect x="60" y="{y + 16}" width="780" height="52" fill="{COBRE}"/>'
        for i in range(13):
            x = 96 + i * 58 + (12 if mueve and i % 2 else 0); yy = y + 30 + (i % 3) * 12
            s += f'<circle cx="{x}" cy="{yy}" r="9" fill="{AMA}" stroke="{TXT}" stroke-width="2"/>' + t(x, yy + 5, '−', 14, TXT, 'bold')
            if mueve: s += flecha(x + 12, yy, x + 34, yy, TXT, 2)
        return s + t(450, y + 112, nota, 15, GRIS)
    c = cable(46, 'Cable sin conectar', 'Los electrones están ahí, pero cada uno se mueve por su lado', False)
    c += cable(222, 'Cable en un circuito cerrado', 'La pila los empuja a todos hacia el mismo lado: eso es la corriente', True)
    c += t(110, 34, 'funda de plástico', 13, ROJO, 'bold') + t(790, 34, 'metal', 13, '#8A4A1C', 'bold')
    return svg(900, 352, c)


def bolitas():
    c = f'<rect x="150" y="70" width="600" height="60" rx="8" fill="#F4F4F7" stroke="{TXT}" stroke-width="3"/>'
    for i in range(12):
        c += f'<circle cx="{175 + i * 50}" cy="100" r="22" fill="{AMA}" stroke="{TXT}" stroke-width="2.5"/>'
    c += f'<circle cx="92" cy="100" r="22" fill="{VIO}" stroke="{TXT}" stroke-width="2.5"/>' + flecha(40, 100, 64, 100, VIO, 5)
    c += f'<circle cx="808" cy="100" r="22" fill="{AMA}" stroke="{TXT}" stroke-width="2.5"/>' + flecha(834, 100, 872, 100, TXT, 5)
    c += t(92, 160, 'empujas una', 15, VIOP, 'bold') + t(808, 160, 'sale otra', 15, TXT, 'bold') + t(450, 46, 'Un tubo lleno de bolitas', 18, VIOP, 'bold')
    c += t(450, 200, 'La bolita que sale no es la que entró, pero sale al instante', 15, GRIS)
    return svg(900, 220, c)


def conductores():
    def col(x, titulo, color, items, ok):
        s = caja(x, 14, 420, 300, '#FFFFFF', color, 3) + t(x + 210, 48, titulo, 19, color, 'bold')
        for i, (nombre, nota) in enumerate(items):
            y = 84 + i * 56
            s += marca(ok, x + 40, y) + t(x + 70, y + 2, nombre, 17, TXT, 'bold', 'start') + t(x + 70, y + 22, nota, 13, GRIS, 'normal', 'start')
        return s
    c = col(20, 'Conductores: dejan pasar', '#1E9E5A', (('Cobre', 'el interior de los cables'), ('Aluminio', 'papel de cocina, latas'), ('Hierro y acero', 'clips, tornillos, tijeras'), ('Grafito', 'la mina de un lápiz')), True)
    c += col(460, 'Aislantes: no dejan pasar', '#D43D3D', (('Plástico', 'la funda de los cables'), ('Cartón y papel secos', 'el cuerpo de Tón'), ('Goma', 'elásticos, borradores'), ('Madera seca y vidrio', 'la mesa, una ventana')), False)
    return svg(900, 330, c)


def estanques():
    def torre(x, alto, v, nota):
        base = 300; top = base - alto
        s = f'<rect x="{x}" y="{top}" width="150" height="{alto}" fill="{AGUA}" opacity="0.55" stroke="{TXT}" stroke-width="3"/>'
        s += f'<rect x="{x + 150}" y="{base - 22}" width="90" height="16" fill="{AGUA}" stroke="{TXT}" stroke-width="2.5"/>'
        largo = alto * 0.9
        s += f'<path d="M{x + 240} {base - 14} Q{x + 240 + largo * .6} {base - 14} {x + 240 + largo} {base + 20}" fill="none" stroke="{AGUA}" stroke-width="{4 + alto / 30:.0f}" stroke-linecap="round"/>'
        return s + t(x + 75, top - 14, v, 22, VIOP, 'bold') + t(x + 150, base + 52, nota, 15, GRIS)
    c = f'<line x1="20" y1="300" x2="880" y2="300" stroke="{TXT}" stroke-width="3"/>'
    c += torre(60, 80, '1,5 V', 'estanque bajo: poca presión') + torre(500, 220, '4,5 V', 'estanque alto: mucha presión')
    c += t(450, 34, 'El voltaje es la presión con que la pila empuja', 18, VIOP, 'bold')
    return svg(900, 372, c)


def corrientes():
    filas = (('Lo que entrega un pin de la Pico', 12, VIO, 'unos 12 mA como máximo'), ('Un LED encendido', 5, AMA, 'unos 5 mA'), ('Un motor girando libre', 150, '#E8862A', 'unos 150 mA'), ('Un motor trabado', 1300, '#D43D3D', 'más de 1.000 mA'))
    c = t(450, 30, 'Cuánta corriente pide cada cosa', 18, VIOP, 'bold')
    for i, (nombre, ma, col, nota) in enumerate(filas):
        y = 62 + i * 66; w = max(6, ma * 0.32)
        c += t(30, y + 18, nombre, 16, TXT, 'bold', 'start') + f'<rect x="330" y="{y}" width="{w:.0f}" height="28" rx="5" fill="{col}" stroke="{TXT}" stroke-width="2"/>' + t(330 + w + 12, y + 20, nota, 15, GRIS, 'normal', 'start')
    c += t(450, 336, 'Por eso un pin enciende un LED, pero un motor necesita un controlador', 15, GRIS)
    return svg(900, 352, c)


def manguera():
    def caso(y, grosor, titulo, nota, gotas):
        s = t(40, y + 6, titulo, 17, VIOP, 'bold', 'start') + t(40, y + 30, nota, 14, GRIS, 'normal', 'start')
        s += f'<rect x="360" y="{y - grosor / 2 + 10}" width="330" height="{grosor}" rx="{grosor / 2}" fill="#3F8F5A" stroke="{TXT}" stroke-width="3"/>'
        s += f'<rect x="372" y="{y - grosor / 4 + 10}" width="306" height="{grosor / 2}" rx="{grosor / 4}" fill="{AGUA}"/>'
        for k in range(gotas):
            s += f'<circle cx="{720 + k * 26}" cy="{y + 10 + (k % 2) * 8 - 4}" r="8" fill="{AGUA}" stroke="{TXT}" stroke-width="1.5"/>'
        return s
    c = caso(60, 56, 'Manguera ancha', 'poca resistencia: pasa mucha agua', 6)
    c += caso(170, 22, 'Manguera angosta', 'mucha resistencia: pasa poca agua', 2)
    c += caja(150, 236, 600, 70, LILA) + mono(450, 266, 'corriente = voltaje ÷ resistencia', 20) + t(450, 292, 'más presión, más corriente; más freno, menos corriente', 14, GRIS)
    return svg(900, 320, c)


def corto():
    def lazo(x, titulo, color, medio, nota):
        s = caja(x, 14, 420, 300, '#FFFFFF', color, 3) + t(x + 210, 46, titulo, 18, color, 'bold')
        s += f'<path d="M{x + 150} 240 L{x + 70} 240 L{x + 70} 110 L{x + 350} 110 L{x + 350} 240 L{x + 250} 240" fill="none" stroke="{TXT}" stroke-width="{5 if medio else 9}" stroke-linejoin="round"/>'
        s += pila(x + 150, 225, 100, 30)
        if medio:
            s += f'<circle cx="{x + 210}" cy="110" r="26" fill="{AMA}" stroke="{TXT}" stroke-width="3"/>'
        else:
            s += ''.join(f'<path d="M{x + 120 + k * 60} 206 q8 -16 0 -30 q-8 -14 0 -28" fill="none" stroke="#D43D3D" stroke-width="3.5" stroke-linecap="round"/>' for k in range(4))
        return s + t(x + 210, 290, nota, 15, GRIS)
    c = lazo(20, 'Circuito normal', '#1E9E5A', True, 'la luz frena la corriente')
    c += lazo(460, 'Cortocircuito', '#D43D3D', False, 'nada la frena: el cable se calienta')
    return svg(900, 330, c)


SALIDAS = {'parte1/diagramas/electrones.svg': electrones(), 'parte1/diagramas/bolitas.svg': bolitas(), 'parte1/diagramas/conductores.svg': conductores(),
           'parte1/diagramas/estanques.svg': estanques(), 'parte1/diagramas/corrientes.svg': corrientes(), 'parte1/diagramas/manguera.svg': manguera(), 'parte1/diagramas/cortocircuito.svg': corto()}
for ruta, contenido in SALIDAS.items():
    p = RAIZ / ruta; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(contenido, encoding='utf-8')
print(len(SALIDAS), 'archivos')
