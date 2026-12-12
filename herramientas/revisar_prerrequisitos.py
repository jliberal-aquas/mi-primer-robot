#!/usr/bin/env python3
"""Control de prerrequisitos: ningún programa ni ninguna explicación puede depender de algo que el libro todavía no enseñó.

Cómo funciona
- Cada concepto se enseña en un solo lugar, marcado en el Markdown con
      <!-- enseña: tupla | practica: Tu turno: tuplas -->
  justo después de su definición y su ejemplo. «practica» es el título de un recuadro {.ejercicio} que debe
  aparecer DESPUÉS, en la misma misión, seguido de un {.respuesta}.
- Se recorren las misiones en orden. Cada bloque de código Python (incluida la consola) se analiza con `ast`
  y se detectan los conceptos que usa. Si alguno no tiene todavía su marca de enseñanza, es un SALTO.
- Un bloque que no se puede analizar falla, salvo que su nombre de archivo diga «error» (errores a propósito).
- Además, una lista de términos técnicos (TERMINOS) no puede aparecer en la prosa de una misión anterior a su marca,
  salvo en las misiones declaradas como «mención narrativa» en ese término.
Uso: python3 herramientas/revisar_prerrequisitos.py <carpeta del libro>  → sale con 1 si hay saltos."""
import ast, re, sys, textwrap
from pathlib import Path

RAIZ = Path(sys.argv[1]) if len(sys.argv) > 1 else Path('.')

# ---------------------------------------------------------------- conceptos de Python que el robot usa
CONCEPTOS = {
    'numero': 'números enteros', 'decimal': 'números con decimales (punto)', 'aritmetica': '+ − × ÷ y paréntesis',
    'texto': 'textos entre comillas', 'llamada': 'llamar a una función con paréntesis', 'print': 'print()',
    'print_varios': 'print con varios valores separados por comas', 'concatenar': 'unir textos con +',
    'variable': 'nombre = valor', 'tipos': 'type() y tipos', 'comentario': 'comentarios con #',
    'booleano': 'True y False', 'comparacion': '== != < > <= >=', 'logicos': 'and, or, not',
    'if': 'if y bloques con sangría', 'else': 'else', 'elif': 'elif',
    'argumento_nombrado': 'argumentos con nombre: f(x=1)', 'abs': 'abs()', 'min': 'min()', 'max': 'max()', 'round': 'round()',
    'import': 'import módulo y módulo.nombre', 'from_import': 'from módulo import nombre',
    'segundos': 'time.sleep()', 'milisegundos': 'milisegundos y sleep_ms()', 'microsegundos': 'microsegundos, sleep_us() y ticks_us()',
    'objeto': 'objetos: crear con un constructor', 'metodo': 'métodos: objeto.metodo()', 'atributo': 'atributos: Modulo.NOMBRE',
    'pin_salida': 'Pin(…, Pin.OUT)', 'pin_entrada': 'Pin(…, Pin.IN) y .value()',
    'while': 'while condición', 'while_true': 'while True', 'break': 'break', 'range': 'range()', 'for': 'for … in …',
    'anidacion': 'un bloque dentro de otro', 'input': 'input()', 'conversion': 'int() y float()', 'isdigit': 'texto.isdigit()',
    'resto': 'resto %', 'division_entera': 'división entera //', 'asignacion_acumulada': 'x = x + 1',
    'def': 'definir funciones', 'return': 'return', 'valor_defecto': 'parámetros con valor por defecto',
    'constante': 'constantes en MAYÚSCULAS', 'nombre_interno': 'nombres internos con _',
    'lista': 'listas [ ]', 'indice': 'índices [0]', 'len': 'len()', 'append': '.append()', 'tupla': 'tuplas ( , )',
    'desempaquetar': 'a, b = pareja', 'funcion_valor': 'funciones guardadas como valores',
    'none': 'None', 'is': 'is', 'try_except': 'try / except', 'finally': 'try / finally', 'excepcion_nombrada': 'except ValueError',
    'ticks': 'ticks_ms() y ticks_diff()', 'estado': 'máquina de estados con una variable de estado',
    'modulo_propio': 'importar un archivo propio', 'pwm': 'PWM y duty_u16', 'time_pulse_us': 'time_pulse_us()', 'errores_python': 'leer mensajes de error', 'parametros': 'parámetros', 'alcance': 'alcance de variables',
}

FUNCIONES = {'abs': 'abs', 'min': 'min', 'max': 'max', 'round': 'round', 'range': 'range', 'input': 'input',
             'int': 'conversion', 'float': 'conversion', 'len': 'len', 'type': 'tipos', 'print': 'print'}
METODOS = {'append': 'append', 'isdigit': 'isdigit', 'sleep': 'segundos', 'sleep_ms': 'milisegundos', 'sleep_us': 'microsegundos',
           'ticks_ms': 'ticks', 'ticks_us': 'microsegundos', 'ticks_diff': 'ticks', 'duty_u16': 'pwm'}
MODULOS_DEL_LIBRO = {'ton', 'medidas', 'programa', 'seguidor'}


def conceptos_de(codigo):
    """Conjunto de conceptos que usa un programa (o None si no se puede analizar)."""
    try:
        arbol = ast.parse(textwrap.dedent(codigo))
    except SyntaxError:
        return None
    usa = set()
    if re.search(r'(^|\s)#', codigo): usa.add('comentario')
    modulos = {a.asname or a.name for n in ast.walk(arbol) if isinstance(n, ast.Import) for a in n.names} | {'time', 'machine'}
    funciones_propias = {n.name for n in ast.walk(arbol) if isinstance(n, ast.FunctionDef)}
    for n in ast.walk(arbol):
        if isinstance(n, ast.Constant):
            v = n.value
            if isinstance(v, bool): usa.add('booleano')
            elif v is None: usa.add('none')
            elif isinstance(v, int): usa.add('numero')
            elif isinstance(v, float): usa.add('decimal')
            elif isinstance(v, str): usa.add('texto')
        elif isinstance(n, ast.BinOp):
            usa.add({ast.Mod: 'resto', ast.FloorDiv: 'division_entera'}.get(type(n.op), 'aritmetica'))
            if isinstance(n.op, ast.Add) and any(isinstance(x, ast.Constant) and isinstance(x.value, str) for x in (n.left, n.right)):
                usa.add('concatenar')
        elif isinstance(n, ast.UnaryOp):
            if isinstance(n.op, ast.Not): usa.add('logicos')
        elif isinstance(n, ast.Compare):
            for op in n.ops:
                usa.add('is' if isinstance(op, (ast.Is, ast.IsNot)) else 'comparacion')
        elif isinstance(n, ast.BoolOp): usa.add('logicos')
        elif isinstance(n, ast.If):
            usa.add('if')
            if n.orelse:
                usa.add('elif' if len(n.orelse) == 1 and isinstance(n.orelse[0], ast.If) else 'else')
        elif isinstance(n, ast.While):
            usa.add('while_true' if isinstance(n.test, ast.Constant) and n.test.value is True else 'while')
        elif isinstance(n, ast.Break): usa.add('break')
        elif isinstance(n, ast.For):
            usa.add('for')
            if isinstance(n.target, ast.Tuple): usa.add('desempaquetar')
        elif isinstance(n, (ast.Assign, ast.AugAssign)):
            usa.add('variable')
            destinos = n.targets if isinstance(n, ast.Assign) else [n.target]
            if any(isinstance(d, ast.Tuple) for d in destinos): usa.add('desempaquetar')
            if isinstance(n, ast.Assign) and isinstance(n.value, ast.BinOp) and any(
                    isinstance(d, ast.Name) and isinstance(n.value.left, ast.Name) and n.value.left.id == d.id for d in destinos):
                usa.add('asignacion_acumulada')
            for d in destinos:
                if isinstance(d, ast.Name) and d.id.isupper() and len(d.id) > 1: usa.add('constante')
        elif isinstance(n, ast.FunctionDef):
            usa.add('def')
            if n.args.defaults: usa.add('valor_defecto')
            if n.name.startswith('_'): usa.add('nombre_interno')
        elif isinstance(n, ast.Return): usa.add('return')
        elif isinstance(n, ast.Import):
            usa.add('import')
            if any(a.name in MODULOS_DEL_LIBRO for a in n.names): usa.add('modulo_propio')
        elif isinstance(n, ast.ImportFrom):
            usa.add('from_import')
            if n.module in MODULOS_DEL_LIBRO: usa.add('modulo_propio')
        elif isinstance(n, ast.List): usa.add('lista')
        elif isinstance(n, ast.Tuple):
            p = getattr(n, '_padre', None)
            es_destino = (isinstance(p, ast.Assign) and n in p.targets) or (isinstance(p, ast.For) and n is p.target)
            if not es_destino: usa.add('tupla')
        elif isinstance(n, ast.Subscript): usa.add('indice')
        elif isinstance(n, ast.Try):
            if n.handlers:
                usa.add('try_except')
                if any(h.type is not None for h in n.handlers): usa.add('excepcion_nombrada')
            if n.finalbody: usa.add('finally')
        elif isinstance(n, ast.Call):
            usa.add('llamada')
            if n.keywords: usa.add('argumento_nombrado')
            f = n.func
            if isinstance(f, ast.Name):
                if f.id in FUNCIONES: usa.add(FUNCIONES[f.id])
                if f.id == 'print' and len(n.args) > 1: usa.add('print_varios')
                if f.id in ('Pin',): usa.add('objeto')
                if f.id == 'PWM': usa.update({'objeto', 'pwm'})
                if f.id == 'time_pulse_us': usa.add('time_pulse_us')
                if f.id not in FUNCIONES and f.id not in funciones_propias and f.id not in ('Pin', 'PWM', 'time_pulse_us') \
                        and f.id[0].islower() and f.id in {t.id for t in ast.walk(arbol) if isinstance(t, ast.Name) and isinstance(getattr(t, 'ctx', None), ast.Store)}:
                    usa.add('funcion_valor')       # se llama a una variable: guarda una función
            elif isinstance(f, ast.Attribute):
                if not (isinstance(f.value, ast.Name) and f.value.id in modulos):
                    usa.add('metodo')
                if f.attr in METODOS: usa.add(METODOS[f.attr])
                if f.attr == 'time_pulse_us': usa.add('time_pulse_us')
        elif isinstance(n, ast.Attribute):
            if n.attr in ('OUT', 'IN'):
                usa.add('atributo'); usa.add('pin_salida' if n.attr == 'OUT' else 'pin_entrada')
        if isinstance(n, (ast.Tuple, ast.List)):
            for e in n.elts:
                if isinstance(e, ast.Attribute) and not isinstance(getattr(e, '_padre', None), ast.Call):
                    if e.attr not in ('OUT', 'IN') and isinstance(e.value, ast.Name) and e.value.id in MODULOS_DEL_LIBRO:
                        usa.add('funcion_valor')   # (ton.avanzar, 1.0): la función se guarda sin llamarla
    if any(isinstance(n, (ast.If, ast.For, ast.While, ast.FunctionDef, ast.Try)) and
           any(isinstance(m, (ast.If, ast.For, ast.While, ast.Try)) for b in ([n.body] + ([n.orelse] if hasattr(n, 'orelse') and not
               (isinstance(n, ast.If) and len(n.orelse) == 1 and isinstance(n.orelse[0], ast.If)) else [])) for m in b)
           for n in ast.walk(arbol)):
        usa.add('anidacion')
    for n in ast.walk(arbol):
        if isinstance(n, ast.Name) and n.id == 'estado' and isinstance(n.ctx, ast.Store): usa.add('estado')
    return usa


def marcar_padres(arbol):
    for p in ast.walk(arbol):
        for h in ast.iter_child_nodes(p): h._padre = p


_parse = ast.parse
def ast_parse_con_padres(*a, **k):
    t = _parse(*a, **k); marcar_padres(t); return t
ast.parse = ast_parse_con_padres

# ---------------------------------------------------------------- términos técnicos de la prosa
# término → (expresión regular, misiones donde se permite una mención narrativa antes de la marca)
TERMINOS = {
    'tupla': (r'\btuplas?\b', set()), 'lista': (r'\blistas? de Python\b|\bcorchetes\b', set()),
    'pwm': (r'\bPWM\b', set()), 'gpio': (r'\bGPIO\b', set()), 'bit': (r'\bbits?\b', set()), 'byte': (r'\bbytes?\b', set()),
    'par': (r'\bpar de giro\b|\bmás par\b|\bpoco par\b', set()), 'consigna': (r'\bconsignas?\b', set()),
    'umbral': (r'\bumbral(?:es)?\b', set()), 'microsegundos': (r'\bmicrosegundos?\b', set()),
    'milisegundos': (r'\bmilisegundos?\b', {1, 2}), 'voltaje': (r'\bvoltaje\b|\btensión eléctrica\b', {1}),
    'corriente': (r'\bcorriente eléctrica\b', {1}), 'resistencia': (r'\bresistencia eléctrica\b|\bohmios?\b', set()),
    'nominal': (r'\bnominal(?:es)?\b', set()), 'motor_cc': (r'\bescobillas\b|\bconmutador\b', set()), 'gnd': (r'\bGND\b', set()), 'diodo': (r'\bdiodos?\b', {1}),
    'none': (r'`None`', set()), 'excepcion': (r'\bexcepci[oó]n(?:es)?\b', set()), 'estado': (r'\bmáquina de estados\b', set()),
}

MARCA = re.compile(r'<!--\s*enseña:\s*([\w ,]+?)\s*(?:\|\s*practica:\s*(.+?))?\s*-->')
BLOQUE = re.compile(r'```\{\.python filename="([^"]+)"\}\n(.*?)```', re.S)
EJERCICIO = re.compile(r'::: \{\.ejercicio title="([^"]+)"\}')
RESPUESTA = re.compile(r'::: \{\.respuesta\}')


def misiones():
    archivos = sorted(RAIZ.glob('parte*/cap/m*.md'), key=lambda p: int(re.search(r'm(\d+)', p.name).group(1)))
    return [(int(re.search(r'm(\d+)', p.name).group(1)), p) for p in archivos]


def revisar():
    enseñado, saltos, avisos = {}, [], []
    # primero, dónde se enseña cada concepto (para avisar el lugar en el mensaje)
    donde = {}
    for n, p in misiones():
        for m in MARCA.finditer(p.read_text(encoding='utf-8')):
            for c in m.group(1).replace(',', ' ').split():
                if c in donde: avisos.append(f'M{n}: «{c}» ya estaba marcado en M{donde[c]}')
                donde.setdefault(c, n)
    for c in donde:
        if c not in CONCEPTOS and c not in TERMINOS: avisos.append(f'marca desconocida: «{c}»')
    partes = {}
    for n, p in misiones():
        s = p.read_text(encoding='utf-8')
        vistos = set()
        eventos = [(m.start(), 'marca', m) for m in MARCA.finditer(s)] + [(m.start(), 'codigo', m) for m in BLOQUE.finditer(s)]
        # prosa: términos
        sin_codigo = BLOQUE.sub(lambda m: ' ' * len(m.group(0)), s)
        sin_codigo = re.sub(r'<!--.*?-->', lambda m: ' ' * len(m.group(0)), sin_codigo)
        # el objetivo anuncia lo que se va a aprender, y los títulos nombran lo que enseñan: no cuentan como uso
        sin_codigo = re.sub(r'::: \{\.objetivo.*?\n:::', lambda m: ' ' * len(m.group(0)), sin_codigo, flags=re.S)
        primer_titulo = re.search(r'(?m)^## ', sin_codigo)
        if primer_titulo:            # la entrada de la misión anuncia lo que viene
            sin_codigo = ' ' * primer_titulo.start() + sin_codigo[primer_titulo.start():]
        sin_codigo = re.sub(r'(?m)^#{1,3} .*$', lambda m: ' ' * len(m.group(0)), sin_codigo)
        for t, (rx, narrativa) in TERMINOS.items():
            for m in re.finditer(rx, sin_codigo, flags=re.I):
                eventos.append((m.start(), 'termino', (t, m)))
        for pos, tipo, m in sorted(eventos, key=lambda e: e[0]):
            if tipo == 'marca':
                for c in m.group(1).replace(',', ' ').split():
                    enseñado.setdefault(c, n)
                practica = m.group(2)
                if practica and c in CONCEPTOS:
                    resto = s[m.end():]
                    ej = [e for e in EJERCICIO.finditer(resto) if e.group(1).strip() == practica.strip()]
                    if not ej:
                        saltos.append(f'M{n}: la marca de «{m.group(1)}» pide la práctica «{practica}», que no aparece después')
                    elif not RESPUESTA.search(resto[ej[0].end():]):
                        saltos.append(f'M{n}: la práctica «{practica}» no tiene respuesta después')
                elif c in CONCEPTOS and not practica:
                    saltos.append(f'M{n}: la marca de «{m.group(1)}» no declara práctica')
            elif tipo == 'codigo':
                nombre, codigo = m.group(1), m.group(2)
                parte = re.search(r'^(.*?) · (\d+) de (\d+)', nombre)
                if parte:                   # programa en varias partes: se analiza entero al llegar a la última
                    base, k, total = parte.group(1), int(parte.group(2)), int(parte.group(3))
                    partes.setdefault(base, []).append(codigo)
                    if k < total: continue
                    if base.startswith('seguir_y_ajustar') and 'seguir_linea.py' in partes:
                        codigo = partes['seguir_linea.py'][0] + '\n'.join(partes[base])
                    else:
                        codigo = '\n'.join(partes[base])
                    nombre = base
                usa = conceptos_de(codigo)
                if usa is None:
                    if 'error' not in nombre:
                        saltos.append(f'M{n}: «{nombre}» no se puede analizar (sintaxis) y no está marcado como error a propósito')
                    continue
                for c in sorted(usa):
                    if c not in enseñado:
                        lugar = f'se enseña en M{donde[c]}' if c in donde else 'no se enseña en ningún lugar'
                        saltos.append(f'M{n}: «{nombre}» usa {CONCEPTOS.get(c, c)} [{c}] antes de enseñarlo ({lugar})')
            elif tipo == 'termino':
                t, mm = m
                if t not in enseñado and n not in TERMINOS[t][1] and t not in vistos:
                    vistos.add(t)
                    lugar = f'se enseña en M{donde[t]}' if t in donde else 'no se enseña en ningún lugar'
                    linea = s.count('\n', 0, pos) + 1
                    saltos.append(f'M{n} línea {linea}: la prosa usa «{mm.group(0)}» [{t}] antes de enseñarlo ({lugar})')
    return saltos, avisos


if __name__ == '__main__':
    saltos, avisos = revisar()
    for a in avisos: print('AVISO ', a)
    for s in saltos: print('SALTO ', s)
    print(f'\n{len(saltos)} saltos de prerrequisitos.')
    sys.exit(1 if saltos else 0)
