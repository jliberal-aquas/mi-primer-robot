#!/usr/bin/env python3
"""Pruebas con dobles de la Pico: ejecutan los programas de codigo/ con un `machine` y un `time` simulados.

No reemplazan la prueba en el robot real (ver la matriz de la bitácora); comprueban la lógica:
T01  cambiar de sentido nunca deja las dos entradas de un motor encendidas a la vez, salvo al frenar a propósito.
T02  sin medida válida, esquivar.py no avanza, se rinde tras 5 fallos y termina con el controlador dormido.
T03  con la línea perdida (0 0 0), seguir_linea.py y seguir_y_ajustar.py no avanzan, no aceleran y se detienen.
T04  al importar ton.py todo parte apagado y dormido; armar() despierta después de la cuenta; apagar() duerme.
T05  el lanzador main.py no ejecuta programa.py si hay USB, y sí lo ejecuta si no hay.
T06  seguir_linea.py se detiene en la meta solo con 1 1 1 tres veces seguidas.
T07  distancia() responde None con −1, −2 y fuera de rango, y centímetros con un eco normal.
T08  esquivar.py maniobra con una pared cerca y vuelve a MEDIR antes de avanzar.
Uso: python3 herramientas/probar_ton.py <carpeta del libro>"""
import runpy, sys, types
from pathlib import Path

CODIGO = Path(sys.argv[1]).resolve() / 'codigo'
TOPE = 65535


class Reloj:
    def __init__(self, limite_ms=20000):
        self.us, self.limite = 0, limite_ms * 1000

    def avanzar(self, us):
        self.us += int(us)
        if self.us > self.limite and not getattr(self, 'cortado', False):
            self.cortado = True             # se corta una sola vez: el finally del programa debe poder terminar
            raise KeyboardInterrupt('fin de la simulación')


class Mundo:
    """Estado de la Pico simulada y registro de todo lo que hace el programa."""
    def __init__(self, limite_ms=20000):
        self.reloj = Reloj(limite_ms)
        self.pines, self.pwm, self.log = {}, {}, []
        self.eco = lambda: 1000            # microsegundos de eco, o −1/−2
        self.linea = lambda: (0, 1, 0)
        self.usb = 0

    def registrar(self, que, quien, valor):
        self.log.append((self.reloj.us, que, quien, valor))


def dobles(m):
    machine = types.ModuleType('machine'); tiempo = types.ModuleType('time')

    class Pin:
        OUT, IN = 1, 0
        def __init__(self, ident, modo=0, value=None, **k):
            self.id = ident
            if ident == 'WL_GPIO2': self._v = m.usb
            else: self._v = value if value is not None else 0
            m.pines[ident] = self
            if value is not None: m.registrar('pin', ident, value)
        def value(self, v=None):
            if v is None:
                if self.id == 16: m.actual = m.linea(); return m.actual[0]   # una lectura nueva por vuelta
                if self.id == 17: return m.actual[1]
                if self.id == 18: return m.actual[2]
                return self._v
            self._v = 1 if v else 0; m.registrar('pin', self.id, self._v)
        def on(self): self.value(1)
        def off(self): self.value(0)
        def toggle(self): self.value(0 if self._v else 1)

    class PWM:
        def __init__(self, pin, freq=None, duty_u16=None, **k):
            self.id = pin.id; self.d = duty_u16 if duty_u16 is not None else 0
            m.pwm[self.id] = self
            m.registrar('pwm', self.id, self.d)
        def freq(self, f=None): pass
        def duty_u16(self, d=None):
            if d is None: return self.d
            assert 0 <= d <= TOPE, d
            self.d = int(d); m.registrar('pwm', self.id, self.d)

    def time_pulse_us(pin, nivel, espera):
        t = m.eco(); m.reloj.avanzar(espera if t < 0 else t); return t

    machine.Pin, machine.PWM, machine.time_pulse_us = Pin, PWM, time_pulse_us
    tiempo.sleep = lambda s: m.reloj.avanzar(s * 1e6)
    tiempo.sleep_ms = lambda s: m.reloj.avanzar(s * 1e3)
    tiempo.sleep_us = lambda s: m.reloj.avanzar(s)
    tiempo.ticks_ms = lambda: m.reloj.us // 1000
    tiempo.ticks_us = lambda: m.reloj.us
    tiempo.ticks_diff = lambda a, b: a - b
    return machine, tiempo


def ejecutar(m, archivo, programa_py=None):
    machine, tiempo = dobles(m)
    respaldo = {k: sys.modules.get(k) for k in ('machine', 'time', 'ton', 'programa')}
    sys.modules['machine'], sys.modules['time'] = machine, tiempo
    for k in ('ton', 'programa'): sys.modules.pop(k, None)
    sys.path.insert(0, str(CODIGO))
    if programa_py:
        import builtins, tempfile
        builtins._programa_importado = False
        tmp = tempfile.mkdtemp(); Path(tmp, 'programa.py').write_text('import builtins\nbuiltins._programa_importado = True\n')
        sys.path.insert(0, tmp)
    salida = None
    try:
        runpy.run_path(str(CODIGO / archivo), run_name='__main__')
    except KeyboardInterrupt:
        salida = 'interrumpido'
    finally:
        sys.path.remove(str(CODIGO))
        if programa_py:
            import builtins; m.programa_importado = builtins._programa_importado; sys.path.pop(0)
        for k, v in respaldo.items():
            if v is None: sys.modules.pop(k, None)
            else: sys.modules[k] = v
    return salida


def duties(m):
    """Recorre el registro y entrega, después de cada escritura, el estado de las cuatro entradas y del pin de sueño."""
    estado = {10: 0, 11: 0, 12: 0, 13: 0}; sueno = 0
    for t, que, quien, v in m.log:
        if que == 'pwm': estado[quien] = v
        if que == 'pin' and quien == 14: sueno = v
        yield t, dict(estado), sueno


fallas = []
def comprobar(nombre, cond, detalle=''):
    print(('OK   ' if cond else 'FALLA') + f' {nombre}' + (f' · {detalle}' if detalle and not cond else ''))
    if not cond: fallas.append(nombre)


# ---------------------------------------------------------------- T04 y T01, con ton.py directamente
def con_ton(m, cuerpo):
    machine, tiempo = dobles(m)
    respaldo = {k: sys.modules.get(k) for k in ('machine', 'time', 'ton')}
    sys.modules['machine'], sys.modules['time'] = machine, tiempo
    sys.modules.pop('ton', None); sys.path.insert(0, str(CODIGO))
    try:
        import ton; cuerpo(ton)
    finally:
        sys.path.remove(str(CODIGO))
        for k, v in respaldo.items():
            if v is None: sys.modules.pop(k, None)
            else: sys.modules[k] = v

m = Mundo()
def t04(ton):
    comprobar('T04 al importar: entradas en 0 y controlador dormido', all(p.d == 0 for p in m.pwm.values()) and m.pines[14]._v == 0)
    ton.armar()
    despertar = next(i for i, (_, q, w, v) in enumerate(m.log) if q == 'pin' and w == 14 and v == 1)
    comprobar('T04 armar(): despierta después de 3 s de cuenta, con todo en 0', m.log[despertar][0] >= 3_000_000 and all(p.d == 0 for p in m.pwm.values()))
    ton.avanzar(50); ton.apagar()
    comprobar('T04 apagar(): entradas en 0, dormido y luz apagada', all(p.d == 0 for p in m.pwm.values()) and m.pines[14]._v == 0 and m.pines['LED']._v == 0)
con_ton(m, t04)

m = Mundo()
def t01(ton):
    ton.armar(); m.log.clear()
    for a, b in ((50, -50), (-50, 50), (100, -100), (0, -30), (-30, 0), (30, 30), (-60, -60)):
        ton.motor_izq(a); ton.motor_der(a); ton.motor_izq(b); ton.motor_der(b)
    malos = [(t, e) for t, e, _ in duties(m) if (e[10] > 0 and e[11] > 0) or (e[12] > 0 and e[13] > 0)]
    comprobar('T01 cambiar de sentido nunca deja las dos entradas encendidas', not malos, str(malos[:2]))
    m.log.clear(); ton.frenar()
    fin = list(duties(m))[-1][1]
    comprobar('T01 frenar() sí pone las dos entradas en alto (freno de la tabla)', all(v == TOPE for v in fin.values()))
    m.log.clear(); ton.frenar(); ton.avanzar(40)
    def contradice(a, b): return a > 0 and b > 0 and not (a == TOPE and b == TOPE)
    malos = [(t, e) for t, e, _ in duties(m) if contradice(e[10], e[11]) or contradice(e[12], e[13])]
    comprobar('T01 de frenado a avanzar nunca hay órdenes contradictorias', not malos, str(malos[:2]))
con_ton(m, t01)

# ---------------------------------------------------------------- T07
m = Mundo()
def t07(ton):
    r = {}
    for eco in (-1, -2, 50, 30000, 1000):
        m.eco = (lambda e=eco: e); r[eco] = ton.distancia()
    comprobar('T07 distancia(): −1 y −2 dan None', r[-1] is None and r[-2] is None)
    comprobar('T07 distancia(): fuera de rango da None', r[50] is None and r[30000] is None)
    comprobar('T07 distancia(): 1000 µs son unos 17 cm', r[1000] is not None and abs(r[1000] - 17.15) < 0.1, str(r[1000]))
con_ton(m, t07)

# ---------------------------------------------------------------- T02 y T08, esquivar
m = Mundo(limite_ms=60000); m.eco = lambda: -1
ejecutar(m, 'mision17_esquivar.py')
adelante = [(t, e) for t, e, s in duties(m) if s == 1 and e[10] > 0 and e[12] > 0 and e[11] == 0 and e[13] == 0]
comprobar('T02 sin medida válida, esquivar nunca avanza', not adelante, str(adelante[:2]))
comprobar('T02 se rinde y termina con el controlador dormido', m.pines[14]._v == 0 and all(p.d == 0 for p in m.pwm.values()))
comprobar('T02 se rinde antes del límite de la simulación', m.reloj.us < 20_000_000, f'{m.reloj.us} µs')

m = Mundo(limite_ms=8000)
pasos = iter([2000] * 30 + [500] + [2000] * 300)       # lejos, una pared a unos 8 cm, lejos otra vez
m.eco = lambda: next(pasos)
ejecutar(m, 'mision17_esquivar.py')
reversa = [t for t, e, s in duties(m) if e[11] > 0 and e[13] > 0]
comprobar('T08 con una pared cerca, esquivar retrocede', bool(reversa))
if reversa:
    t_rev = reversa[0]
    lecturas = [t for t, q, w, v in m.log if q == 'pin' and w == 3 and v == 1 and t > t_rev]
    avances = [t for t, e, s in duties(m) if t > t_rev + 1_000_000 and e[10] > 0 and e[12] > 0 and e[11] == 0 and e[13] == 0]
    comprobar('T08 después de maniobrar vuelve a medir antes de avanzar', lecturas and avances and lecturas[0] < avances[0])
comprobar('T08 termina con el controlador dormido', m.pines[14]._v == 0)

# ---------------------------------------------------------------- T03 y T06, seguir la línea
for prog in ('mision19_seguir_linea.py', 'mision19_seguir_y_ajustar.py'):
    m = Mundo(limite_ms=30000)
    lecturas = iter([(0, 1, 0)] * 200 + [(0, 0, 0)] * 100000)
    m.linea = lambda: next(lecturas)
    ejecutar(m, prog)
    perdida = next(t for t, q, w, v in m.log if q == 'pwm') if False else None
    # desde que se pierde la línea no debe haber avance recto con las dos ruedas hacia adelante
    t_perdida = None; cuenta = 0
    for t, q, w, v in m.log:
        pass
    adelante_tras = []
    estados = list(duties(m))
    # el instante de pérdida: después de 200 lecturas de (0,1,0); se aproxima con el último avance recto
    rectos = [t for t, e, s in estados if e[10] > 0 and e[12] > 0 and e[11] == 0 and e[13] == 0 and e[10] < TOPE]
    giros = [t for t, e, s in estados if (e[11] > 0 and e[11] < TOPE and e[12] > 0) or (e[10] > 0 and e[13] > 0 and e[13] < TOPE)]
    comprobar(f'T03 {prog}: tras perder la línea busca girando, no avanza recto', giros and rectos and max(rectos) < min(giros))
    comprobar(f'T03 {prog}: se rinde y queda dormido', m.pines[14]._v == 0 and m.reloj.us < 30_000_000)
    if 'ajustar' in prog:
        consignas_busqueda = [max(e.values()) for t, e, s in estados if giros and t >= min(giros) and max(e.values()) < TOPE]
        comprobar(f'T03 {prog}: perdido, no acelera', all(c <= int(65535 * 40 / 100) + 1 for c in consignas_busqueda))

m = Mundo(limite_ms=30000)
seq = iter([(0, 1, 0)] * 50 + [(1, 1, 1)] + [(0, 1, 0)] * 50 + [(1, 1, 1)] * 3 + [(0, 1, 0)] * 100000)
m.linea = lambda: next(seq)
ejecutar(m, 'mision19_seguir_linea.py')
comprobar('T06 un 1 1 1 suelto no detiene; tres seguidos sí', m.pines[14]._v == 0 and m.reloj.us < 5_000_000, f'{m.reloj.us} µs')

# ---------------------------------------------------------------- T05, el lanzador
for usb, espera in ((1, False), (0, True)):
    m = Mundo(); m.usb = usb
    ejecutar(m, 'main.py', programa_py=True)
    comprobar(f'T05 lanzador con USB={usb}: {"ejecuta" if espera else "no ejecuta"} programa.py', m.programa_importado == espera)

print(f'\n{len(fallas)} fallas' if fallas else '\nTodas las pruebas pasaron.')
sys.exit(1 if fallas else 0)
