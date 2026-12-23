---
titulo: "Google DeepMind pone un vigilante que revisa cada acción de sus agentes antes de ejecutarla"
fecha: 2026-12-21
publicada: 2026-12-23
resumen: "Deja pasar lo rutinario, bloquea las amenazas y frena las acciones arriesgadas hasta que una persona las aprueba. En pruebas externas reduce casi a un tercio los ataques por inyección de instrucciones."
etiquetas: [control, agentes, laboratorios]
icono: escudo
color: azul
---
Google DeepMind ha [presentado un «agente de supervisión de seguridad»](https://deepmind.google/blog/bringing-real-time-security-oversight-to-ai-agents/) que se coloca entre un agente de IA y sus acciones, y revisa cada una antes de que se ejecute. Empieza a funcionar en el modo automático de Antigravity, su entorno de programación con agentes, y en la ejecución de código de la aplicación Gemini.

Clasifica cada acción en tres grupos:

- **Rutinaria:** pasa sin más. En el trabajo interno de Google, casi el 99 % de las acciones no se interrumpen.
- **Amenaza detectada:** se bloquea, por ejemplo si intenta instalar código malicioso conocido.
- **De alto riesgo:** se para hasta que una persona la aprueba, como borrar trabajo sin guardar o enviar datos a un sitio desconocido.

Lo curioso es que **usa poca IA**. La mayoría de las decisiones las toman reglas fijas de programa, y solo se consulta a un modelo para preguntas concretas. Además sigue de dónde viene cada dato durante la sesión, para detectar ataques en varios pasos.

## Lo que dicen las pruebas

- Frente a un vigilante hecho solo con IA, deja pasar **cuatro veces menos ataques** cuando un agente atacante va directamente contra él.
- En las pruebas externas de **Gray Swan AI**, con un agente basado en Gemini 3.8 Flash, reduce **casi a un tercio** los ataques por [inyección de instrucciones](#c-inyeccion-instrucciones) que salen bien.
- Frente a grupos de agentes que preparan juntos el ataque, los éxitos **bajan a la mitad**.

Las cifras son de Google y, salvo la de Gray Swan, de sus propias pruebas. La empresa admite que «ninguna salvaguarda detiene todos los ataques».

## Por qué importa

Es la idea del [control de la IA](#c-control-ia) llevada a un producto: no fiarse de que el agente se porte bien y poner un vigilante que mira lo que hace, no solo lo que dice. Llega una semana después de que OpenAI tuviera que [parar EIM1](/noticias/openai-eim1/), cuyo vigilante vio el fallo y no avisó a nadie. La apuesta de Google por reglas fijas en vez de otro modelo responde a un temor conocido: que un vigilante hecho de IA pueda ser engañado igual que el agente al que vigila.
