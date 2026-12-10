#!/usr/bin/env python3
"""Compone el libro con la maqueta Head First y pone a Tón en los globos de pregunta, sin modificar la skill.
Uso: python3 herramientas/componer.py <carpeta scripts de la skill> libro.yaml [parte-capítulo …]"""
import runpy, sys
from pathlib import Path

scripts, resto = Path(sys.argv[1]).resolve(), sys.argv[2:]
sys.path.insert(0, str(scripts))
import maqueta

ton = (Path(resto[0]).resolve().parent / 'arte' / 'gemini' / 'ton-globo.png')
if ton.exists():
    maqueta.TIZA = f'<img src="{ton.as_uri()}" alt="" style="width:66pt;height:66pt"/>'
sys.argv = [str(scripts / 'libro.py')] + resto
runpy.run_path(str(scripts / 'libro.py'), run_name='__main__')
