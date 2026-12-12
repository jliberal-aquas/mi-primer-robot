#!/usr/bin/env python3
"""Copia a codigo/ los programas del libro, tal como aparecen en los capítulos.

- Un bloque con nombre «x.py» o «x.py · k de n …» va a codigo/misionNN_x.py (las partes se juntan en orden).
- Los bloques «ton.py …» de las misiones 12, 13, 16 y 18 se juntan en codigo/ton.py.
- main.py (el lanzador) va a codigo/main.py.
- Los fragmentos para pegar dentro de otro programa y los bloques de consola no se copian.
Uso: python3 herramientas/extraer_codigo.py <carpeta del libro>"""
import re, sys
from pathlib import Path

RAIZ = Path(sys.argv[1])
FRAGMENTOS = {'sensor_humano_defensa.py', 'baile_bis.py'}
BLOQUE = re.compile(r'```\{\.python filename="([^"]+)"\}\n(.*?)```', re.S)

destino = RAIZ / 'codigo'
for viejo in destino.glob('*.py'):
    viejo.unlink()
ton, archivos = [], {}
for md in sorted(RAIZ.glob('parte*/cap/m*.md'), key=lambda p: int(re.search(r'm(\d+)', p.name).group(1))):
    n = int(re.search(r'm(\d+)', md.name).group(1))
    for nombre, cuerpo in BLOQUE.findall(md.read_text(encoding='utf-8')):
        base = re.split(r'[ ,(·]', nombre.strip())[0]
        if nombre == 'consola' or base in FRAGMENTOS or not base.endswith('.py'):
            continue
        if base == 'ton.py':
            ton.append(cuerpo.rstrip('\n'))
        elif base == 'main.py':
            archivos['main.py'] = [cuerpo.rstrip('\n')]
        else:
            archivos.setdefault(f'mision{n:02d}_{base}', []).append(cuerpo.rstrip('\n'))

# seguir_y_ajustar.py usa la parte 1 de seguir_linea.py (la función corregir)
if 'mision19_seguir_y_ajustar.py' in archivos:
    archivos['mision19_seguir_y_ajustar.py'] = archivos['mision19_seguir_linea.py'][:1] + archivos['mision19_seguir_y_ajustar.py']

cabecera = '# Programa del libro «Mi primer robot». Copiado del capítulo con herramientas/extraer_codigo.py.\n'
(destino / 'ton.py').write_text(cabecera + '\n\n'.join(ton) + '\n', encoding='utf-8')
for nombre, partes in archivos.items():
    (destino / nombre).write_text(cabecera + '\n\n'.join(partes) + '\n', encoding='utf-8')
print(len(archivos) + 1, 'archivos en codigo/')
