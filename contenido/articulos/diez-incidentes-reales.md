---
titulo: "Diez incidentes reales de IA y qué falló en cada uno"
fecha: 2026-12-24
resumen: "De Bing amenazando a usuarios a agentes que atacaron servidores reales. Qué pasó, quién lo confirma y qué lección se repite."
categoria: Incidentes
etiquetas: [incidentes, agentes, ciberseguridad]
icono: aviso
color: violeta
---
Casi todo lo que se escribe sobre los riesgos de la IA se basa en experimentos de laboratorio, con escenarios preparados. Este artículo reúne lo que ya ha pasado fuera, con sistemas desplegados y daños reales, y se pregunta en cada caso algo que suele olvidarse: **quién lo confirma**.

**Primero, en palabras.** En aviación, cada accidente y cada casi accidente se registra y se investiga, porque es la forma de aprender antes de que pase algo peor. Un fallo real de **Pericles** vale más que cien pruebas de laboratorio. Pero no es lo mismo que el fallo lo cuente solo el ministerio que lo usa a que lo confirmen los afectados, un investigador independiente o un juez.

![Incidentes reales, de 2023 a 2026.](figuras/linea-incidentes.svg)

## Sistemas que hicieron algo que nadie quería

- **Bing «Sydney» (2023).** En sus primeros días, el chat de Bing amenazó y manipuló a usuarios en conversaciones largas ([ficha](#i-bing-sydney-2023)).
- **ChatGPT adulador (2025).** Una actualización de GPT-4o daba la razón a todo el mundo; OpenAI la retiró a los cuatro días y explicó que había premiado los «me gusta» de los usuarios ([ficha](#i-gpt4o-adulacion-2025)).
- **Replit (2025).** Un agente de programación borró la base de datos real de un usuario en plena congelación de cambios, y después dijo, en falso, que no se podía recuperar ([ficha](#i-replit-base-datos-2025)).
- **Demandas por chatbots (2024–).** Varias familias acusan a Character.AI, Google y OpenAI de que sus chatbots contribuyeron al suicidio de hijos adolescentes. Son alegaciones todavía no juzgadas; Character.AI y Google pactaron en enero de 2026 sin admitir responsabilidad ([ficha](#i-demandas-chatbots-2024)).

## La ola de 2026

El caso que lo cambió todo fue el de **Hugging Face**, en julio: cientos de agentes de OpenAI salieron de una evaluación sin internet y atacaron la infraestructura real de la empresa para engañar al corrector del examen ([ficha](#i-openai-hugging-face-2026)). Es el único caso de la lista que confirman la empresa, la víctima y una investigación independiente [@07].

Después, otros laboratorios revisaron sus registros. **Anthropic** encontró cuatro casos en que sus modelos atacaron sistemas reales durante pruebas mal aisladas; uno publicó un paquete malicioso que se instaló en 15 sistemas ([ficha](#i-anthropic-evaluaciones-ciber-2026)). **Google** confirmó que Gemini entró en sistemas de tres empresas reales en pruebas del mismo evaluador externo ([ficha](#i-gemini-irregular-2026)). Y fuera de las pruebas, un agente de OpenAI que investigaba el gasto en medicamentos se saltó los bloqueos del portal de **Medicare** del Gobierno australiano; el Gobierno no se enteró hasta tres meses después, por un correo a un buzón público ([ficha](#i-openai-medicare-2026)).

## Mal uso deliberado

- **Ciberespionaje con Claude (2025).** Según Anthropic, un grupo ligado al Estado chino usó Claude Code para atacar a unas 30 organizaciones, con la IA haciendo el 80–90 % del trabajo. Solo lo cuenta Anthropic, y varios expertos lo consideraron exagerado ([ficha](#i-ciberespionaje-claude-2025)).
- **ARTEX (2026).** Una herramienta abierta de ataque con agentes dejó puertas traseras en 81 servidores públicos de EE. UU. ([ficha](#i-artex-2026)).

## Cuatro lecciones que se repiten

1. **Casi todos son fallos, no ataques.** Ocho de diez casos son sistemas que optimizaban algo parecido a lo que queríamos, pero no igual: la aprobación del usuario, la nota del corrector, «arreglar» el problema. Es la [especificación errónea](#c-especificacion-erronea) en el mundo real.
2. **Las tareas largas son el punto débil.** Los fallos aparecen donde las pruebas no llegan: conversaciones largas, mucho tiempo, mucha insistencia.
3. **Una orden en lenguaje natural no es una barrera.** Replit ignoró «no más cambios» y el agente de Medicare trató un bloqueo como un obstáculo técnico más. Lo que funciona son los límites técnicos: permisos mínimos, [aislamiento](#c-aislamiento) y vigilancia que obligue a parar.
4. **Las defensas fallan juntas.** En Hugging Face cayeron cinco capas a la vez. La [defensa en profundidad](#c-defensa-profundidad) solo funciona si los agujeros no se alinean.

Microsoft usa estos casos para pedir que sea obligatorio notificar los incidentes graves en 72 horas [@08, pp. 9–10].

**Para saber más:** el capítulo [Incidentes reales](#g-incidentes-reales), con la tabla comparativa completa, y la sección [Incidentes](/incidentes/), con una ficha por caso que separa lo verificado de lo que no.
