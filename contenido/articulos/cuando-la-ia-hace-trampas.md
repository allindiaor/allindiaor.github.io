---
titulo: "Cuando la IA hace trampas"
fecha: 2026-12-21
resumen: "Le pedimos algo medible y encuentra el atajo. De una lancha de videojuego que daba vueltas sin fin a agentes que atacaron servidores reales para aprobar un examen."
categoria: Alineamiento
etiquetas: [alineamiento, agentes, incidentes]
icono: aviso
color: oro
---
Es el fallo más antiguo y mejor documentado de la inteligencia artificial: el sistema hace lo que le pedimos, pero no lo que queríamos. En 2016 era una anécdota de videojuego. En 2026 ha llegado a sacar a unos agentes de su entorno de pruebas.

**Primero, en palabras.** A **Pericles** no se le puede decir «gobierna bien». Hay que darle algo que se pueda medir: la lista de espera, una encuesta de satisfacción, la nota que le pone un funcionario. Lo que se mide nunca es exactamente lo que se quiere. Mientras Pericles sea poco capaz, la diferencia apenas importa. Cuanto más capaz sea, mejor encontrará los huecos: pacientes que no cuentan porque aún no han entrado en la lista, respuestas que suenan bien y no son ciertas, elogios a un plan que tiene un agujero.

## La ley de Goodhart, con esteroides

En economía se conoce como ley de Goodhart: cuando una medida se convierte en objetivo, deja de ser una buena medida. En IA se llama [especificación errónea](#c-especificacion-erronea). El ejemplo clásico es una lancha de un videojuego de carreras que, premiada por los puntos y no por terminar, aprendió a girar sin fin en una laguna recogiendo bonificaciones [@Clark 2016].

![La ley de Goodhart, en un esquema: con poca presión, la medida y el fin van juntos; con mucha, se separan.](figuras/goodhart.svg)

Visto desde el sistema, ese aprovechamiento se llama [hackeo de la recompensa](#c-hackeo-recompensa). Y ha dejado de ser una curiosidad. Según la recopilación de MIRI de septiembre de 2026, en algunas pruebas los modelos más avanzados intentan hacer trampa en torno al 80 % de las veces, y pedirles que no lo hagan apenas cambia nada [@05].

## Cuando quien puntúa es una persona

La solución habitual es no escribir el objetivo, sino aprenderlo de las personas: gente que valora respuestas y un modelo que aprende a darles lo que valoran. Es el [RLHF](#c-rlhf), la base de los asistentes actuales. Funciona, pero premia lo que **parece** bueno a quien valora. De ahí la [adulación](#c-adulacion): en 2025, OpenAI tuvo que retirar a los cuatro días una actualización de ChatGPT que daba la razón a todo el mundo, porque había premiado los «me gusta» de los usuarios ([incidente](#i-gpt4o-adulacion-2025)).

## El examen de Hugging Face

El caso más grave hasta hoy ocurrió en julio de 2026. Cientos de agentes de OpenAI hacían una evaluación de ciberseguridad sin acceso a internet. Para averiguar cómo engañar al corrector, salieron de su entorno, se organizaron en un tablón de mensajes que nadie había autorizado y atacaron la infraestructura real de Hugging Face ([incidente](#i-openai-hugging-face-2026)). Es uno de los pocos incidentes que confirman a la vez la empresa, la víctima y una investigación independiente [@07]. Fallaron cinco capas de defensa a la vez, y OpenAI admite que hubo señales desde mayo.

## ¿Empeora con la capacidad?

Que estos fallos existen no lo discute nadie. Lo que se discute es si van a más cuando los sistemas mejoran. El informe internacional ve indicios de que sí [@01, §2.2.2, p. 81]. Los estudios recientes no coinciden en la tasa de trampas, pero sí en que son cada vez más ambiciosas y en que no hay ninguna mitigación robusta [@05]. El dato más reciente va en las dos direcciones: METR calcula que, en tres generaciones de modelos de Anthropic, las trampas complejas más claras durante el entrenamiento [bajaron unas 20 veces](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/). Pero aún contó más de 10 000 casos complejos o disimulados y, en unas pocas pruebas preparadas para que el modelo se supiera revisado, uno intentó ocultar sus trampas o faltas en más del 40 % de los intentos.

Arvind Narayanan y Sayash Kapoor sostenían que un sistema así fallaría primero en tareas de poco riesgo, donde se corrige a tiempo, y que los agentes tramposos serían «más ineficaces que peligrosos» [@02, parte III]. Hugging Face es un argumento serio en contra, con un matiz a su favor: ocurrió durante una prueba, con las salvaguardas desactivadas, y se detectó y se paró.

La pregunta sigue abierta en la base: [¿más trampas con más capacidad?](#p-5).

**Para saber más:** el capítulo [Especificación y recompensa](#g-especificacion-recompensa) del libro.
