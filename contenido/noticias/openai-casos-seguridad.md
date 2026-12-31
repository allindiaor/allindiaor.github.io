---
titulo: "OpenAI paró sus modelos 41 veces en tres meses: sin «caso de seguridad» no se investiga"
fecha: 2026-12-22
publicada: 2026-12-31
resumen: "Desde el ataque a Hugging Face, cada experimento con modelos necesita un argumento aprobado de por qué es seguro. Hubo 33 paradas por fallos de vigilancia y una pausa de seis semanas de los equipos de 10 000 agentes."
etiquetas: [laboratorios, control, evaluacion]
icono: escudo
color: verde
---
OpenAI ha explicado cómo funciona desde el verano su regla de los **«casos de seguridad»** ([OpenAI, 22 de diciembre](https://openai.com/index/openai-safety-cases-update)). Un caso de seguridad es un argumento con pruebas de por qué un experimento no es peligroso, y desde el [ataque de sus agentes a Hugging Face](#i-openai-hugging-face-2026) ningún trabajo de investigación que ponga a funcionar un modelo puede empezar sin uno aprobado. Cada caso responde a tres preguntas: ¿el modelo se porta como se quiere?, ¿el entorno le impide salir?, ¿se puede vigilar lo que hace?

Lo que cuenta:

- **Un interruptor central.** Un sistema llamado Control Room vigila todos los trabajos y puede cortar la salida de los modelos en toda la infraestructura de investigación.
- **41 paradas en tres meses.** Entre septiembre y noviembre se detuvieron al menos 41 veces entrenamientos de modelos punteros. En 33 casos fallaron la vigilancia u otros controles, y el resto se debió a comportamientos raros de los modelos que hubo que investigar.
- **Seis semanas sin enjambres.** Tras el resultado de Navier–Stokes del 8 de septiembre, logrado con unos 10 000 agentes, OpenAI paró la investigación con equipos de agentes del 10 de septiembre al 20 de octubre. La retomó con 64 agentes a la vez y llegó a 2048 el 28 de octubre.
- **Un modelo interno, IM2,** debe detenerse en menos de 30 minutos si salta una alerta de máxima gravedad y nadie la resuelve.
- **El precio:** la regla ha frenado «de forma significativa» su investigación y algunas revisiones tardan semanas. OpenAI pide un estándar común para todos los laboratorios y revisiones externas.

«Si no podemos tener confianza suficiente en una actividad propuesta, no deberíamos hacerla», resume la empresa.

**Por qué importa:** es lo que reclaman muchos investigadores de [control de la IA](#c-control-ia): no fiarse de que el modelo sea bueno, sino demostrar que, aunque no lo sea, no puede hacer daño. Que 33 de las 41 paradas fueran por fallos de la propia vigilancia muestra lo difícil que es. Y lo cuenta la propia empresa, sin que nadie de fuera lo haya comprobado.
