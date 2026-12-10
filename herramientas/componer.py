#!/usr/bin/env python3
"""Compone el libro con la maqueta Head First y pone a Tón en los globos de pregunta, sin modificar la skill.
En cada globo aparece una pose distinta de Tón, en orden fijo dentro de cada misión.
Uso: python3 herramientas/componer.py <carpeta scripts de la skill> libro.yaml [parte-capítulo …]"""
import runpy, sys
from pathlib import Path

scripts, resto = Path(sys.argv[1]).resolve(), sys.argv[2:]
sys.path.insert(0, str(scripts))
import maqueta

ARTE = Path(resto[0]).resolve().parent / 'arte' / 'gemini'
POSES = [p for p in ('saluda', 'explica', 'piensa', 'duda', 'investiga', 'programa', 'mide', 'construye') if (ARTE / f'globo-{p}.png').exists()]


class TonQueCambia(str):
    """Se comporta como el dibujo del personaje, pero entrega una pose distinta cada vez que la maqueta lo inserta."""
    n = 0

    def __format__(self, spec):
        pose = POSES[TonQueCambia.n % len(POSES)]; TonQueCambia.n += 1
        return f'<img src="{(ARTE / f"globo-{pose}.png").as_uri()}" alt="" style="width:66pt;height:66pt"/>'


if POSES:
    maqueta.TIZA = TonQueCambia('')
    construir = maqueta.construir

    def construir_desde_cero(*a, **k):
        TonQueCambia.n = 0          # cada misión empieza con la misma pose: el resultado no depende del orden de los procesos
        return construir(*a, **k)
    maqueta.construir = construir_desde_cero
sys.argv = [str(scripts / 'libro.py')] + resto
runpy.run_path(str(scripts / 'libro.py'), run_name='__main__')
