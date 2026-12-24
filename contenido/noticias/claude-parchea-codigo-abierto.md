---
titulo: "Claude envía 85 000 avisos de fallos a proyectos de código abierto, y ya se han arreglado 21 000"
fecha: 2026-12-23
publicada: 2026-12-24
resumen: "Anthropic publica los resultados de su escáner con IA: uno de cada cuatro fallos avisados ya está corregido, y los parches de Claude se deshacen menos que los de las personas."
etiquetas: [ciberseguridad, laboratorios]
icono: escudo
color: verde
---
El equipo rojo de Anthropic ha publicado [los resultados de su escáner de código abierto](https://www.anthropic.com/research/oss-scanner-dec-2026), que usa Claude para buscar fallos de seguridad en proyectos libres y avisar a quienes los mantienen. Entre el 8 de octubre y el 15 de diciembre:

- Envió **85 077 avisos** a 594 proyectos. **21 337 ya están corregidos**, un 25 %. De los graves o críticos, se ha arreglado el 36 %.
- El arreglo tarda una mediana de 6,6 días, y 4,7 en los graves.
- El 84 % de los avisos llegaba con un parche ya revisado por Claude. Esos parches se deshicieron después en el 0,2 % de los casos, frente al 2,3 % de los escritos por las personas que mantienen esos mismos proyectos.
- Menos del 5 % de los avisos recibió quejas, casi siempre porque la gravedad que ponía Claude parecía excesiva.
- Costó unos 8,7 millones de dólares de uso, unos 79 dólares por aviso.

## Por qué importa

Es la otra cara de los [ciberataques con IA](#c-ciberataques-ia). Los mismos modelos que encuentran fallos para atacar ([GPT-6.2 Cyber](/noticias/gpt-6-2-cyber/), [Kimi](/noticias/kimi-ciber-abierto/)) pueden encontrarlos antes para defender. Pero también muestra el cuello de botella: tres de cada cuatro avisos siguen sin arreglar, porque corregir depende de personas que a menudo son voluntarias. Si los atacantes usan las mismas herramientas, esa diferencia de velocidad es la que cuenta.
