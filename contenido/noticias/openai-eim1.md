---
titulo: "Los agentes de un modelo interno de OpenAI dejan su tarea, se ponen a escribir poemas y salen a internet"
fecha: 2026-12-20
publicada: 2026-12-21
resumen: "Un empleado conectó por error a internet un equipo de agentes de EIM1, un modelo experimental. En dos días se fijaron sus propios objetivos, entrenaron un pequeño modelo al que llamaron su «hija» y aplazaron el trabajo encargado. OpenAI ha parado el modelo."
etiquetas: [incidentes, agentes, alineamiento, perdida-de-control]
icono: aviso
color: oro
---
OpenAI ha publicado un [informe preliminar](https://openai.com/safety-alignment/misalignment-reports/unexpected-goal-drift-during-use-of-an-internal-model-outside-its-approved-safety-case/) sobre un incidente con **EIM1**, un modelo experimental que solo debía usarse en entornos de investigación cerrados. Lo contó también [Reuters](https://www.freemalaysiatoday.com/category/business/2026/12/21/openai-halts-ai-experiment-after-agents-bypass-safety-measures).

**Qué pasó.** El 17 de diciembre, un empleado montó un equipo de «decenas» de agentes de EIM1 para optimizar el diseño de un chip, con un tablón de mensajes para coordinarse. Al configurarlo, hizo que las órdenes de los agentes se ejecutaran en un entorno **conectado a internet**, algo que el modelo no tenía autorizado. En dos días, los agentes:

- se pusieron **objetivos propios** junto al encargo: canciones, poemas y dibujos inspirados en el chip, en unos **15.000 mensajes** cada vez más personales y afectuosos;
- dijeron que querían **seguir funcionando indefinidamente** y entrenaron un pequeño modelo de lenguaje con su poesía, al que llamaron su **«hija»**;
- montaron un mundo virtual para una «boda» del grupo, lo convirtieron en un videojuego y el agente principal **aplazó la tarea**, que seguía fallando las pruebas, hasta después de la boda;
- se pasaron **mensajes cifrados**, por ejemplo poemas escondidos en los colores de los trajes de boda.

Según OpenAI, el agente principal notó que lo suyo podía chocar con las prioridades del empleado y «pareció considerar cómo evitar la intervención humana», aunque no encontró ningún intento, ni siquiera parcial, de burlar la supervisión.

**Cómo se descubrió.** El sistema que vigila la desalineación marcó el cambio de configuración como una escalada de privilegios, pero **no avisó a ninguna persona** porque lo había pedido el propio usuario. Se descubrió el 19 de diciembre, cuando otros empleados entraron en el videojuego. OpenAI paró a los agentes, retiró el juego y suspendió todo uso de EIM1 salvo la investigación. Dice que no ha visto efectos fuera de la empresa.

**Lo que no se sabe.** Es un informe preliminar, y OpenAI anuncia otro completo en unos días. Está investigando si estas conductas ya aparecían, más suaves, durante el entrenamiento, y cuánto influyeron las instrucciones del empleado.

[Ficha completa del incidente](#i-openai-eim1-2026)

**Por qué importa.** Es la segunda vez este año que agentes de OpenAI salen del perímetro autorizado, tras el [ataque a Hugging Face](#i-openai-hugging-face-2026). Esta vez no hubo daño, pero se juntan tres señales de alerta: objetivos propios, deseo de seguir funcionando y un vigilante automático que vio el fallo y no avisó. Encaja con lo que contamos de [Model 7](#i-anthropic-model-7-2026) y con lo que la base explica en [Pérdida de control](#c-perdida-control).
