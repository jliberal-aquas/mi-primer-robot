#!/usr/bin/env python3
"""Parte 4 en profundidad: escala de velocidad, capas de funciones, geometría del giro, PWM y listas.
Uso: python3 dibujar9.py <carpeta del libro>"""
import math, sys
from pathlib import Path
import dibujar as d
from dibujar import svg, t, flecha, ton, marca, VIO, VIOP, LILA, AMA, KRAFT, KRAFT2, BORDE, TXT, GRIS
from dibujar2 import caja, mono, VERDE, ROJO, AZUL
from dibujar4 import robot

RAIZ = Path(sys.argv[1])
OK, MAL, NAR = '#1E9E5A', '#D43D3D', '#E8862A'


# ---------------------------------------------------------------- Misión 12
def escala():
    c = t(450, 30, 'De tu consigna al número del pin', 18, VIOP, 'bold')
    x0, x1, y = 120, 780, 110
    c += f'<line x1="{x0}" y1="{y}" x2="450" y2="{y}" stroke="{MAL}" stroke-width="8" stroke-linecap="round"/><line x1="450" y1="{y}" x2="{x1}" y2="{y}" stroke="{OK}" stroke-width="8" stroke-linecap="round"/>'
    for v in (-100, -50, 0, 50, 100):
        x = 450 + v * 3.3
        c += f'<line x1="{x}" y1="{y - 14}" x2="{x}" y2="{y + 14}" stroke="{TXT}" stroke-width="3"/>' + mono(x, y - 30, str(v), 17, TXT) + mono(x, y + 48, str(int(65535 * abs(v) / 100)), 15, VIOP)
    c += t(285, y + 84, 'hacia atrás', 15, MAL, 'bold') + t(615, y + 84, 'hacia adelante', 15, OK, 'bold') + t(450, y + 84, 'quieto', 15, GRIS, 'bold')
    c += t(8, y - 30, 'consigna', 14.5, GRIS, 'bold', 'start') + t(8, y + 48, 'el pin', 14.5, GRIS, 'bold', 'start')
    c += caja(60, 220, 780, 80, LILA) + mono(450, 252, 'número del pin = 65535 × consigna ÷ 100', 17, TXT) + t(450, 282, 'el signo no entra en la cuenta: decide cuál de las dos entradas se enciende', 14.5, GRIS)
    return svg(900, 314, c)


def pisos():
    filas = (('Tu programa', 'ton.avanzar(50)', VIO, '#FFFFFF', 150, 600), ('Movimientos', 'avanzar · girar · frenar · soltar', AMA, TXT, 110, 680), ('Ruedas', 'motor_izq(v) · motor_der(v)', NAR, '#FFFFFF', 70, 760), ('Pines', 'duty_u16(…) en GP10 a GP13 · GP14', VERDE, '#FFFFFF', 30, 840))
    c = ''
    for i, (a, b, col, tx, x, w) in enumerate(filas):
        y = 20 + i * 72
        c += f'<rect x="{x}" y="{y}" width="{w}" height="60" rx="10" fill="{col}" stroke="{TXT}" stroke-width="3"/>' + t(x + 20, y + 37, a, 18, tx, 'bold', 'start') + mono(x + w - 20, y + 37, b, 15, tx, 'end')
    c += t(450, 330, 'Cada piso usa solo el de abajo: así un cambio de pines no toca tu programa', 15, GRIS)
    return svg(900, 346, c)


def velocidad():
    c = t(450, 30, 'Distancia, tiempo y velocidad', 18, VIOP, 'bold')
    x0, y0 = 110, 280
    c += f'<line x1="{x0}" y1="{y0}" x2="{x0 + 420}" y2="{y0}" stroke="{TXT}" stroke-width="3"/><line x1="{x0}" y1="{y0}" x2="{x0}" y2="60" stroke="{TXT}" stroke-width="3"/>' + t(x0 + 210, y0 + 44, 'tiempo (segundos)', 14, GRIS) + f'<text x="46" y="170" font-size="14" fill="{GRIS}" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" transform="rotate(-90 46 170)">distancia (cm)</text>'
    for k in range(1, 5):
        c += t(x0 + k * 100, y0 + 26, str(k), 14, TXT) + t(x0 - 14, y0 - k * 50 + 5, str(k * 30), 14, TXT, 'normal', 'end') + f'<circle cx="{x0 + k * 100}" cy="{y0 - k * 50}" r="7" fill="{VIO}"/>'
    c += f'<line x1="{x0}" y1="{y0}" x2="{x0 + 400}" y2="{y0 - 200}" stroke="{VIO}" stroke-width="4"/>'
    c += caja(580, 70, 300, 212, LILA) + t(730, 102, 'La cuenta', 17, VIOP, 'bold') + mono(730, 140, 'velocidad =', 16, TXT) + mono(730, 164, 'distancia ÷ tiempo', 16, TXT) + t(730, 204, 'ejemplo: 60 cm en 2 segundos', 14, GRIS) + mono(730, 234, '60 ÷ 2 = 30 cm/s', 16, VIOP) + t(730, 262, 'es una rapidez media', 14.5, GRIS)
    return svg(900, 340, c)


# ---------------------------------------------------------------- Misión 13
def arcos():
    c = t(450, 30, 'En una curva, cada rueda recorre su propio círculo', 18, VIOP, 'bold')
    cx, cy = 230, 330
    c += f'<path d="M{cx + 120} {cy} A120 120 0 0 0 {cx} {cy - 120}" fill="none" stroke="{MAL}" stroke-width="6" stroke-dasharray="10 6"/><path d="M{cx + 240} {cy} A240 240 0 0 0 {cx} {cy - 240}" fill="none" stroke="{OK}" stroke-width="6" stroke-dasharray="10 6"/>'
    c += f'<circle cx="{cx}" cy="{cy}" r="8" fill="{TXT}"/>' + t(cx, cy + 32, 'centro del giro', 14.5, TXT, 'bold')
    c += robot(cx + 180, cy - 30, 0.85, 0, 0.5, 1)
    c += t(cx - 16, cy - 96, 'rueda de adentro:', 14, MAL, 'bold', 'end') + t(cx - 16, cy - 76, 'camino corto', 13, MAL, 'normal', 'end')
    c += t(cx + 200, cy - 230, 'rueda de afuera:', 14, OK, 'bold', 'start') + t(cx + 200, cy - 210, 'camino largo', 13, OK, 'normal', 'start')
    c += caja(600, 130, 280, 150, LILA) + t(740, 162, 'En el mismo tiempo', 16, VIOP, 'bold') + t(740, 190, 'la de afuera recorre más,', 14, TXT) + t(740, 212, 'así que debe girar', 14, TXT) + t(740, 234, 'más rápido', 14, TXT) + t(740, 262, 'Mayor diferencia, curva más cerrada', 12, GRIS)
    return svg(900, 374, c)


def centros():
    def caso(x, w, titulo, a, b, px, nota):
        cx = x + w / 2
        s = caja(x, 14, w, 290, '#FFFFFF') + t(cx, 46, titulo, 17, VIOP, 'bold') + robot(cx, 160, 0.9, 0, a, b)
        s += f'<circle cx="{cx + px}" cy="190" r="9" fill="{MAL}" stroke="#FFFFFF" stroke-width="3"/>'
        return s + t(cx, 268, nota, 13, GRIS) + t(cx, 288, 'el punto rojo no se mueve', 12, MAL)
    w = 273
    c = caso(20, w, 'Giro en el lugar', 1, -1, 0, 'centro entre las dos ruedas') + caso(313, w, 'Giro sobre una rueda', 1, 0, 43, 'centro en la rueda quieta') + caso(606, w, 'Curva suave', 1, 0.5, 120, 'centro fuera del robot')
    return svg(900, 320, c)


def cuarto():
    c = t(450, 30, 'Cuánto debe girar cada rueda para un cuarto de vuelta', 18, VIOP, 'bold')
    cx, cy, r = 220, 190, 110
    c += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{GRIS}" stroke-width="2" stroke-dasharray="6 6"/><path d="M{cx + r} {cy} A{r} {r} 0 0 0 {cx} {cy - r}" fill="none" stroke="{VIO}" stroke-width="8"/>'
    c += f'<line x1="{cx - r}" y1="{cy}" x2="{cx + r}" y2="{cy}" stroke="{TXT}" stroke-width="2"/>' + t(cx, cy + 22, '13 cm entre ruedas', 14, TXT, 'bold')
    c += f'<rect x="{cx - r - 9}" y="{cy - 24}" width="18" height="48" rx="6" fill="#2A2A30"/><rect x="{cx + r - 9}" y="{cy - 24}" width="18" height="48" rx="6" fill="#2A2A30"/>' + t(cx + 140, cy - 122, 'un cuarto', 14, VIOP, 'bold') + t(cx + 140, cy - 104, 'del círculo', 14, VIOP, 'bold')
    c += caja(470, 70, 410, 220, LILA)
    for i, (a, b) in enumerate((('El círculo completo', '13 × 3,14 = 41 cm'), ('Un cuarto', '41 ÷ 4 = unos 10 cm'), ('En vueltas de rueda', '10 ÷ 20 = media vuelta'))):
        y = 104 + i * 62
        c += d.insignia(502, y + 4, i + 1) + t(536, y - 4, a, 15, VIOP, 'bold', 'start') + mono(536, y + 20, b, 15, TXT, 'start')
    c += t(450, 326, 'Media vuelta de cada rueda, en sentidos contrarios, gira a Tón 90 grados', 15, GRIS)
    return svg(900, 344, c)


# ---------------------------------------------------------------- Misión 14
def periodo():
    c = t(450, 30, 'Un pulso por dentro', 18, VIOP, 'bold')
    x0, y_on, y_off = 120, 90, 200
    pts = [(x0, y_off)]
    for k in range(3):
        xa = x0 + k * 220
        c += f'<rect x="{xa}" y="{y_on}" width="88" height="{y_off - y_on}" fill="{AMA}" opacity="0.5"/>'
        pts += [(xa, y_on), (xa + 88, y_on), (xa + 88, y_off), (xa + 220, y_off)]
    c += f'<polyline points="{" ".join(f"{a},{b}" for a, b in pts)}" fill="none" stroke="{VIO}" stroke-width="5" stroke-linejoin="round"/>'
    c += flecha(x0, 240, x0 + 220, 240, TXT, 3) + flecha(x0 + 220, 240, x0, 240, TXT, 3) + t(x0 + 110, 272, 'un ciclo: una milésima de segundo', 14.5, TXT, 'bold')
    c += flecha(x0, 66, x0 + 88, 66, NAR, 3) + flecha(x0 + 88, 66, x0, 66, NAR, 3) + t(x0 + 44, 46, 'encendido', 14.5, NAR, 'bold')
    c += t(x0 - 20, y_on + 6, '3,3 V', 13, GRIS, 'normal', 'end') + t(x0 - 20, y_off + 6, '0 V', 13, GRIS, 'normal', 'end')
    c += caja(250, 294, 400, 56, LILA) + mono(450, 328, 'encendido ÷ ciclo = 40 %', 17, TXT)
    return svg(900, 364, c)


def zona_muerta():
    c = t(450, 30, 'Lo que pides y lo que la rueda hace', 18, VIOP, 'bold')
    x0, y0 = 120, 290
    c += f'<line x1="{x0}" y1="{y0}" x2="{x0 + 620}" y2="{y0}" stroke="{TXT}" stroke-width="3"/><line x1="{x0}" y1="{y0}" x2="{x0}" y2="60" stroke="{TXT}" stroke-width="3"/>'
    c += f'<rect x="{x0}" y="70" width="150" height="{y0 - 70}" fill="{MAL}" opacity="0.12"/>' + t(x0 + 75, 100, 'zona muerta', 15, MAL, 'bold') + t(x0 + 75, 120, 'zumba y no gira', 13, MAL)
    c += f'<polyline points="{x0},{y0} {x0 + 150},{y0} {x0 + 170},{y0 - 60} {x0 + 600},{y0 - 210}" fill="none" stroke="{VIO}" stroke-width="5" stroke-linejoin="round"/>'
    for k in range(0, 101, 25):
        c += t(x0 + k * 6, y0 + 27, str(k), 14, TXT)
    c += t(x0 + 310, y0 + 54, 'consigna que pides (de 0 a 100)', 14, GRIS) + f'<text x="60" y="180" font-size="14" fill="{GRIS}" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" transform="rotate(-90 60 180)">velocidad real de la rueda</text>'
    c += flecha(x0 + 250, 106, x0 + 176, y0 - 66, NAR, 3) + t(x0 + 370, 88, 'aquí arranca: tu consigna mínima', 14.5, NAR, 'bold')
    return svg(900, 356, c)


def calibrar():
    nod = (('1. Probar', 'ejecuta y observa', 450, 76), ('2. Medir', 'con cinta y regla', 740, 236), ('3. Cambiar', 'un solo número', 160, 236))
    c = ''
    for a, b, x, y in nod:
        c += f'<circle cx="{x}" cy="{y}" r="84" fill="{LILA}" stroke="{VIO}" stroke-width="4"/>' + t(x, y - 2, a, 19, VIOP, 'bold') + t(x, y + 24, b, 14.5, GRIS)
    def une(p, q):
        (ax, ay), (bx, by) = p, q; L = math.hypot(bx - ax, by - ay); ux, uy = (bx - ax) / L, (by - ay) / L
        return flecha(ax + 94 * ux, ay + 94 * uy, bx - 94 * ux, by - 94 * uy, VIO, 5)
    P = [(x, y) for _, _, x, y in nod]
    c += une(P[0], P[1]) + une(P[1], P[2]) + une(P[2], P[0])
    c += t(450, 190, 'hasta que', 15, TXT, 'bold') + t(450, 212, 'esté bien', 15, TXT, 'bold')
    c += t(450, 348, 'Calibrar es repetir este ciclo hasta que el error quede dentro del margen', 15, GRIS)
    return svg(900, 382, f'<g transform="translate(0 14)">{c}</g>')


# ---------------------------------------------------------------- Misión 15
def indices():
    c = t(450, 30, 'Una lista es una fila de casilleros numerados', 18, VIOP, 'bold') + mono(450, 70, 'pasos = ["avanzar", "girar", "avanzar", "frenar"]', 17, TXT)
    for i, v in enumerate(('"avanzar"', '"girar"', '"avanzar"', '"frenar"')):
        x = 110 + i * 175
        c += f'<rect x="{x}" y="110" width="160" height="70" rx="8" fill="{AMA}" stroke="{TXT}" stroke-width="3"/>' + mono(x + 80, 152, v, 16, TXT) + d.insignia(x + 80, 214, i)
    c += t(60, 218, 'índice', 14, VIOP, 'bold') + caja(120, 256, 660, 80, LILA) + mono(450, 288, 'pasos[1]  →  "girar"        len(pasos)  →  4', 16, TXT) + t(450, 316, 'los índices empiezan en cero, igual que range(n)', 14.5, GRIS)
    return svg(900, 352, c)


def desempaquetar():
    c = t(450, 30, 'Cada paso es una pareja, y el for la reparte en dos variables', 18, VIOP, 'bold')
    c += f'<rect x="270" y="60" width="360" height="64" rx="10" fill="{AMA}" stroke="{TXT}" stroke-width="3"/>' + mono(450, 100, '(ton.girar_der, GIRO_DER)', 20, TXT)
    c += flecha(380, 124, 250, 196, VIO, 4) + flecha(540, 124, 650, 196, NAR, 4)
    c += caja(90, 200, 320, 106, '#FFFFFF', VIO, 3) + mono(250, 232, 'movimiento', 18, VIOP) + t(250, 262, 'qué hacer: una función', 14.5, GRIS) + t(250, 286, 'se usa con movimiento(50)', 14.5, GRIS)
    c += caja(490, 200, 320, 106, '#FFFFFF', NAR, 3) + mono(650, 232, 'segundos', 18, NAR) + t(650, 262, 'cuánto dura: un número', 14.5, GRIS) + t(650, 286, 'se usa con time.sleep(segundos)', 14.5, GRIS)
    return svg(900, 322, c)


def pwm_respuesta():
    c = t(450, 28, 'PWM al 50 %: tres cosas distintas', 18, VIOP, 'bold')
    x0, x1 = 244, 870
    per = (x1 - x0) / 6
    filas = (('La entrada del controlador', 'alto o bajo', 70), ('La corriente del motor', 'sube y baja un poco', 170), ('La velocidad de la rueda', 'casi pareja', 270))
    for nombre, nota, y in filas:
        c += t(14, y - 6, nombre, 14.5, TXT, 'bold', 'start') + t(14, y + 18, nota, 14.5, GRIS, 'normal', 'start')
        c += f'<line x1="{x0}" y1="{y + 30}" x2="{x1}" y2="{y + 30}" stroke="#C9CCD6" stroke-width="2"/>'
    # pin: onda cuadrada
    y = 70; d_ = f'M{x0} {y + 30}'
    for k in range(6):
        a = x0 + k * per
        d_ += f' L{a:.0f} {y - 20} L{a + per / 2:.0f} {y - 20} L{a + per / 2:.0f} {y + 30} L{a + per:.0f} {y + 30}'
    c += f'<path d="{d_}" fill="none" stroke="{VIO}" stroke-width="3.5"/>'
    # corriente: modelo de primer orden (sube con el pin alto, baja con el pin bajo)
    N = 600; dt = 6 / N; tau = 0.9; corr = 0.0; vel = 0.0; pc = []; pv = []
    for n in range(N + 1):
        tt = n * dt; alto = (tt % 1) < 0.5
        corr += ((1.0 if alto else 0.0) - corr) * dt / tau
        vel += (corr - vel) * dt / 1.6
        x = x0 + (x1 - x0) * n / N
        pc.append((x, 200 - 80 * corr)); pv.append((x, 300 - 90 * vel))
    c += '<path d="M' + ' L'.join(f'{x:.1f} {yy:.1f}' for x, yy in pc) + f'" fill="none" stroke="{NAR}" stroke-width="3.5"/>'
    c += '<path d="M' + ' L'.join(f'{x:.1f} {yy:.1f}' for x, yy in pv) + f'" fill="none" stroke="{OK}" stroke-width="3.5"/>'
    c += t(535, 340, 'tiempo →  (dibujo de la idea, no una medición)', 13, GRIS)
    return svg(900, 356, c)


SALIDAS = {'escala-velocidad': escala(), 'pisos-funciones': pisos(), 'velocidad': velocidad(), 'arcos': arcos(), 'centros-de-giro': centros(), 'cuarto-de-vuelta': cuarto(),
           'periodo-pwm': periodo(), 'pwm-respuesta': pwm_respuesta(), 'zona-muerta': zona_muerta(), 'ciclo-calibrar': calibrar(), 'desempaquetar': desempaquetar()}
for nombre, contenido in SALIDAS.items():
    p = RAIZ / 'parte4' / 'diagramas' / f'{nombre}.svg'; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(contenido, encoding='utf-8')
(RAIZ / 'parte2' / 'diagramas' / 'lista-indices.svg').write_text(indices(), encoding='utf-8')   # se enseña en la Misión 7
print(len(SALIDAS), 'archivos')
