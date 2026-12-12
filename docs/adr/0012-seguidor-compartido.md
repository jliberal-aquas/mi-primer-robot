# Un solo módulo de seguimiento de línea para los dos programas

La QA v1.2 (V12-123, V12-125) encontró que el seguidor básico y el adaptativo tenían reglas de meta, pérdida y aviso distintas, y que la comparación entre ambos no era justa. Decidimos que la lógica de seguridad viva en `seguidor.py` (`seguir(v, elegir)`), y que los programas solo cambien la función `elegir` que decide la consigna.

## Consequences

La meta exige 3 lecturas seguidas en los dos; la pérdida busca hacia el último lado visto solo si se vio alguno (`lado = None` al empezar, y 1 1 1 no cambia el lado); los dos avisan con la luz. Las curvas suaves usan el mínimo de cada rueda medido en la Misión 14, nunca `v // 2`.
