"""Sube cada marca <!-- enseña --> justo debajo del título de su sección (la sección completa es la enseñanza)."""
import re, sys
for f in sys.argv[1:]:
    lineas = open(f, encoding='utf-8').read().split('\n')
    salida, pendientes = [], []
    i = 0
    marcas = [(k, l) for k, l in enumerate(lineas) if l.strip().startswith('<!-- enseña:')]
    mover = {}
    for k, l in marcas:
        h = max([j for j in range(k) if re.match(r'## ', lineas[j])], default=None)
        if h is not None: mover.setdefault(h, []).append(l)
    for k, l in enumerate(lineas):
        if l.strip().startswith('<!-- enseña:'):
            if salida and salida[-1] == '' and k + 1 < len(lineas) and lineas[k + 1] == '': continue
            continue
        salida.append(l)
        if k in mover:
            salida += [''] + mover[k]
    open(f, 'w', encoding='utf-8').write('\n'.join(salida))
