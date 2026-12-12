#!/usr/bin/env python3
"""Parte 5 en profundidad: sonido, pulso y eco, reacción, estados, luz, umbral y control.
Uso: python3 dibujar10.py <carpeta del libro>"""
import math, sys
from pathlib import Path
import dibujar as d
from dibujar import svg, t, flecha, ton, marca, VIO, VIOP, LILA, AMA, KRAFT, KRAFT2, BORDE, TXT, GRIS
from dibujar2 import caja, mono, VERDE, ROJO, AZUL
from dibujar4 import robot

RAIZ = Path(sys.argv[1])
OK, MAL, NAR = '#1E9E5A', '#D43D3D', '#E8862A'


def onda(x0, y, largo, ciclos, amp, color, g=4):
    pts = ' '.join(f'{x0 + i * largo / 200:.1f},{y - amp * math.sin(2 * math.pi * ciclos * i / 200):.1f}' for i in range(201))
    return f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="{g}" stroke-linejoin="round"/>'


# ---------------------------------------------------------------- Misión 16
def sonidos():
    c = t(450, 30, 'El sonido es una vibración: mientras más rápida, más aguda', 18, VIOP, 'bold')
    filas = (('Voz grave', 'unas 100 vibraciones por segundo', 3, AZUL, True), ('Silbido agudo', 'unas 2.000 por segundo', 9, NAR, True), ('Ultrasonido de Tón', 'unas 40.000 por segundo', 26, VIO, False))
    for i, (a, b, n, col, oye) in enumerate(filas):
        y = 100 + i * 84
        c += t(30, y - 6, a, 17, TXT, 'bold', 'start') + t(30, y + 16, b, 13, GRIS, 'normal', 'start') + onda(300, y, 420, n, 22, col)
        c += marca(oye, 770, y) + t(796, y + 5, 'lo oyes' if oye else 'no lo oyes', 14, OK if oye else MAL, 'bold', 'start')
    return svg(900, 320, c)


def pulso_eco():
    c = t(450, 30, 'La conversación entre la Pico y el sensor', 18, VIOP, 'bold')
    def linea(y, nombre, quien, segs, color):
        s = mono(30, y - 6, nombre, 17, color, 'start') + t(30, y + 14, quien, 12, GRIS, 'normal', 'start')
        pts = [(186, y + 20)]
        for a, b in segs:
            pts += [(a, y + 20), (a, y - 20), (b, y - 20), (b, y + 20)]
        pts.append((860, y + 20))
        return s + f'<polyline points="{" ".join(f"{p},{q}" for p, q in pts)}" fill="none" stroke="{color}" stroke-width="4" stroke-linejoin="round"/>'
    c += linea(100, 'TRIG', 'habla la Pico', ((210, 236),), NAR) + linea(220, 'ECHO', 'responde el sensor', ((330, 640),), VIO)
    c += t(223, 64, '1. «¡Chilla!»', 14, NAR, 'bold') + t(223, 148, 'un pulso cortísimo', 14.5, GRIS)
    c += f'<rect x="330" y="200" width="310" height="40" fill="{VIO}" opacity="0.15"/>' + flecha(330, 266, 640, 266, VIO, 3) + flecha(640, 266, 330, 266, VIO, 3)
    c += t(485, 298, '2. ECHO se queda encendido lo que tarda el eco', 14.5, VIOP, 'bold') + t(485, 322, 'eso es lo que mide time_pulse_us', 14.5, GRIS)
    c += f'<line x1="186" y1="350" x2="860" y2="350" stroke="{GRIS}" stroke-width="2"/>' + flecha(820, 350, 862, 350, GRIS, 2) + t(862, 380, 'tiempo', 14.5, GRIS, 'normal', 'end')
    return svg(900, 392, c)


def cono():
    c = t(450, 30, 'Lo que los ojos de Tón alcanzan a ver, más o menos', 18, VIOP, 'bold')
    c += ''.join(f'<polygon points="170,190 760,{90 - k * 14} 760,{290 + k * 14}" fill="{VIO}" opacity="0.07"/>' for k in range(4))
    c += robot(120, 190, 0.8, 90)
    c += f'<rect x="560" y="150" width="26" height="80" fill="{KRAFT2}" stroke="{BORDE}" stroke-width="3"/>' + marca(True, 573, 126) + t(573, 256, 'lo ve', 14.5, OK, 'bold')
    c += f'<rect x="520" y="300" width="60" height="26" fill="{KRAFT2}" stroke="{BORDE}" stroke-width="3"/>' + marca(False, 604, 313) + t(636, 319, 'fuera del cono', 14.5, MAL, 'bold', 'start')
    c += f'<line x1="700" y1="120" x2="744" y2="190" stroke="{BORDE}" stroke-width="8" stroke-linecap="round"/>' + flecha(680, 178, 740, 232, MAL, 3) + marca(False, 772, 150) + t(820, 238, 'el eco rebota\nhacia otro lado', 14.5, MAL, 'bold')
    c += f'<line x1="380" y1="150" x2="380" y2="230" stroke="{TXT}" stroke-width="3"/>' + marca(False, 380, 128) + t(380, 256, 'muy delgado', 14.5, MAL, 'bold')
    c += t(450, 350, 'El haz no tiene un borde exacto: se debilita hacia los lados. Ve mejor lo ancho, duro y de frente.', 14, GRIS)
    return svg(900, 372, c)


# ---------------------------------------------------------------- Misión 17
def reaccion():
    c = t(450, 30, 'Lo que avanza Tón entre una medida y la siguiente', 18, VIOP, 'bold')
    c += f'<line x1="40" y1="230" x2="860" y2="230" stroke="{TXT}" stroke-width="3"/><rect x="800" y="90" width="40" height="140" fill="{KRAFT2}" stroke="{BORDE}" stroke-width="3"/>' + t(820, 76, 'pared', 14, GRIS)
    for k, op in enumerate((0.35, 0.6, 1.0)):
        x = 150 + k * 130
        c += f'<g opacity="{op}"><rect x="{x - 40}" y="170" width="80" height="50" rx="6" fill="{KRAFT}" stroke="{BORDE}" stroke-width="3"/><circle cx="{x - 20}" cy="222" r="12" fill="#2A2A30"/><circle cx="{x + 20}" cy="222" r="12" fill="#2A2A30"/></g>'
        c += f'<line x1="{x}" y1="236" x2="{x}" y2="262" stroke="{VIO}" stroke-width="3"/>' + t(x, 286, f'medida {k + 1}', 14.5, VIOP, 'bold')
    c += flecha(160, 150, 270, 150, NAR, 4) + t(215, 136, '3 cm', 14, NAR, 'bold') + flecha(290, 150, 400, 150, NAR, 4) + t(345, 136, '3 cm', 14, NAR, 'bold')
    c += caja(470, 80, 300, 100, LILA) + t(620, 106, 'Ejemplo, en el peor caso', 15, VIOP, 'bold') + mono(620, 140, '30 cm/s × 0,1 s', 16, TXT) + mono(620, 164, '= 3 cm', 16, VIOP)
    c += t(450, 318, 'A eso se suman la frenada y el error del sensor. Los tiempos reales se miden con ticks_us.', 14, GRIS)
    return svg(900, 338, c)


def estados():
    c = t(450, 28, 'Los cuatro estados de Tón al esquivar', 18, VIOP, 'bold')
    def nodo(x, y, nombre, nota, col):
        return f'<rect x="{x - 120}" y="{y - 40}" width="240" height="80" rx="40" fill="{LILA}" stroke="{col}" stroke-width="4"/>' + t(x, y - 4, nombre, 18, col, 'bold') + t(x, y + 20, nota, 14.5, GRIS)
    M, A, X, S = (450, 210), (450, 70), (160, 330), (740, 330)
    c += nodo(*M, 'MEDIR', 'descansa 60 ms y mide', VIOP) + nodo(*A, 'AVANZAR', 'motores adelante', OK)
    c += nodo(*X, 'MANIOBRA', 'frena, retrocede, gira', NAR) + nodo(*S, 'SIN_MEDIDA', 'frena y cuenta el fallo', MAL)
    # MEDIR ↔ AVANZAR
    c += flecha(420, 170, 420, 112, OK, 4) + t(408, 146, '20 cm o más', 13, OK, 'bold', 'end')
    c += flecha(480, 112, 480, 170, GRIS, 3) + t(492, 146, 'siempre', 13, GRIS, 'bold', 'start')
    # MEDIR ↔ MANIOBRA
    c += flecha(336, 240, 230, 296, NAR, 4) + t(236, 238, 'menos de 20 cm', 14.5, NAR, 'bold')
    c += flecha(262, 320, 346, 250, GRIS, 3) + t(304, 332, 'vuelve a medir', 12, GRIS, 'bold', 'start')
    # MEDIR ↔ SIN_MEDIDA
    c += flecha(564, 240, 670, 296, MAL, 4) + t(650, 246, 'None', 13, MAL, 'bold')
    c += flecha(638, 320, 554, 250, GRIS, 3) + t(596, 332, 'reintenta', 12, GRIS, 'bold', 'end')
    # rendirse
    c += flecha(740, 370, 740, 410, MAL, 4) + caja(600, 412, 280, 70, '#FFFFFF', MAL, 3) + t(740, 440, '5 fallos seguidos:', 14.5, MAL, 'bold') + t(740, 464, 'se detiene y parpadea', 14.5, MAL)
    titulo, resto = c[:c.index('</text>') + 7], c[c.index('</text>') + 7:]
    return svg(900, 520, titulo + f'<g transform="translate(0 24)">{resto}</g>')


# ---------------------------------------------------------------- Misión 18
def espectro():
    c = t(450, 30, 'La luz que ves es solo una parte de la luz que existe', 18, VIOP, 'bold')
    cols = ('#7B2CBF', '#3A5BD9', '#2BA6C9', '#3FB36B', '#F2C94C', '#E8862A', '#D43D3D')
    for i, col in enumerate(cols):
        c += f'<rect x="{200 + i * 60}" y="90" width="60" height="70" fill="{col}"/>'
    c += f'<rect x="200" y="90" width="420" height="70" fill="none" stroke="{TXT}" stroke-width="3"/><rect x="620" y="90" width="200" height="70" fill="#5A1A1A" stroke="{TXT}" stroke-width="3"/><rect x="80" y="90" width="120" height="70" fill="#2A1A4A" stroke="{TXT}" stroke-width="3"/>'
    c += t(410, 190, 'luz visible: los colores del arcoíris', 15, TXT, 'bold') + t(720, 132, 'infrarrojo', 16, '#FFFFFF', 'bold') + t(140, 132, 'ultravioleta', 14, '#FFFFFF', 'bold')
    c += t(720, 190, 'tus ojos no la ven', 14, MAL, 'bold') + t(720, 210, 'el sensor de línea sí', 14, OK, 'bold') + t(140, 190, 'tampoco la ves', 13, GRIS)
    c += t(450, 252, 'El control remoto de la tele también habla con luz infrarroja', 15, GRIS)
    return svg(900, 270, c)


def umbral():
    c = t(450, 30, 'De «cuánta luz vuelve» a un simple sí o no', 18, VIOP, 'bold')
    x0, y0 = 110, 250
    c += f'<line x1="{x0}" y1="{y0}" x2="{x0 + 470}" y2="{y0}" stroke="{TXT}" stroke-width="3"/><line x1="{x0}" y1="{y0}" x2="{x0}" y2="60" stroke="{TXT}" stroke-width="3"/>'
    pts = [(0, 160), (120, 160), (150, 40), (270, 40), (300, 160), (470, 160)]
    c += f'<polyline points="{" ".join(f"{x0 + a},{y0 - b}" for a, b in pts)}" fill="none" stroke="{VIO}" stroke-width="5" stroke-linejoin="round"/>'
    c += f'<line x1="{x0}" y1="{y0 - 100}" x2="{x0 + 470}" y2="{y0 - 100}" stroke="{NAR}" stroke-width="3" stroke-dasharray="10 6"/>' + t(x0 + 482, y0 - 95, 'umbral', 14.5, NAR, 'bold', 'start')
    c += f'<rect x="{x0 + 135}" y="{y0 + 6}" width="150" height="16" fill="#1A1A1A"/>' + t(x0 + 210, y0 + 45, 'línea negra', 14.5, TXT, 'bold') + t(x0 + 60, y0 + 45, 'papel blanco', 14.5, GRIS) + t(x0 + 385, y0 + 45, 'papel blanco', 14.5, GRIS)
    c += f'<text x="50" y="160" font-size="14" fill="{GRIS}" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" transform="rotate(-90 50 160)">señal del ojo</text>'
    c += caja(660, 70, 220, 190, LILA) + t(770, 100, 'El comparador', 16, VIOP, 'bold') + t(770, 130, 'Sobre el umbral:', 14, TXT) + mono(770, 154, 'entrega un valor', 14, TXT) + t(770, 188, 'Bajo el umbral:', 14, TXT) + mono(770, 212, 'entrega el otro', 14, TXT) + t(770, 244, 'el tornillo mueve el umbral', 12, NAR, 'bold')
    return svg(900, 310, c)


# ---------------------------------------------------------------- Misión 19
def cuatro_casos():
    c = ''
    P = 40                                   # 15 mm entre sensores
    L = 50                                   # 19 mm de cinta, a la misma escala
    casos = (((0, 1, 0), [0], 'Línea al centro', 'avanza derecho', OK),
             ((0, 1, 1), [22], 'Un poco a la derecha', 'curva suave a la derecha', NAR),
             ((0, 0, 1), [46], 'Bien a la derecha', 'curva cerrada a la derecha', NAR),
             ((0, 0, 0), [], 'Ninguno la ve', 'frena y busca un rato', MAL),
             ((1, 1, 0), [-22], 'Un poco a la izquierda', 'curva suave a la izquierda', NAR),
             ((1, 0, 0), [-46], 'Bien a la izquierda', 'curva cerrada a la izquierda', NAR),
             ((1, 1, 1), 'franja', 'Franja, cruce o curva', 'si se repite: meta', VIOP),
             ((1, 0, 1), [-46, 46], 'Raro: dos marcas', 'lo trata como perdida', MAL))
    for k, (pat, pos, tit, orden, col) in enumerate(casos):
        x = 12 + (k % 2) * 446; y = 10 + (k // 2) * 166
        cx = x + 92
        c += caja(x, y, 430, 150, '#FFFFFF', col, 3)
        sy = y + 75
        if pos == 'franja':
            c += f'<rect x="{cx - L // 2}" y="{y + 14}" width="{L}" height="122" fill="#1A1A1A"/><rect x="{cx - 75}" y="{sy - 25}" width="150" height="{L}" fill="#1A1A1A"/>'
        else:
            for p in pos:
                ancho = 16 if len(pos) > 1 else L
                c += f'<rect x="{cx + p - ancho // 2}" y="{y + 14}" width="{ancho}" height="122" fill="#1A1A1A"/>'
        c += f'<rect x="{cx - 66}" y="{sy - 30}" width="132" height="16" rx="4" fill="{KRAFT}" stroke="{BORDE}" stroke-width="2"/>'
        for n, dx in enumerate((-P, 0, P)):
            ve = pat[n] == 1
            c += f'<circle cx="{cx + dx}" cy="{sy}" r="10" fill="{MAL if ve else "#FFFFFF"}" stroke="{TXT}" stroke-width="2.5"/>'
        c += mono(x + 196, y + 52, ' '.join(str(p) for p in pat), 20, TXT, 'start') + t(x + 196, y + 86, tit, 15, col, 'bold', 'start') + t(x + 196, y + 112, orden, 14.5, GRIS, 'normal', 'start')
    return svg(900, 670, c)


def zigzag():
    c = t(450, 30, 'Seguir una línea es corregir todo el tiempo', 18, VIOP, 'bold')
    def pista(y, titulo, amp, n, color, nota):
        s = f'<rect x="60" y="{y - 6}" width="780" height="12" fill="#1A1A1A"/>'
        pts = ' '.join(f'{60 + i * 780 / 200:.1f},{y + amp * math.sin(2 * math.pi * n * i / 200):.1f}' for i in range(201))
        s += f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="4"/>'
        return s + t(60, y - 50, titulo, 16, color, 'bold', 'start') + t(840, y - 50, nota, 13, GRIS, 'normal', 'end')
    c += pista(120, 'Rápido', 34, 5, MAL, 'se pasa de largo en cada corrección: zigzag amplio')
    c += pista(260, 'Más lento', 12, 11, OK, 'corrige antes de alejarse: zigzag pequeño')
    c += t(450, 330, 'Tón nunca va perfectamente derecho: va oscilando alrededor de la línea', 14, GRIS)
    return svg(900, 348, c)


# ---------------------------------------------------------------- Misión 20
def mapa():
    c = ''
    cols = (('Mecánica', '#7A5632', ('Estructura y rigidez', 'Tres apoyos y equilibrio', 'Roce y agarre', 'Engranajes', 'Giro con dos ruedas')), ('Electricidad', '#B8860B', ('Voltaje y corriente', 'Resistencia y Ohm', 'Circuito y cortocircuito', 'Pilas en serie', 'Capacidad y duración')),
            ('Electrónica', '#1E7FB8', ('Chip y señales digitales', 'Puente H', 'PWM', 'Diodo y regulador', 'Sensores y señales')), ('Programación', VIO, ('Variables y tipos', 'Repeticiones', 'Decisiones', 'Funciones y módulos', 'Listas y estados')))
    for i, (titulo, col, items) in enumerate(cols):
        x, y = 12 + (i % 2) * 446, 10 + (i // 2) * 262
        c += caja(x, y, 430, 240, '#FFFFFF', col, 3) + f'<rect x="{x}" y="{y}" width="430" height="48" rx="12" fill="{col}"/>' + t(x + 215, y + 31, titulo, 18, '#FFFFFF', 'bold')
        for k, it in enumerate(items):
            c += f'<circle cx="{x + 28}" cy="{y + 80 + k * 34}" r="5" fill="{col}"/>' + t(x + 46, y + 85 + k * 34, it, 15, TXT, 'normal', 'start')
    return svg(900, 516, c)

SALIDAS = {'sonidos': sonidos(), 'pulso-eco': pulso_eco(), 'cono': cono(), 'reaccion': reaccion(), 'estados': estados(), 'espectro': espectro(), 'umbral': umbral(), 'cuatro-casos': cuatro_casos(), 'zigzag': zigzag(), 'mapa-aprendido': mapa()}
for nombre, contenido in SALIDAS.items():
    p = RAIZ / 'parte5' / 'diagramas' / f'{nombre}.svg'; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(contenido, encoding='utf-8')
print(len(SALIDAS), 'archivos')
