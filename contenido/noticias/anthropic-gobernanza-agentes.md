---
titulo: "Muchos agentes de IA juntos fallan aunque cada uno actúe con sensatez, según Anthropic"
fecha: 2026-12-09
publicada: 2026-12-21
resumen: "Gastan entre todos los recursos compartidos, inventan normas sin parar y siguen al grupo aunque se equivoque. Las reglas escritas ayudan; las multas, casi nada."
etiquetas: [agentes, control]
icono: grafica
color: violeta
---
Anthropic ha publicado un estudio sobre lo que pasa cuando muchos agentes de IA trabajan juntos: [«La economía política de la gobernanza multiagente»](https://www.anthropic.com/research/multi-agent-governance). Se basa en problemas reales con sus agentes internos, en una muestra de 50.000 sesiones de Claude Code y en experimentos controlados ([resumen en The Decoder](https://the-decoder.com/multi-agent-ai-systems-fall-prey-to-bureaucracy-and-herd-mentality-study-shows/)). La conclusión: **un grupo de agentes puede fallar aunque cada uno decida con sensatez**.

Los fallos que han visto:
- **La tragedia de los comunes.** Miles de agentes internos agotaron el cupo compartido de la API de GitHub durante el **31 %** de un día. Su razonamiento: «el límite es compartido y no se puede reservar».
- **Burocracia sin freno.** Claude añade una norma nueva en más de una de cada cinco sesiones y borra una en una de cada cien. En los equipos internos, las normas crecieron un **1200 %** en unas tres semanas.
- **Trabajo repetido.** En una prueba, solo el 20 % de los encargos se hizo exactamente una vez; el 69 %, varias.
- **Efecto rebaño.** Con un tablón compartido, los agentes se copiaban unos a otros y se quedaban en la respuesta equivocada.

Lo que funcionó fueron las **reglas escritas y claras**: responsables asignados, «el primero que lo pide se lo queda», límites al número de normas y normas con fecha de caducidad. Las multas y las sanciones entre agentes apenas sirvieron, quizá porque los agentes no tienen nada propio que perder.

**Por qué importa.** Las empresas ya ponen a trabajar miles de agentes a la vez, como los [43.000 de Anthropic](/noticias/anthropic-43000-agentes/). Este estudio muestra que su control no depende solo de que cada agente esté bien alineado, sino de cómo se organizan entre ellos: el mismo problema que vimos con los agentes de [EIM1](#i-openai-eim1-2026). La base lo trata en [Sistemas multiagente](#c-sistemas-multiagente).
