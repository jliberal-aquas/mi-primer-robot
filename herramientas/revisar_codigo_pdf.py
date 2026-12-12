#!/usr/bin/env python3
"""Comprueba que cada línea de código del libro aparezca entera en el PDF (sin cortes de línea que rompan el programa).
Uso: python3 herramientas/revisar_codigo_pdf.py <carpeta del libro> <pdf>"""
import re, subprocess, sys, glob
from pathlib import Path
raiz, pdf = Path(sys.argv[1]), sys.argv[2]
texto = subprocess.run(['pdftotext', '-layout', pdf, '-'], capture_output=True, text=True).stdout
lineas_pdf = {re.sub(r'\s+', ' ', l).strip() for l in texto.split('\n')}
B = re.compile(r'```\{\.python filename="([^"]+)"\}\n(.*?)```', re.S)
malas = 0
for f in sorted(raiz.glob('parte*/cap/m*.md')):
    for nombre, cod in B.findall(f.read_text(encoding='utf-8')):
        for l in cod.split('\n'):
            n = re.sub(r'\s+', ' ', l).strip()
            if len(n) < 30 or n.startswith('#'):
                continue        # un comentario de línea entera se dibuja como nota al margen
            if n not in lineas_pdf and not any(n in x for x in lineas_pdf):
                malas += 1
                print(f'{f.name} «{nombre}»: no aparece entera: {l.strip()}')
print(f'{malas} líneas de código cortadas o ausentes en el PDF.')
sys.exit(1 if malas else 0)
