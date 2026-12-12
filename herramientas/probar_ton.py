#!/usr/bin/env python3
"""Pruebas con dobles de la Pico: ejecutan los programas de codigo/ con un `machine` y un `time` simulados.

No reemplazan la prueba en el robot real (ver la matriz de la bitácora); comprueban la lógica, incluidas fallas inyectadas:
T01  cambiar de sentido nunca deja las dos entradas en alto salvo frenando, y al invertir frena antes al menos 150 ms.
T02  sin medida válida, esquivar.py no avanza, se rinde tras 5 fallos seguidos y termina dormido y avisando.
T03  con la línea perdida, los dos seguidores buscan hacia el último lado, no avanzan recto y se rinden dormidos.
T04  importar ton no mueve nada; armar() no despierta sin el botón (ni con un toque corto), sí tras 0,5 s + cuenta.
T05  apagar() duerme al controlador ANTES que nada, aunque las entradas fallen; es repetible.
T06  en los dos seguidores, un 1 1 1 suelto no detiene y tres seguidos sí.
T07  distancia(): −1, −2, fuera de rango y ECHO ya en alto dan None; 1000 µs son unos 17 cm.
T08  esquivar maniobra con una pared cerca y vuelve a medir antes de avanzar.
T09  esquivar: cualquier medida válida reinicia los fallos (4 malas + 1 buena cerca, repetido, no lo rinde).
T10  medir_ciclo.py nunca despierta al controlador ni enciende un motor.
T11  esquivar se detiene solo a los 30 s aunque todo vaya bien.
T12  los dos seguidores avisan con la luz al perderse; sin haber visto un lado, se rinden sin buscar.
T13  el lanzador main.py ejecuta programa.py, y aun así nada se mueve sin el botón.
T14  todos los programas que usan ton terminan dormidos y sin errores, con el botón apretado 1 s.
Uso: python3 herramientas/probar_ton.py <carpeta del libro>"""
import runpy, sys, types
from pathlib import Path

CODIGO = Path(sys.argv[1]).resolve() / 'codigo'
TOPE = 65535
MODULOS = ('machine', 'time', 'ton', 'programa', 'seguidor', 'medidas')


class Reloj:
    def __init__(self, limite_ms=20000):
        self.us, self.limite = 0, limite_ms * 1000

    def avanzar(self, us):
        self.us += int(us)
        if self.us > self.limite and not getattr(self, 'cortado', False):
            self.cortado = True             # se corta una sola vez: el finally del programa debe poder terminar
            raise KeyboardInterrupt('fin de la simulación')


def boton_apretado(desde_s, hasta_s):
    return lambda us: 0 if desde_s * 1e6 <= us < hasta_s * 1e6 else 1


class Mundo:
    """Estado de la Pico simulada y registro de todo lo que hace el programa."""
    def __init__(self, limite_ms=20000, boton=boton_apretado(0.5, 1.5)):
        self.reloj = Reloj(limite_ms)
        self.pines, self.pwm, self.log = {}, {}, []
        self.eco = lambda: 1000            # microsegundos de eco, o −1/−2
        self.eco_alto = lambda: 0          # nivel de ECHO antes de disparar
        self.linea = lambda: (0, 1, 0)
        self.boton = boton
        self.falla_pwm = False

    def registrar(self, que, quien, valor):
        self.log.append((self.reloj.us, que, quien, valor))


def dobles(m):
    machine = types.ModuleType('machine'); tiempo = types.ModuleType('time')

    class Pin:
        OUT, IN, PULL_UP, PULL_DOWN = 1, 0, 1, 2
        def __init__(self, ident, modo=0, pull=None, value=None, **k):
            self.id = ident
            self._v = value if value is not None else 0
            m.pines[ident] = self
            if value is not None: m.registrar('pin', ident, value)
        def value(self, v=None):
            if v is None:
                if self.id == 16: m.actual = m.linea(); return m.actual[0]   # una lectura nueva por vuelta
                if self.id == 17: return m.actual[1]
                if self.id == 18: return m.actual[2]
                if self.id == 15: return m.boton(m.reloj.us)
                if self.id == 2: return m.eco_alto()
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
            if m.falla_pwm: raise OSError('falla inyectada en PWM')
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


def preparar(m):
    machine, tiempo = dobles(m)
    respaldo = {k: sys.modules.get(k) for k in MODULOS}
    for k in MODULOS: sys.modules.pop(k, None)
    sys.modules['machine'], sys.modules['time'] = machine, tiempo
    sys.path.insert(0, str(CODIGO))
    return respaldo


def restaurar(respaldo, extra=0):
    sys.path.remove(str(CODIGO))
    for _ in range(extra): sys.path.pop(0)
    for k, v in respaldo.items():
        if v is None: sys.modules.pop(k, None)
        else: sys.modules[k] = v


def ejecutar(m, archivo, programa=None):
    """Ejecuta un programa de codigo/. Con `programa`, lo copia como programa.py (para probar el lanzador)."""
    respaldo = preparar(m); extra = 0
    if programa:
        import tempfile
        tmp = tempfile.mkdtemp(); Path(tmp, 'programa.py').write_text((CODIGO / programa).read_text(encoding='utf-8'), encoding='utf-8')
        sys.path.insert(0, tmp); extra = 1
    salida = 'fin'
    try:
        runpy.run_path(str(CODIGO / archivo), run_name='__main__')
    except KeyboardInterrupt:
        salida = 'interrumpido'
    except Exception as e:
        salida = f'error: {e!r}'
    finally:
        restaurar(respaldo, extra)
    return salida


def con_ton(m, cuerpo):
    respaldo = preparar(m)
    try:
        import ton; cuerpo(ton)
    except KeyboardInterrupt:
        pass
    finally:
        restaurar(respaldo)


def duties(m):
    """Recorre el registro y entrega, después de cada escritura, el estado de las cuatro entradas y del pin de sueño."""
    estado = {10: 0, 11: 0, 12: 0, 13: 0}; sueno = 0
    for t, que, quien, v in m.log:
        if que == 'pwm': estado[quien] = v
        if que == 'pin' and quien == 14: sueno = v
        yield t, dict(estado), sueno


def avanza_recto(e):
    return 0 < e[10] < TOPE and 0 < e[12] < TOPE and e[11] == 0 and e[13] == 0


def dormido(m):
    return m.pines[14]._v == 0 and all(p.d == 0 for p in m.pwm.values())


def desperto(m):
    return any(q == 'pin' and w == 14 and v == 1 for _, q, w, v in m.log)


def avisos_finales(m):
    """Cambios de la luz después de la última vez que se durmió el controlador (el aviso de «me perdí»)."""
    ult = max((i for i, (_, q, w, v) in enumerate(m.log) if q == 'pin' and w == 14 and v == 0), default=0)
    primer_apagado = next((i for i, (_, q, w, v) in enumerate(m.log) if i > 0 and q == 'pin' and w == 14 and v == 0
                           and any(q2 == 'pin' and w2 == 14 and v2 == 1 for _, q2, w2, v2 in m.log[:i])), None)
    desde = primer_apagado if primer_apagado is not None else ult
    return sum(1 for _, q, w, v in m.log[desde:] if q == 'pin' and w == 'LED')


fallas = []
def comprobar(nombre, cond, detalle=''):
    print(('OK   ' if cond else 'FALLA') + f' {nombre}' + (f' · {detalle}' if detalle and not cond else ''))
    if not cond: fallas.append(nombre)


# ---------------------------------------------------------------- T04 armar y el botón
m = Mundo(boton=lambda us: 1)
def t04a(ton):
    comprobar('T04 al importar: entradas en 0 y controlador dormido', dormido(m))
    m.reloj.limite = 10_000_000
    ton.armar()
con_ton(m, t04a)
comprobar('T04 sin botón, armar() no despierta al controlador en 10 s', not desperto(m))

m = Mundo(boton=boton_apretado(1.0, 1.2))
con_ton(m, lambda ton: (setattr(m.reloj, 'limite', 10_000_000), ton.armar()))
comprobar('T04 un toque de 0,2 s no arma', not desperto(m))

m = Mundo(boton=boton_apretado(1.0, 2.0))
def t04c(ton):
    ton.armar()
    t_desp = next(t for t, q, w, v in m.log if q == 'pin' and w == 14 and v == 1)
    comprobar('T04 con 1 s de botón despierta después de soltar y de la cuenta de 3 s', t_desp >= 5_000_000, f'{t_desp} µs')
    comprobar('T04 al despertar, las entradas siguen en 0', all(p.d == 0 for p in m.pwm.values()))
con_ton(m, t04c)

m = Mundo(boton=boton_apretado(0.5, 1.5))
def t04d(ton):
    ton.armar(); ton.avanzar(60)
    m.log.clear(); m.boton = boton_apretado(100, 101); m.reloj.limite = m.reloj.us + 5_000_000
    ton.armar()
con_ton(m, t04d)
primero = next(((q, w, v) for _, q, w, v in m.log), None)
comprobar('T04 armar() estando armado duerme primero y no se mueve sin botón', primero == ('pin', 14, 0) and m.pines[14]._v == 0, str(primero))

# ---------------------------------------------------------------- T05 apagar
m = Mundo()
def t05(ton):
    ton.armar(); ton.avanzar(80); m.log.clear()
    ton.apagar()
    comprobar('T05 apagar(): la primera orden es dormir', m.log and m.log[0][1:] == ('pin', 14, 0), str(m.log[:1]))
    comprobar('T05 apagar(): entradas en 0, dormido y luz apagada', dormido(m) and m.pines['LED']._v == 0)
    ton.apagar(); ton.apagar()
    comprobar('T05 apagar() repetido no falla', dormido(m))
    ton.armar.__globals__['dormir'].value(1); ton.avanzar(80); m.falla_pwm = True
    try:
        ton.apagar()
    except OSError:
        pass
    comprobar('T05 aunque fallen las entradas, el controlador queda dormido', m.pines[14]._v == 0)
    m.falla_pwm = False
con_ton(m, t05)

# ---------------------------------------------------------------- T01 cambios de sentido
m = Mundo()
def t01(ton):
    ton.armar(); m.log.clear()
    for a, b in ((50, -50), (-50, 50), (100, -100), (0, -30), (-30, 0), (30, 30), (-60, -60)):
        ton.motor_izq(a); ton.motor_der(a); ton.motor_izq(b); ton.motor_der(b)
    def contradice(a, b): return a > 0 and b > 0 and not (a == TOPE and b == TOPE)
    malos = [(t, e) for t, e, _ in duties(m) if contradice(e[10], e[11]) or contradice(e[12], e[13])]
    comprobar('T01 nunca hay dos entradas encendidas salvo frenando', not malos, str(malos[:2]))
    ton.soltar(); m.log.clear(); ton.motor_izq(50); ton.motor_izq(-50)
    est = list(duties(m))
    freno = [t for t, e, _ in est if e[10] == TOPE and e[11] == TOPE]
    reversa = [t for t, e, _ in est if e[11] > 0 and e[10] == 0]
    comprobar('T01 al invertir, frena al menos 150 ms antes', freno and reversa and reversa[0] - freno[0] >= 150_000, f'{freno[:1]} {reversa[:1]}')
    m.log.clear(); ton.frenar()
    comprobar('T01 frenar() pone las cuatro entradas en alto', all(v == TOPE for v in list(duties(m))[-1][1].values()))
con_ton(m, t01)

# ---------------------------------------------------------------- T07 distancia
m = Mundo()
def t07(ton):
    r = {}
    for eco in (-1, -2, 50, 30000, 1000):
        m.eco = (lambda e=eco: e); r[eco] = ton.distancia()
    comprobar('T07 distancia(): −1 y −2 dan None', r[-1] is None and r[-2] is None)
    comprobar('T07 distancia(): fuera de rango da None', r[50] is None and r[30000] is None)
    comprobar('T07 distancia(): 1000 µs son unos 17 cm', r[1000] is not None and abs(r[1000] - 17.15) < 0.1, str(r[1000]))
    m.eco_alto = lambda: 1; m.eco = lambda: 1000
    comprobar('T07 distancia(): con ECHO ya en alto da None sin disparar', ton.distancia() is None)
con_ton(m, t07)

# ---------------------------------------------------------------- T02, T08, T09, T11 esquivar
m = Mundo(limite_ms=60000); m.eco = lambda: -1
ejecutar(m, 'mision17_esquivar.py')
comprobar('T02 sin medida válida, esquivar nunca avanza', not [1 for t, e, s in duties(m) if s == 1 and avanza_recto(e)])
comprobar('T02 se rinde pronto, dormido', dormido(m) and m.reloj.us < 15_000_000, f'{m.reloj.us} µs')
comprobar('T02 al rendirse avisa con la luz', avisos_finales(m) >= 10)

m = Mundo(limite_ms=12000)
pasos = iter([2000] * 30 + [500] + [2000] * 3000)
m.eco = lambda: next(pasos)
ejecutar(m, 'mision17_esquivar.py')
reversa = [t for t, e, s in duties(m) if e[11] > 0 and e[13] > 0 and e[11] < TOPE]
comprobar('T08 con una pared cerca, esquivar retrocede', bool(reversa))
if reversa:
    t_rev = reversa[0]
    lecturas = [t for t, q, w, v in m.log if q == 'pin' and w == 3 and v == 1 and t > t_rev]
    avances = [t for t, e, s in duties(m) if t > t_rev + 1_000_000 and avanza_recto(e)]
    comprobar('T08 después de maniobrar vuelve a medir antes de avanzar', lecturas and avances and lecturas[0] < avances[0])
comprobar('T08 termina dormido', dormido(m))

m = Mundo(limite_ms=60000)
ciclo = [-1, -1, -1, -1, 500]
contador = iter(range(10 ** 9))
m.eco = lambda: ciclo[next(contador) % 5]
ejecutar(m, 'mision17_esquivar.py')
comprobar('T09 4 malas + 1 buena cercana, repetido, no lo rinde (dura los 30 s tras armar)', m.reloj.us >= 33_000_000 and avisos_finales(m) < 5, f'{m.reloj.us} µs')

m = Mundo(limite_ms=60000); m.eco = lambda: 2000
salida = ejecutar(m, 'mision17_esquivar.py')
comprobar('T11 con camino libre se detiene solo a los 30 s de armado, dormido y sin aviso', 33_000_000 <= m.reloj.us <= 37_000_000 and dormido(m) and salida == 'fin' and avisos_finales(m) < 5, f'{m.reloj.us} µs {salida}')

# ---------------------------------------------------------------- T10 medir_ciclo
m = Mundo(limite_ms=60000)
ejecutar(m, 'mision17_medir_ciclo.py')
comprobar('T10 medir_ciclo.py nunca despierta al controlador ni enciende un motor', not desperto(m) and all(v == 0 for _, q, w, v in m.log if q == 'pwm'))

# ---------------------------------------------------------------- T03, T06, T12 seguidores
for prog in ('mision19_seguir_linea.py', 'mision19_seguir_y_ajustar.py'):
    m = Mundo(limite_ms=30000)
    lecturas = iter([(0, 1, 0)] * 200 + [(1, 1, 0)] * 5 + [(1, 1, 1)] * 2 + [(0, 1, 0)] * 5 + [(0, 0, 0)] * 100000)
    m.linea = lambda: next(lecturas)
    ejecutar(m, prog)
    estados = list(duties(m))
    giros_izq = [t for t, e, s in estados if e[11] > 0 and e[11] < TOPE and e[12] > 0 and e[12] < TOPE]
    rectos = [t for t, e, s in estados if avanza_recto(e)]
    comprobar(f'T03 {prog}: perdida, busca hacia el último lado visto (izq), no hacia el 1 1 1', bool(giros_izq))
    comprobar(f'T03 {prog}: tras perderla no avanza recto', giros_izq and rectos and max(rectos) < min(giros_izq))
    comprobar(f'T03 {prog}: se rinde dormido', dormido(m) and m.reloj.us < 30_000_000)
    comprobar(f'T12 {prog}: al perderse avisa con la luz', avisos_finales(m) >= 10)
    if 'ajustar' in prog:
        busq = [max(e.values()) for t, e, s in estados if giros_izq and t >= min(giros_izq) and max(e.values()) < TOPE]
        comprobar(f'T03 {prog}: perdido, no acelera', all(c <= int(65535 * 40 / 100) + 1 for c in busq))

    m = Mundo(limite_ms=30000)
    lecturas = iter([(0, 1, 0)] * 50 + [(0, 0, 0)] * 100000)
    m.linea = lambda: next(lecturas)
    ejecutar(m, prog)
    giros = [t for t, e, s in duties(m) if (e[11] > 0 and e[11] < TOPE) or (e[13] > 0 and e[13] < TOPE)]
    comprobar(f'T12 {prog}: sin haber visto un lado, se rinde sin buscar y avisa', not giros and dormido(m) and avisos_finales(m) >= 10)

    m = Mundo(limite_ms=30000)
    seq = iter([(0, 1, 0)] * 50 + [(1, 1, 1)] + [(0, 1, 0)] * 50 + [(1, 1, 1)] * 3 + [(0, 1, 0)] * 100000)
    m.linea = lambda: next(seq)
    ejecutar(m, prog)
    comprobar(f'T06 {prog}: un 1 1 1 suelto no detiene; tres seguidos sí, sin aviso', dormido(m) and m.reloj.us < 8_000_000 and avisos_finales(m) < 5, f'{m.reloj.us} µs')

# ---------------------------------------------------------------- T13 lanzador
m = Mundo(limite_ms=15000, boton=lambda us: 1)
ejecutar(m, 'main.py', programa='mision12_paseo.py')
comprobar('T13 el lanzador ejecuta programa.py, que espera el botón: sin botón nada se mueve', not desperto(m) and 'LED' in m.pines)
m = Mundo(limite_ms=15000)
ejecutar(m, 'main.py', programa='mision12_paseo.py')
comprobar('T13 con el botón, el paseo avanza y termina dormido', desperto(m) and dormido(m))

# ---------------------------------------------------------------- T14 todos los programas con ton
for archivo in sorted(CODIGO.glob('mision*.py')):
    texto = archivo.read_text(encoding='utf-8')
    if 'import ton' not in texto:
        continue
    m = Mundo(limite_ms=40000)
    paso = iter(range(10 ** 9)); m.eco = lambda: 2000
    m.linea = lambda: (0, 1, 0)
    salida = ejecutar(m, archivo.name)
    bien = not salida.startswith('error') and m.pines.get(14) is not None and dormido(m)
    comprobar(f'T14 {archivo.name}: termina dormido y sin errores', bien, salida)

print(f'\n{len(fallas)} fallas' if fallas else '\nTodas las pruebas pasaron.')
sys.exit(1 if fallas else 0)
