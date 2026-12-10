# Solo pilas AA (3 alcalinas o 4 recargables) y cero soldadura

El libro lo siguen niños sin supervisión experta. El robot se alimenta con pilas AA en portapilas y todo se conecta con protoboard y cables con punta. Quedan fuera las baterías de litio y el cautín, aunque darían un robot más compacto y potente.

La regla de pilas es "3 alcalinas o 4 recargables NiMH, nunca 4 alcalinas": la entrada VSYS de la Pico admite 5,5 V como máximo y cuatro alcalinas nuevas dan 6 V. Entre las pilas y VSYS va un diodo Schottky enchufado en la protoboard, que es el método oficial para convivir con el cable USB.

## Consequences

Las piezas deben conseguirse con pines y cables ya puestos; la lista de piezas lo muestra con figura. El controlador de motores debe funcionar con 4,5–4,8 V, lo que descarta el L298N. La variante de 3 alcalinas es una deducción del ejemplo de la hoja de datos de la Pico 2 y hay que probarla en el prototipo.
