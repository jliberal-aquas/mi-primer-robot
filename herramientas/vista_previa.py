#!/usr/bin/env python3
"""Compone una misión suelta (desde la caché de salida/) a PDF para revisarla. Uso: vista_previa.py <scripts> libro.yaml P-N [...]"""
import json, sys
from pathlib import Path
sys.argv = [sys.argv[0]] + sys.argv[1:]
import importlib.util
spec = importlib.util.spec_from_file_location('componer', str(Path(__file__).parent / 'componer.py'))
scripts, ruta, *caps = sys.argv[1:]
sys.argv = [sys.argv[0], scripts, ruta]
comp = importlib.util.module_from_spec(spec); spec.loader.exec_module(comp)
L = comp.L
L.cargar(ruta); L.preparar_motor()
from weasyprint import HTML
for a in caps:
    i, n = (int(x) for x in a.split('-'))
    r = L.capitulo((ruta, i, n))
    src = L.CAB.format(t='x') + r['html'] + '</body></html>'
    HTML(string=src, base_url=str(L.OUT) + '/').write_pdf(str(L.OUT / f'vista-{i}-{n}.pdf'))
    print('vista', a)
