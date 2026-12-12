#!/usr/bin/env python3
"""Parte 2 en profundidad: fundamentos de programación.
Uso: python3 dibujar7.py <carpeta del libro>"""
import sys
from pathlib import Path
import dibujar as d
from dibujar import svg, t, flecha, ton, marca, VIO, VIOP, LILA, AMA, KRAFT, KRAFT2, BORDE, TXT, GRIS
from dibujar2 import caja, mono, pico_mini, VERDE, ROJO, AZUL

RAIZ = Path(sys.argv[1])
OK, MAL, NAR = '#1E9E5A', '#D43D3D', '#E8862A'


def codigo(x, y, lineas, w=360, tam=16, alto=30, resalta=None, fondo=LILA):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{len(lineas) * alto + 20}" rx="10" fill="{fondo}" stroke="{VIO}" stroke-width="2.5"/>'
    for i, l in enumerate(lineas):
        yy = y + 32 + i * alto
        if resalta is not None and i == resalta: s += f'<rect x="{x + 6}" y="{yy - 20}" width="{w - 12}" height="{alto - 2}" rx="5" fill="{AMA}"/>'
        sangria = len(l) - len(l.lstrip(' '))
        s += f'<text x="{x + 16 + sangria * tam * 0.6:.0f}" y="{yy}" font-size="{tam}" fill="{TXT}" font-weight="bold" font-family="Courier, monospace">{l.lstrip(" ")}</text>'
    return s


# ---------------------------------------------------------------- Misión 4
def receta():
    c = caja(20, 14, 420, 290, '#FFFFFF', NAR, 3) + t(230, 46, 'Una receta', 19, NAR, 'bold')
    for i, l in enumerate(('Mezcla harina, leche y un huevo', 'Calienta la sartén', 'Repite 6 veces: vierte y da vuelta', 'Si se quema, baja el fuego')):
        c += f'<circle cx="54" cy="{92 + i * 52}" r="16" fill="{NAR}"/>' + t(54, 98 + i * 52, str(i + 1), 17, '#FFFFFF', 'bold') + t(82, 98 + i * 52, l, 16, TXT, 'normal', 'start')
    c += caja(460, 14, 420, 290, '#FFFFFF', VIO, 3) + t(670, 46, 'Un programa', 19, VIO, 'bold')
    for i, l in enumerate(('led = Pin("LED", Pin.OUT)', 'pausa = 0.5', 'for i in range(6):', 'if distancia &lt; 10:')):
        c += f'<circle cx="494" cy="{92 + i * 52}" r="16" fill="{VIO}"/>' + t(494, 98 + i * 52, str(i + 1), 17, '#FFFFFF', 'bold') + mono(522, 98 + i * 52, l, 15, TXT, 'start')
    c += t(450, 330, 'Las dos son instrucciones exactas, en orden, con repeticiones y decisiones', 15, GRIS)
    return svg(900, 348, c)


def traductor():
    c = caja(20, 60, 250, 150, LILA) + t(145, 92, 'Tú escribes', 17, VIOP, 'bold') + mono(145, 140, 'led.on()', 22, TXT) + t(145, 184, 'Python: casi palabras', 14, GRIS)
    c += flecha(270, 135, 322, 135, VIO, 5)
    c += caja(325, 40, 250, 190, AMA, TXT, 3) + t(450, 76, 'MicroPython', 18, TXT, 'bold') + t(450, 112, '1. compila a bytecode', 15, TXT) + t(450, 140, '2. su máquina virtual', 15, TXT) + t(450, 162, 'ejecuta cada', 15, TXT) + t(450, 184, 'instrucción', 15, TXT)
    c += flecha(575, 135, 627, 135, VIO, 5)
    c += caja(630, 60, 250, 150, '#22242C', TXT, 3) + t(755, 92, 'El chip entiende', 17, '#FFFFFF', 'bold') + mono(755, 132, '1011 0010', 18, AMA) + mono(755, 158, '0100 1101', 18, AMA) + t(755, 190, 'solo unos y ceros', 14, '#DADBE3')
    c += t(450, 264, 'Dibujo simplificado: los números del chip son solo un ejemplo', 15, GRIS)
    return svg(900, 284, c)


def repl():
    import math
    c = ''
    nod = (('1. Lee', 'lo que escribiste', 450, 70), ('2. Calcula', 'ejecuta la orden', 700, 250), ('3. Responde', 'escribe el resultado', 200, 250))
    for a, b, x, y in nod:
        c += f'<circle cx="{x}" cy="{y}" r="74" fill="{LILA}" stroke="{VIO}" stroke-width="4"/>' + t(x, y - 2, a, 20, VIOP, 'bold') + t(x, y + 24, b, 14, GRIS)
    c += flecha(518, 110, 646, 198, VIO, 5) + flecha(624, 262, 278, 262, VIO, 5) + flecha(252, 196, 388, 112, VIO, 5)
    c += codigo(350, 148, ('&gt;&gt;&gt; 2 + 2', '4', '&gt;&gt;&gt;'), 200, 16, 26, None, '#FFFFFF')
    c += t(450, 348, 'La consola repite estos tres pasos cada vez que aprietas Enter', 15, GRIS)
    return svg(900, 384, f'<g transform="translate(0 18)">{c}</g>')


def capas():
    filas = (('Tu programa', 'lo que tú escribes: main.py', VIO, '#FFFFFF'), ('MicroPython', 'compila y ejecuta: lo instalas una vez', AMA, TXT), ('El chip', 'millones de interruptores', '#22242C', '#FFFFFF'), ('Los pines', 'luces, motores y sensores', VERDE, '#FFFFFF'))
    c = ''
    for i, (a, b, col, tx) in enumerate(filas):
        y = 20 + i * 76
        c += f'<rect x="{150 + i * 0}" y="{y}" width="600" height="62" rx="10" fill="{col}" stroke="{TXT}" stroke-width="3"/>' + t(170, y + 38, a, 20, tx, 'bold', 'start') + t(730, y + 38, b, 15, tx, 'normal', 'end')
        if i < 3: c += flecha(450, y + 62, 450, y + 76, TXT, 3)
    c += t(450, 344, 'Cada capa solo le habla a la de abajo', 15, GRIS)
    return svg(900, 360, c)


# ---------------------------------------------------------------- Misión 5
def pin_salida():
    def caso(x, orden, volt, on):
        s = caja(x, 14, 420, 280, '#FFFFFF', OK if on else GRIS, 3) + mono(x + 210, 48, orden, 20, VIOP)
        s += f'<rect x="{x + 40}" y="80" width="130" height="150" rx="8" fill="#22242C"/>' + t(x + 105, 106, 'dentro del chip', 12, '#DADBE3')
        s += t(x + 62, 140, '3,3 V', 14, AMA, 'bold', 'start') + t(x + 62, 212, '0 V', 14, '#DADBE3', 'bold', 'start')
        ya = 135 if on else 207
        s += f'<line x1="{x + 110}" y1="{ya}" x2="{x + 160}" y2="172" stroke="{AMA}" stroke-width="5" stroke-linecap="round"/><circle cx="{x + 110}" cy="135" r="6" fill="#FFFFFF"/><circle cx="{x + 110}" cy="207" r="6" fill="#FFFFFF"/><circle cx="{x + 160}" cy="172" r="6" fill="#FFFFFF"/>'
        s += f'<line x1="{x + 166}" y1="172" x2="{x + 290}" y2="172" stroke="{TXT}" stroke-width="4"/>' + t(x + 228, 162, 'pin', 13, GRIS)
        s += f'<circle cx="{x + 320}" cy="172" r="30" fill="{AMA if on else "#E5E5EA"}" stroke="{TXT}" stroke-width="3"/>'
        if on: s += ''.join(f'<line x1="{x + 320 + dx}" y1="{172 + dy}" x2="{x + 320 + dx * 1.5}" y2="{172 + dy * 1.5}" stroke="{AMA}" stroke-width="4" stroke-linecap="round"/>' for dx, dy in ((-30, -24), (0, -40), (30, -24)))
        return s + t(x + 210, 270, volt, 15, GRIS)
    return svg(900, 310, caso(20, 'led.on()', 'el pin queda en 3,3 V: pasa corriente', True) + caso(460, 'led.off()', 'el pin queda en 0 V: no pasa nada', False))


def anatomia_linea():
    c = f'<rect x="20" y="20" width="860" height="80" rx="12" fill="{LILA}" stroke="{VIO}" stroke-width="3"/>'
    partes = (('led', 70, 60, VIO, 'un nombre', 'que tú inventas'), ('=', 190, 30, MAL, 'guarda', 'el valor'), ('Pin(', 270, 80, OK, 'la herramienta', 'que maneja pines'), ('"LED"', 400, 110, NAR, 'cuál pin', 'la luz de la placa'), (',', 520, 20, GRIS, '', ''), ('Pin.OUT', 600, 150, AZUL, 'para qué', 'OUT = salida'), (')', 770, 20, OK, '', ''))
    for txt, x, w, col, a, b in partes:
        c += f'<text x="{x}" y="72" font-size="34" fill="{col}" font-weight="bold" font-family="Courier, monospace">{txt}</text>'
        if a:
            cx = x + w / 2
            c += f'<line x1="{x}" y1="112" x2="{x + w}" y2="112" stroke="{col}" stroke-width="4"/><line x1="{cx}" y1="112" x2="{cx}" y2="150" stroke="{col}" stroke-width="3"/>'
            c += t(cx, 174, a, 16, col, 'bold') + t(cx, 196, b, 13, GRIS)
    c += t(450, 240, 'Se lee: «guarda en led un pin, el de la luz, usado como salida»', 16, VIOP, 'bold')
    return svg(900, 260, c)


def objeto_metodo():
    c = (f'<text x="60" y="100" font-size="56" font-weight="bold" font-family="Courier, monospace">'
         f'<tspan fill="{VIO}">led</tspan><tspan fill="{MAL}">.</tspan><tspan fill="{OK}">on</tspan><tspan fill="{GRIS}">()</tspan></text>')
    c += t(110, 140, 'el objeto', 16, VIO, 'bold') + t(110, 162, '¿a quién?', 13, GRIS) + t(228, 140, 'el método', 16, OK, 'bold') + t(228, 162, '¿qué cosa?', 13, GRIS)
    c += t(178, 200, 'el punto: «haz»', 14, MAL, 'bold') + t(330, 200, 'paréntesis', 14, GRIS, 'bold') + t(330, 220, '«¡ahora!»', 13, GRIS)
    c += f'<line x1="178" y1="118" x2="178" y2="184" stroke="{MAL}" stroke-width="2" stroke-dasharray="4 4"/><line x1="298" y1="118" x2="320" y2="184" stroke="{GRIS}" stroke-width="2" stroke-dasharray="4 4"/>'
    c += f'<rect x="520" y="20" width="340" height="240" rx="26" fill="#3A3D4A" stroke="{TXT}" stroke-width="3"/>' + t(690, 56, 'led es como un control remoto', 15, '#FFFFFF', 'bold')
    for i, (b, nota) in enumerate((('on()', 'encender'), ('off()', 'apagar'), ('toggle()', 'cambiar'), ('value(1)', 'poner en 1'))):
        x = 548 + (i % 2) * 156; y = 80 + (i // 2) * 84
        c += f'<rect x="{x}" y="{y}" width="130" height="58" rx="14" fill="{AMA}" stroke="{TXT}" stroke-width="2.5"/>' + mono(x + 65, y + 28, b, 16, TXT) + t(x + 65, y + 48, nota, 12, TXT)
    c += t(450, 290, 'Cada botón del control es un método: una acción que ese objeto sabe hacer', 15, GRIS)
    return svg(900, 308, c)


def secuencial():
    L = ('from machine import Pin', 'import time', 'led = Pin("LED", Pin.OUT)', 'while True:', '    led.toggle()', '    time.sleep(0.5)')
    c = codigo(240, 20, L, 420, 17, 40)
    for i in range(6):
        c += f'<circle cx="210" cy="{46 + i * 40}" r="15" fill="{VIO}"/>' + t(210, 52 + i * 40, str(i + 1), 15, '#FFFFFF', 'bold')
    c += flecha(140, 40, 140, 250, VIO, 5) + t(100, 150, 'baja', 15, VIOP, 'bold')
    c += f'<path d="M660 246 L760 246 L760 166 L668 166" fill="none" stroke="{NAR}" stroke-width="5" stroke-linejoin="round"/>' + flecha(700, 166, 664, 166, NAR, 5) + t(820, 200, 'y vuelve', 15, NAR, 'bold') + t(820, 220, 'a la línea 4', 13, GRIS)
    c += t(450, 300, 'La Pico ejecuta una línea a la vez, de arriba hacia abajo, salvo que un ciclo la haga volver', 15, GRIS)
    return svg(900, 318, c)


def dos_memorias():
    c = caja(20, 14, 420, 270, '#FFFFFF', NAR, 3) + t(230, 46, 'Memoria de trabajo', 19, NAR, 'bold') + t(230, 70, 'la mesa donde trabaja el programa', 14, GRIS)
    for i, (a, b) in enumerate((('led', 'un pin'), ('veces', '3'), ('pausa', '0.2'))):
        c += f'<rect x="{50 + i * 124}" y="100" width="110" height="80" rx="8" fill="{LILA}" stroke="{VIO}" stroke-width="2.5"/>' + mono(105 + i * 124, 130, a, 15) + mono(105 + i * 124, 162, b, 17, TXT)
    c += t(230, 218, 'Rápida, pero se borra', 16, MAL, 'bold') + t(230, 242, 'cada vez que la Pico se apaga', 14, GRIS)
    c += caja(460, 14, 420, 270, '#FFFFFF', OK, 3) + t(670, 46, 'Memoria permanente', 19, OK, 'bold') + t(670, 70, 'el cajón donde se guardan los archivos', 14, GRIS)
    for i, a in enumerate(('main.py', 'ton.py')):
        x = 520 + i * 160
        c += f'<path d="M{x} 100 L{x + 80} 100 L{x + 110} 126 L{x + 110} 184 L{x} 184 Z" fill="#FFFFFF" stroke="{TXT}" stroke-width="2.5" stroke-linejoin="round"/>' + mono(x + 55, 152, a, 15, TXT)
    c += t(670, 218, 'No se borra al apagar', 16, OK, 'bold') + t(670, 242, 'por eso main.py arranca solo', 14, GRIS)
    return svg(900, 300, c)


# ---------------------------------------------------------------- Misión 6
def asignacion():
    c = f'<rect x="150" y="16" width="600" height="70" rx="12" fill="{LILA}" stroke="{VIO}" stroke-width="3"/><text x="450" y="64" font-size="34" fill="{TXT}" font-weight="bold" font-family="Courier, monospace" text-anchor="middle">veces = veces + 1</text>'
    pasos = (('1', 'Mira la derecha', 'veces vale 3', 150), ('2', 'Calcula', '3 + 1 = 4', 380), ('3', 'Guarda', 'veces ahora vale 4', 610))
    for n, a, b, x in pasos:
        c += caja(x, 120, 200, 110, '#FFFFFF') + f'<circle cx="{x + 30}" cy="150" r="17" fill="{VIO}"/>' + t(x + 30, 157, n, 18, '#FFFFFF', 'bold') + t(x + 115, 156, a, 15, VIOP, 'bold') + mono(x + 100, 200, b, 16, TXT)
    c += flecha(350, 175, 378, 175, VIO, 4) + flecha(580, 175, 608, 175, VIO, 4)
    c += flecha(640, 92, 300, 92, MAL, 4) + t(470, 110, 'el signo = trabaja de derecha a izquierda', 14, MAL, 'bold')
    c += t(450, 262, 'No es una igualdad de matemáticas: es una orden de guardar', 15, GRIS)
    return svg(900, 280, c)


def tipos():
    datos = (('Entero', 'int', '3', 'para contar', VIO), ('Decimal', 'float', '0.2', 'para medir', AZUL), ('Texto', 'str', '"Tón"', 'entre comillas', NAR), ('Verdad', 'bool', 'True', 'sí o no', OK))
    c = ''
    for i, (a, b, v, nota, col) in enumerate(datos):
        x = 20 + i * 220
        c += caja(x, 14, 200, 230, '#FFFFFF', col, 3) + t(x + 100, 48, a, 20, col, 'bold') + mono(x + 100, 76, b, 15, GRIS)
        c += f'<rect x="{x + 30}" y="100" width="140" height="70" rx="10" fill="{AMA}" stroke="{TXT}" stroke-width="2.5"/>' + mono(x + 100, 144, v, 22, TXT) + t(x + 100, 206, nota, 15, TXT)
    c += t(450, 276, 'El tipo decide qué se puede hacer con un dato: los números se suman, los textos se pegan', 15, GRIS)
    return svg(900, 294, c)


def traza():
    c = codigo(20, 20, ('for i in range(3):', '    print("Destello", i + 1)', 'print("Listo")'), 400, 16, 34)
    X = (460, 560, 660, 880); cab = ('vuelta', 'i', 'la consola escribe')
    c += f'<rect x="460" y="20" width="420" height="40" rx="8" fill="{VIO}"/>' + t(510, 46, cab[0], 15, '#FFFFFF', 'bold') + t(610, 46, cab[1], 15, '#FFFFFF', 'bold') + t(770, 46, cab[2], 15, '#FFFFFF', 'bold')
    filas = (('1', '0', 'Destello 1'), ('2', '1', 'Destello 2'), ('3', '2', 'Destello 3'), ('fin', '—', 'Listo'))
    for r, (a, b, s_) in enumerate(filas):
        y = 60 + r * 44
        c += f'<rect x="460" y="{y}" width="420" height="44" fill="{LILA if r % 2 == 0 else "#FFFFFF"}" stroke="{VIO}" stroke-width="1.5"/>' + t(510, y + 28, a, 16, TXT) + mono(610, y + 28, b, 17, TXT) + mono(770, y + 28, s_, 15, TXT)
    c += t(220, 170, 'Sigue el programa con el dedo', 16, VIOP, 'bold') + t(220, 194, 'y anota cada valor: eso es', 14, GRIS) + t(220, 214, 'una tabla de seguimiento', 14, GRIS)
    return svg(900, 256, c)


def bloques():
    L = (('while True:', 0), ('    for i in range(3):', 1), ('        led.on()', 2), ('        time.sleep(0.2)', 2), ('        led.off()', 2), ('        time.sleep(0.2)', 2), ('    time.sleep(2)', 1), ('print("nunca llega aquí")', 0))
    col = ('#FFFFFF', '#E3D8FA', '#C9B6F2'); c = ''
    for i, (l, n) in enumerate(L):
        y = 20 + i * 38
        c += f'<rect x="{60 + n * 56}" y="{y}" width="{520 - n * 56}" height="38" fill="{col[n]}" stroke="{VIO}" stroke-width="1.5"/>'
        c += f'<text x="{76 + n * 56}" y="{y + 26}" font-size="16" fill="{TXT}" font-weight="bold" font-family="Courier, monospace">{l.strip()}</text>'
    for n, (a, b, y) in enumerate((('Sin sangría', 'fuera de todo', 40), ('Una sangría', 'dentro del while', 96), ('Dos sangrías', 'dentro del for', 172))):
        c += f'<rect x="620" y="{y - 22}" width="26" height="26" rx="5" fill="{col[n]}" stroke="{VIO}" stroke-width="2"/>' + t(660, y - 4, a, 16, VIOP, 'bold', 'start') + t(660, y + 16, b, 13, GRIS, 'normal', 'start')
    c += t(450, 350, 'La sangría dibuja cajas dentro de cajas: cada una dice qué se repite', 15, GRIS)
    return svg(900, 368, c)


# ---------------------------------------------------------------- Misión 7
def and_or():
    def tabla(x, op, titulo, res):
        s = caja(x, 14, 420, 270, '#FFFFFF') + mono(x + 210, 48, op, 22, VIOP) + t(x + 210, 74, titulo, 14, GRIS)
        for r, (a, b) in enumerate(((True, True), (True, False), (False, True), (False, False))):
            y = 104 + r * 42
            s += marca(a, x + 80, y) + marca(b, x + 160, y) + flecha(x + 200, y, x + 280, y, GRIS, 3) + marca(res[r], x + 320, y)
        return s
    c = tabla(20, 'and', 'verdadero solo si las DOS lo son', (True, False, False, False)) + tabla(460, 'or', 'verdadero si AL MENOS UNA lo es', (True, True, True, False))
    return svg(900, 300, c)


def llamada():
    c = codigo(20, 20, ('def saludar():', '    print("Hola")', '    print("Soy Tón")'), 330, 16, 34, None, '#FFFFFF') + t(185, 162, 'La función: se define una vez', 14, GRIS)
    c += codigo(540, 20, ('print("Empiezo")', 'saludar()', 'print("Sigo")', 'saludar()', 'print("Fin")'), 340, 16, 34, 1) + t(710, 230, 'El programa principal', 14, GRIS)
    c += f'<path d="M540 80 C460 80 430 50 354 50" fill="none" stroke="{VIO}" stroke-width="4"/>' + flecha(380, 51, 352, 50, VIO, 4) + t(446, 46, '1. salta', 14, VIOP, 'bold')
    c += f'<path d="M350 110 C430 110 460 118 540 118" fill="none" stroke="{NAR}" stroke-width="4"/>' + flecha(514, 118, 540, 118, NAR, 4) + t(446, 138, '2. vuelve', 14, NAR, 'bold')
    c += t(450, 264, 'Llamar a una función es saltar a sus líneas y volver al punto exacto donde estabas', 15, GRIS)
    return svg(900, 282, c)


def retorno():
    c = caja(30, 60, 190, 60, AMA, TXT) + mono(125, 97, '1000', 22, TXT) + t(125, 144, 'entra un dato', 14, GRIS)
    c += flecha(220, 90, 318, 90, TXT, 4)
    c += f'<rect x="320" y="30" width="260" height="120" rx="18" fill="{VIO}" stroke="{VIOP}" stroke-width="4"/>' + mono(450, 82, 'a_centimetros', 19, '#FFFFFF') + t(450, 116, 'calcula adentro', 14, '#D7C4FF')
    c += flecha(580, 90, 678, 90, OK, 4) + caja(680, 60, 190, 60, '#FFFFFF', OK, 3) + mono(775, 97, '17.15', 22, TXT) + t(775, 144, 'return: sale un resultado', 14, OK, 'bold')
    c += codigo(250, 190, ('d = a_centimetros(1000)',), 400, 17, 34)
    c += t(450, 268, 'El resultado vuelve al lugar de la llamada y ahí se puede guardar', 15, GRIS)
    return svg(900, 286, c)


def serie():
    c = caja(20, 50, 170, 110, LILA) + t(105, 84, 'El computador', 15, VIOP, 'bold') + t(105, 110, 'quiere enviar', 13, GRIS) + mono(105, 144, 'H = 72', 24, TXT)
    c += f'<line x1="190" y1="105" x2="710" y2="105" stroke="{TXT}" stroke-width="6"/>'
    for i, b in enumerate('01001000'):
        x = 230 + i * 60
        c += f'<rect x="{x - 22}" y="80" width="44" height="50" rx="8" fill="{AMA if b == "1" else "#FFFFFF"}" stroke="{TXT}" stroke-width="2.5"/>' + mono(x, 114, b, 24, TXT)
    c += flecha(250, 160, 690, 160, VIO, 4) + t(470, 186, 'un byte: ocho unos y ceros, uno detrás del otro', 14, VIOP, 'bold')
    c += caja(710, 50, 170, 110, VERDE, '#0E5A2E', 3) + t(795, 84, 'La Pico', 15, '#FFFFFF', 'bold') + t(795, 110, 'los junta y lee', 13, '#D8F0E0') + mono(795, 144, '"H"', 26, '#FFFFFF')
    c += t(450, 30, 'Comunicación en serie: los bytes viajan en fila', 18, VIOP, 'bold')
    c += t(450, 222, 'Idea simplificada: el USB además usa dos cables de datos en pareja y agrupa los bytes en paquetes', 14, GRIS)
    return svg(900, 240, c)


SALIDAS = {'serie-bits': serie(), 'receta-programa': receta(), 'traductor': traductor(), 'repl': repl(), 'capas': capas(), 'pin-salida': pin_salida(), 'anatomia-linea': anatomia_linea(), 'objeto-metodo': objeto_metodo(),
           'secuencial': secuencial(), 'dos-memorias': dos_memorias(), 'asignacion': asignacion(), 'tipos': tipos(), 'traza-for': traza(), 'bloques': bloques(), 'and-or': and_or(), 'llamada': llamada(), 'retorno': retorno()}
for nombre, contenido in SALIDAS.items():
    p = RAIZ / 'parte2' / 'diagramas' / f'{nombre}.svg'; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(contenido, encoding='utf-8')
print(len(SALIDAS), 'archivos')
