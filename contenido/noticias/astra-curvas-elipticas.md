---
titulo: "Una IA encuentra un nuevo ataque matemático contra el cifrado de Bitcoin, todavía inútil en la práctica"
fecha: 2026-12-17
publicada: 2026-12-19
resumen: "Un investigador de Tsinghua, con GPT-6.3 Astra, ha ideado un método nuevo contra la criptografía de curva elíptica. No rompe ninguna clave hoy, y ningún humano ha comprobado ni entendido aún toda la prueba."
etiquetas: [capacidades, ciberseguridad]
icono: escudo
color: violeta
---
El 15 de diciembre, **Kaiyi Zhang**, de la Universidad Tsinghua, publicó un método nuevo para sacar la clave privada a partir de la pública en la **criptografía de curva elíptica**, la que protegen Bitcoin y buena parte de las conexiones seguras de internet. Lo desarrolló con **GPT-6.3 Astra**, el último modelo de OpenAI, en unas diez horas de trabajo de la IA. Funciona en ordenadores normales, no cuánticos. Al día siguiente, el criptógrafo **Eike Kiltz** publicó una mejora.

Lo importante:
- **No rompe nada hoy.** Para una clave como las de Bitcoin, el método necesita unas 2¹⁵¹ operaciones, mucho más que el ataque clásico (unas 2¹²⁸). Kiltz dice que su mejora tampoco es práctica contra las curvas que se usan.
- Una parte de la prueba está comprobada en Lean, pero el propio artículo avisa: «en esta versión, ninguna parte del trabajo ha sido a la vez comprobada y entendida por un humano».
- El 5 de diciembre, OpenAI y Anthropic ya habían anunciado que sus investigadores encontraron debilidades en parte de las matemáticas del cifrado, sin peligro inmediato.

Por qué importa: es una idea nueva en un campo muy estudiado durante décadas, y la ha tenido en gran parte una IA. Que no sirva hoy no quiere decir que no vaya a mejorar: los expertos recomiendan a las empresas que vayan preparando el paso al cifrado poscuántico, pensado para resistir también a los ordenadores cuánticos y su [algoritmo de Shor](https://pingarates.github.io/conceptos/shor-grover/) (explicado en Les Pingarates).

[Automatización de la I+D](#c-automatizacion-id-ia) · [Ciberataques con IA](#c-ciberataques-ia)

Fuente: [The Neuron, con enlaces al artículo de Zhang y a la mejora de Kiltz](https://www.theneuron.ai/news/gpt-63-astra-found-a-new-way-to-attack-the-math-behind-bitcoin/)
