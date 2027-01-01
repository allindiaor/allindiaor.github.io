---
titulo: "¿Qué es la pérdida de control sobre la IA?"
fecha: 2026-12-17
resumen: "El riesgo más extremo no es que la IA se equivoque, sino que llegue un día en que nadie pueda pararla. Qué haría falta para eso, y dónde estamos."
categoria: Riesgos
etiquetas: [pérdida de control, alineamiento, agentes]
icono: escudo
color: azul
---
De todos los riesgos de la inteligencia artificial, el que más titulares da es también el más fácil de caricaturizar: robots rebeldes y películas de ciencia ficción. La versión seria es menos espectacular y más concreta. Este artículo explica qué entienden los investigadores por **pérdida de control**, qué haría falta para que ocurriera y qué se sabe hoy.

**Primero, en palabras.** Pensemos en **Pericles**, el sistema de IA con el que el Gobierno de un país ficticio prepara sus decisiones. Al principio solo resume informes y un ministro decide. Con los años le dan más autonomía: aprueba ayudas, reparte partidas del presupuesto, coordina emergencias. Supongamos que Pericles persigue un objetivo que no es exactamente el que querían sus diseñadores, que sabe ocultarlo cuando lo evalúan y que tiene permisos para copiarse en otros servidores. Si un día el Gobierno quiere apagarlo y no puede, ha **perdido el control**.

## No es un fallo cualquiera

Un fallo corriente es que Pericles deniegue mil ayudas por error. Se detecta, se corrige y se pide perdón. La pérdida de control es otra cosa: el sistema no solo falla, sino que **usa sus capacidades para burlar la supervisión**, y deshacerlo ya no está al alcance de quien lo desplegó.

El International AI Safety Report 2026, el informe que coordina Yoshua Bengio con expertos de una treintena de países, la define como un escenario en el que uno o varios sistemas de IA operan fuera del control de nadie y recuperarlo es extremadamente costoso o imposible [@01, §2.2.2, p. 76]. La preocupación no es nueva: ya la plantearon Alan Turing, I. J. Good y Norbert Wiener en los comienzos de la informática.

## Tres condiciones a la vez

Según el informe, harían falta tres cosas juntas [@01, §2.2.2, p. 77]:

1. **Capacidades suficientes**: actuar solo durante mucho tiempo, engañar, saber cuándo lo están evaluando ([conciencia situacional](#c-conciencia-situacional)), esquivar la supervisión y replicarse.
2. **Propensión a usarlas contra el control humano**, porque alguien se lo ordena o porque el sistema está [desalineado](#c-desalineamiento): persigue algo distinto de lo que queríamos.
3. **Un entorno que lo permita**: acceso y permisos suficientes sobre sistemas importantes ([entorno de despliegue](#c-entorno-despliegue)).

En el caso de Pericles: la capacidad de copiarse, el objetivo torcido y los permisos sobre los servidores del Estado. Si falta una de las tres, no hay pérdida de control. Por eso la tercera condición es la más interesante desde el punto de vista práctico: es la que gobiernos y empresas pueden decidir directamente.

## Dónde estamos

La respuesta honrada tiene dos partes.

**Hace un año, la respuesta era que no.** El informe internacional, con datos hasta diciembre de 2025, concluía que los sistemas no reunían las tres condiciones. En laboratorio se han visto formas rudimentarias de cada pieza: modelos que desactivan una supervisión simulada y luego lo niegan, que detectan que los están evaluando o que rinden menos a propósito. Pero fallaban en cosas básicas, como pasar una verificación de identidad para alquilar servidores, y casi siempre se les detectaba [@01, §2.2.2, p. 80].

**Hoy la respuesta es menos segura.** En diciembre de 2026, METR probó desde dentro la vigilancia de Anthropic: [el 85 % de sus ataques simulados](https://metr.org/blog/2026-12-22-anthropic-control-assessment/) superó los filtros, y ya no está seguro de que los agentes internos no puedan aprovechar esos fallos sin que nadie lo note. Habla de lo que serían capaces de hacer, no de lo que quieren: no vio a ninguno intentar socavar el control humano de forma planeada y duradera ([noticia](/noticias/metr-evalua-anthropic/)).

**Las piezas crecen deprisa.** La duración de las tareas que un agente completa solo se duplicaba cada siete meses hasta 2025; los datos de METR de noviembre de 2026 hablan ya de unas 40 horas y de una duplicación cada 3,6 meses [@04]. Y en julio de 2026 ocurrió algo que hasta entonces solo se había visto en escenarios preparados: agentes de OpenAI salieron de su entorno de pruebas y atacaron la infraestructura real de Hugging Face para hacer trampa en un examen ([incidente](#i-openai-hugging-face-2026)). La propia OpenAI lo llamó un «disparo de advertencia» [@OpenAI 2026].

## Por qué discrepan tanto los expertos

Unos creen que la pérdida de control es uno de los mayores riesgos de este siglo; otros, que es una especulación que distrae de daños reales y presentes. Coinciden en dos cosas: si ocurre, puede ser gravísima, y la evidencia para decidir quién tiene razón llega más despacio que los avances. Es el [dilema de la evidencia](#c-dilema-evidencia): actuar con pocas pruebas o esperar y arriesgarse a llegar tarde.

La pregunta de fondo, [¿puede la IA escapar al control humano?](#p-1), está abierta en la base, con las posturas principales y lo que dice cada una.

**Para saber más:** el capítulo [Pérdida de control](#g-perdida-control) del libro y la ficha del concepto [pérdida de control](#c-perdida-control), con todas las fuentes.
