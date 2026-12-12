#!/usr/bin/env python3
"""Actualiza la matriz de prerrequisitos v1.2 con dónde se enseña cada concepto en v1.3 y cómo se controla."""
import csv, sys
entrada, salida = sys.argv[1], sys.argv[2]
G = 'Marca <!-- enseña --> + revisar_prerrequisitos.py'
M = [  # (fragmento del concepto, enseñanza v1.3, estado, control)
('Autonomía', 'M1 «Sentir, decidir, actuar»: autonomía por capacidades; reglas no la impiden', 'CUBIERTO', 'Revisión editorial'),
('Sensor y señal', 'M1: señal como cambio que lleva información; M5: señal digital', 'CUBIERTO', 'Revisión editorial'),
('Actuador', 'M1: actuador funcional e indicadores', 'CUBIERTO', 'Revisión editorial'),
('Carga eléctrica', 'M2 «¿Qué se mueve dentro de un cable?»: carga +/−, atracción y repulsión, ejercicio', 'CUBIERTO', 'Ejercicio con respuesta'),
('Átomo', 'M2: átomo, núcleo, electrones', 'CUBIERTO', 'Ejercicio con respuesta'),
('Circuito cerrado', 'M2: circuito simple; ramas anunciadas y usadas en M10', 'CUBIERTO', G + ' (corriente)'),
('Voltaje', 'M2 «Voltaje»: energía por carga; M10: medido desde GND', 'CUBIERTO', G + ' (voltaje, gnd)'),
('Corriente', 'M2 «Corriente»', 'CUBIERTO', G + ' (corriente)'),
('Resistencia', 'M2 «Resistencia»: el resistor no fija la corriente', 'CUBIERTO', G + ' (resistencia)'),
('Energía', 'M2 (energía por carga) y M10 (mAh → Wh con ejercicio)', 'CUBIERTO', 'Ejercicio con respuesta'),
('Polaridad', 'M2 polaridad; M10 «El riel negativo» (GND)', 'CUBIERTO', G + ' (gnd)'),
('Diodo', 'M3 «Las piezas que dan energía»; LED en M5; caída del LED en M20', 'CUBIERTO', G + ' (diodo)'),
('Nominal', 'M2 «¿Por qué la placa trabaja a 3,3 V?»', 'PARCIAL', G + ' (nominal); falta práctica con etiqueta'),
('Multímetro', 'Usos supervisados en M11 (Revisión 3) y M18 (DO); sin lección propia', 'PARCIAL', 'Pendiente'),
('Bit', 'M4 «Unos y ceros: bits y bytes» con ejercicio de 4 bits', 'CUBIERTO', G + ' (bit, byte)'),
('Procesador', 'M3 (chip, RAM/flash) y M4 (lenguaje de máquina, traductor)', 'PARCIAL', 'Revisión editorial'),
('Pin', 'M3 «Los pines» (GPIO); M5 pin de salida; M11 pin de entrada con pull-up', 'CUBIERTO', G + ' (gpio, pin_salida, pin_entrada)'),
('Campo', 'M3: imanes y electroimán; «Par: la fuerza que hace girar»', 'CUBIERTO', G + ' (motor_cc, par)'),
('Fuerza', 'M3: par = fuerza × brazo con ejercicio', 'CUBIERTO', G + ' (par)'),
('Tensión inducida', 'M3: voltaje en contra y motor trabado; M14 inductancia', 'PARCIAL', 'Revisión editorial'),
('Puente H', 'M3 tabla del DRV8833; M11 y M12 estado 11 = freno', 'CUBIERTO', 'probar_ton.py T01'),
('Algoritmo', 'M4 «Un algoritmo: pasos exactos» con pseudocódigo y ejercicio', 'CUBIERTO', 'Ejercicio con respuesta'),
('Python vs', 'M4 «Lenguaje, programa y herramientas»: Python, MicroPython, Thonny', 'CUBIERTO', 'Revisión editorial'),
('Sintaxis', 'M4 «Los errores son mensajes»: SyntaxError vs NameError/TypeError', 'CUBIERTO', G + ' (errores_python)'),
('Literales', 'M4: números, decimales con punto, textos entre comillas', 'CUBIERTO', G + ' (numero, decimal, texto)'),
('Nombre', 'M4 «Variables»: asignación, reasignación, a=3 b=a a=4', 'CUBIERTO', G + ' (variable, asignacion_acumulada)'),
('Tipos', 'M4 «Cada valor tiene un tipo» (int, float, str); bool en M5', 'CUBIERTO', G + ' (tipos, booleano)'),
('Operadores', 'M4 «La consola»: + − * / y precedencia; // y % en M6', 'CUBIERTO', G + ' (aritmetica, resto, division_entera)'),
('Función y llamada', 'M4 (print, llamada, argumento) y M7 §1 (def)', 'CUBIERTO', G + ' (llamada, def)'),
('Argumentos', 'M4 (posicionales) y M5 «Argumentos con nombre»', 'CUBIERTO', G + ' (argumento_nombrado)'),
('Objeto', 'M5 «Objetos» y «Métodos»: constructor, atributo, método', 'CUBIERTO', G + ' (objeto, atributo, metodo)'),
('Importación', 'M5 «Módulos» (import / from import); M7 §15 módulo propio', 'CUBIERTO', G + ' (import, from_import, modulo_propio)'),
('Comentarios', 'M4 «Programas en archivos»', 'CUBIERTO', G + ' (comentario)'),
('Flujo secuencial', 'M4 «Programas en archivos» con figura sin ciclo', 'CUBIERTO', 'Revisión editorial'),
('Booleanos', 'M5 «Verdadero o falso»', 'CUBIERTO', G + ' (booleano, comparacion)'),
('Condición', 'M6 «Decidir: if y else» y «elif» con tabla de decisiones', 'CUBIERTO', G + ' (if, else, elif)'),
('and/or', 'M6 «Juntar preguntas» con tabla de verdad y ejercicio', 'CUBIERTO', G + ' (logicos)'),
('for', 'M6 «Repetir un número exacto de veces» con tabla de seguimiento', 'CUBIERTO', G + ' (for, range)'),
('while', 'M5 (while True) y M6 (while condición, break)', 'CUBIERTO', G + ' (while_true, while, break)'),
('Entrada/salida', 'M6 «Tú eres el sensor»: input, int, float, isdigit', 'CUBIERTO', G + ' (input, conversion, isdigit)'),
('Definir función', 'M7 §1–4: def, parámetros, return, valores por defecto', 'CUBIERTO', G + ' (def, parametros, return, valor_defecto)'),
('return vs print', 'M7 §3 y §5 (alcance)', 'CUBIERTO', G + ' (return, alcance)'),
('Lista', 'M7 §8: índices, len, append, alias', 'CUBIERTO', G + ' (lista, indice, len, append)'),
('Tupla', 'M7 §9: inmutabilidad, tupla de un elemento', 'CUBIERTO', G + ' (tupla)'),
('Desempaquetado', 'M7 §9 (desempaquetar) y §10 (funciones como valores)', 'CUBIERTO', G + ' (desempaquetar, funcion_valor)'),
('Excepción', 'M7 §12: try/except ValueError y finally', 'CUBIERTO', G + ' (try_except, excepcion_nombrada, finally)'),
('Constante', 'M7 §6', 'CUBIERTO', G + ' (constante, nombre_interno)'),
('abs/min/max', 'M7 §7 con saturación (limitar)', 'CUBIERTO', G + ' (abs, min, max, round)'),
('None', 'M7 §11: None vs 0, is', 'CUBIERTO', G + ' (none, is)'),
('Milisegundos', 'M5 «Milisegundos»; M16 «Microsegundos»', 'CUBIERTO', G + ' (milisegundos, microsegundos)'),
('ticks', 'M7 §13: ticks_ms y ticks_diff con ejercicio', 'CUBIERTO', G + ' (ticks)'),
('Estado', 'M7 §14: semáforo como máquina de estados', 'CUBIERTO', G + ' (estado)'),
('Import con efectos', 'M7 §15 (un módulo solo define); M12 lanzador de dos líneas + botón de armado', 'CUBIERTO', G + '; probar_ton.py T13'),
('Corrugación', 'M8 «El cartón tiene una dirección» + ensayo 1; flechas por pieza en el molde', 'CUBIERTO', 'Ensayos; bitácora A24 (por medir)'),
('Rigidez, resistencia', 'M8 «Tres palabras» + ensayos 2 y 3', 'CUBIERTO', 'Ensayos; bitácora A24 (por medir)'),
('Patín', 'M8 (definición) y M9 «Patín o rueda loca»', 'CUBIERTO', 'Revisión editorial'),
('Centro de gravedad', 'M9: proyección vertical, ensayo en dos ejes; repetido en M18', 'CUBIERTO', 'Ensayo en prototipo (pendiente)'),
('Fricción', 'M9: roce estático como límite y dinámico como modelo', 'CUBIERTO', 'Revisión editorial'),
('Diámetro', 'M3 «La rueda» y M13 vía', 'CUBIERTO', 'Revisión editorial'),
('Consigna', 'M12 «Consigna, fuerza y velocidad»: fórmula con |consigna|', 'CUBIERTO', G + ' (consigna)'),
('Rapidez', 'M12 «Mide su rapidez» (estimación, promedio, rango); M17 frenado y margen', 'CUBIERTO', 'Revisión editorial'),
('Freno activo', 'M12 «Frenar y soltar» y _rueda con freno de 150 ms', 'CUBIERTO', 'probar_ton.py T01'),
('Calibración', 'M14: mínimos por rueda y sentido; diagnóstico mecánico antes de calibrar', 'CUBIERTO', 'probar_ton.py T14 (arranque.py)'),
('Onda', 'M16: onda mecánica, frecuencia (Hz), amplitud', 'CUBIERTO', 'Revisión editorial'),
('Comparador', 'M18 «De cuánta luz a un sí o un no»', 'CUBIERTO', G + ' (umbral)'),
('Patrón de tres', 'M18 (geometría 15 mm, ensayo de deslizamiento) y M19 (ocho patrones)', 'CUBIERTO', 'probar_ton.py T03 T06 T12; H12 pendiente'),
('dt', 'M19: tabla de evolución de v con dt; control vs adaptación vs aprendizaje', 'CUBIERTO', 'Revisión editorial'),
]
filas = list(csv.DictReader(open(entrada, encoding='utf-8-sig')))
k = list(filas[0].keys())
with open(salida, 'w', encoding='utf-8-sig', newline='') as f:
    w = csv.writer(f)
    w.writerow(k[:3] + ['Estado v1.2', 'Enseñanza v1.3', 'Estado v1.3', 'Control'])
    sin = []
    for x in filas:
        cand = [e for e in M if e[0].lower() in x[k[1]].lower()]
        m = max(cand, key=lambda e: len(e[0])) if cand else None
        if not m: sin.append(x[k[1]]); m = ('', 'Sin mapear', 'ABIERTO', '')
        w.writerow([x[k[0]], x[k[1]], x[k[2]], x[k[4]], m[1], m[2], m[3]])
print('sin mapear:', sin)
