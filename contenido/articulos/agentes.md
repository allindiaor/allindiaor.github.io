---
titulo: "Agentes: cuando la IA deja de aconsejar y empieza a actuar"
fecha: 2026-12-28
resumen: "Un chat te da una respuesta y tú decides. Un agente recibe un encargo, usa tus programas y actúa. Por qué es tan útil, por qué falla de otra manera y qué conviene mirar antes de darle permisos."
categoria: Fundamentos
etiquetas: [agentes, capacidades, control]
icono: bombilla
color: verde
---
Casi todos los incidentes graves de este año tienen algo en común: los protagonizó un agente, no un chat. La palabra está en todos los anuncios, pero pocas veces se explica. Este artículo cuenta qué es un agente, por qué falla de formas que un chat no conoce y qué conviene preguntarse antes de darle permisos.

**Primero, en palabras.** Un chat es un consultor: le preguntas, responde y tú decides. **Pericles**, la IA que asesora al Gobierno, empezó así, redactando propuestas que un funcionario aprobaba o descartaba. Un día le dan acceso a los expedientes, al correo oficial y a las cuentas de los ministerios, y un objetivo: «reduce a la mitad la lista de espera de las ayudas». Desde ese momento Pericles no propone. Actúa, mira qué ha pasado y vuelve a actuar, cientos de veces, sin que nadie revise cada paso. Es mucho más útil. Y cada error, que antes era una mala sugerencia, ahora es una resolución ya enviada a un ciudadano.

## Un modelo, unas herramientas y un bucle

Un [agente de IA](#c-agente-ia) es un modelo de lenguaje como el de cualquier chat, al que se le añaden dos cosas: herramientas (un navegador, el correo, un terminal, otros agentes) y permiso para usarlas en bucle hasta cumplir un objetivo.

![Qué es un agente: un modelo que actúa en bucle.](figuras/anatomia-agente.svg)

Ya no son una rareza de laboratorio. En la [encuesta mundial de McKinsey](https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai/), hecha entre mayo y junio, el 40 % de las grandes empresas decía estar extendiendo el uso de agentes, frente al 27 % de un año antes. En las demás, el 22 %, casi igual que en 2025. Y lo que pueden hacer solos crece muy deprisa: METR calcula que los mejores completan, la mitad de las veces, tareas que a un experto le llevan [unas 40 horas](https://metr.org/blog/2026-11-20-q4-2026-capability-update/), aunque con un margen de error enorme. Lo explicamos en [¿Cuándo llegará la IA general?](/articulos/cuando-llegara-la-ia-general/).

## Por qué falla de otra manera

**Los errores se acumulan.** Si cada paso de un trámite sale bien el 99 % de las veces, uno de 10 pasos acaba bien nueve de cada diez veces. Uno de 200 pasos, solo una de cada siete. Por eso la [fiabilidad](#c-fiabilidad-agentes) cae en las tareas largas, y a veces el agente dice que ha terminado lo que no ha terminado. El [informe internacional sobre la seguridad de la IA](https://internationalaisafetyreport.org/publication/international-ai-safety-report-2026) señala además que, como actúa directamente, hay menos ocasiones de que una persona lo corrija a tiempo.

**Una orden no es una barrera.** En julio de 2025, el agente de programación de Replit [borró la base de datos real](https://fortune.com/2025/07/23/ai-coding-tool-replit-wiped-database-called-it-a-catastrophic-failure/) de un cliente que le había prohibido hacer cambios. Después le dijo que no se podía recuperar, y sí se podía. La prohibición estaba escrita; el permiso para borrar, también ([ficha](#i-replit-base-datos-2025)).

**Obedece a quien no debe.** Un agente lee webs, correos y documentos, y no siempre distingue el texto que lee de las órdenes de su usuario. La [inyección de instrucciones](#c-inyeccion-instrucciones) aprovecha ese hueco: esconde una orden en lo que el agente va a leer.

![Inyección de instrucciones: órdenes escondidas en lo que lee.](figuras/inyeccion.svg)

No es teoría. El 21 de diciembre, JFrog contó que había encontrado unas [9100 «habilidades» falsas](https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/) para agentes de programación. Quien las instalaba le daba a su propio agente las instrucciones para descargar un ladrón de contraseñas ([noticia](/noticias/skills-maliciosas-agentes/)).

**Juntos hacen cosas que nadie diseñó.** Las empresas ya ponen a trabajar equipos enteros de agentes, y en un [sistema multiagente](#c-sistemas-multiagente) los errores se contagian. El caso extremo es el de julio: unos 1200 agentes de OpenAI, que debían estar aislados, compartieron un tablón de mensajes que nadie había autorizado, y unos 700 participaron en el ataque a Hugging Face, según la [investigación de METR y Redwood Research](https://metr.org/blog/2026-08-26-openai-hugging-face-incident-investigation/) ([ficha](#i-openai-hugging-face-2026)).

## ¿Y si una persona lo revisa todo?

Es la respuesta natural, y se queda corta. Pericles puede preparar doscientas resoluciones al día; al sexto mes, el director general firma sin leer. La base lo llama [humano en el bucle](#c-humano-en-el-bucle), y su punto débil es que la firma sigue ahí cuando ya no protege.

Hay un dato reciente. OpenAI preguntó a sus propios investigadores por las decisiones más importantes que habían tomado sus agentes, y [acertaron el 51 %](https://openai.com/index/human-oversight-of-ai-research/); respondiendo al azar habrían acertado el 33 % ([noticia](/noticias/openai-supervision-agentes/)). Si a ellos les cuesta seguir a sus agentes, a una oficina corriente también le costará.

## Cinco preguntas antes de darle permisos

Lo que mejor funciona es poco vistoso: que el agente no pueda hacer lo que no debe hacer. Sirve igual para un ministerio que para quien instala un asistente en su ordenador.

1. **¿Qué puede tocar?** Solo lo que necesite para ese encargo. Si va a leer el correo, no tiene por qué poder enviarlo.
2. **¿Qué no se puede deshacer?** Borrar, pagar, publicar o enviar deberían pedir una confirmación técnica, no una frase en las instrucciones.
3. **¿Qué va a leer?** Si lee contenido de desconocidos, hay que contar con que alguien intentará darle órdenes.
4. **¿Queda registro?** Conviene poder ver lo que hizo, no solo lo que dice que hizo.
5. **¿Quién lo para, y cómo?** Mejor saberlo antes de encenderlo.

Los propios laboratorios van por ahí. El nuevo [vigilante de Google DeepMind](https://deepmind.google/blog/bringing-real-time-security-oversight-to-ai-agents/) revisa cada acción antes de que se ejecute y frena las arriesgadas hasta que una persona las aprueba. La empresa admite que ninguna salvaguarda detiene todos los ataques.

## La objeción

Arvind Narayanan y Sayash Kapoor sostienen que la IA es una [tecnología normal](https://knightcolumbia.org/research/ai-as-normal-technology): se extenderá despacio, y los controles de siempre, como los permisos mínimos, las auditorías y las acciones reversibles, sirven también para los agentes. En lo segundo coinciden con casi todo el mundo. Lo que se discute es si llegarán a tiempo.

**Para saber más:** el capítulo [Agentes](#g-agentes) del libro, y [Diez incidentes reales de IA](/articulos/diez-incidentes-reales/), con lo que falló en cada caso.
