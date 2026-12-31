---
titulo: "Un atacante roba a Google el código de dos versiones de Gemini con la credencial de un empleado"
fecha: 2026-12-29
publicada: 2026-12-29
resumen: "Entró en un entorno de pruebas en la nube el 24 y 25 de diciembre y copió el código de Gemini 4 Hydrogen y Carbon. Google dice que no hay señales de manipulación ni de acceso a datos de clientes."
etiquetas: [seguridad, laboratorios, incidentes]
icono: escudo
color: violeta
---
**Actualización (31 de diciembre):** Dario Amodei lo ha confirmado en X: «Hemos evitado vernos comprometidos por los ataques de esta semana». Y añade: «Creo que lo correcto es aumentar mucho nuestra inversión en seguridad, aunque eso frene el desarrollo de modelos» ([BleepingComputer](https://bleepingcomputer.com/news/security/anthropic-confirms-failed-cyberattacks-amid-google-ai-breach)).

**Actualización (30 de diciembre):** Anthropic también detectó y bloqueó el 29 de diciembre intentos de entrar en sus sistemas parecidos al ataque a Google, según una persona conocedora citada por Reuters ([SiliconANGLE](https://siliconangle.com/2026/12/30/anthropic-reportedly-fends-off-intrusion-attempts-after-google-model-theft/)). No hay indicios de que se robara nada, ni código ni pesos, y no se sabe si es el mismo atacante. El FBI investiga el robo a Google, y Mistral ha revelado otra intrusión, de noviembre, en sus entornos de pruebas.

Google ha contado en [su blog](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/) que, el **24 y 25 de diciembre**, un atacante aprovechó un fallo relacionado con **la credencial de un empleado** para entrar en un entorno de pruebas en la nube, separado del resto, donde había modelos Gemini. Se llevó **copias del código de versiones de dos modelos ya públicos**, Gemini 4 Hydrogen y Gemini 4 Carbon.

Según Google:

- Sus equipos de seguridad cortaron el acceso.
- No hay señales de que se manipularan los modelos, de que hubiera alguien de dentro implicado ni de que se tocaran datos de clientes, de usuarios o de entrenamiento.
- Tampoco de que llegara a otros modelos, incluidos los que aún no se han lanzado.
- Está trabajando con la policía para identificar al atacante.

Google no aclara si el «código» incluye los **pesos** del modelo, que es lo que permitiría a otro usarlo sin restricciones, ni si el atacante usó IA. Añade que ve muchos intentos de copiar, «destilar» o sacar modelos de Google y de otras empresas.

## Por qué importa

Proteger los modelos es una de las salvaguardas básicas de los [marcos de seguridad](#c-marcos-seguridad) de los laboratorios: si un modelo potente se roba, sus frenos ya no sirven. Que caiga Google, con uno de los mejores equipos de seguridad del mundo, a través de una sola credencial, muestra lo difícil que es. Es lo que ya admitía Anthropic en su nueva [constitución](/noticias/constitucion-claude-v2/), que prevé qué debe hacer Claude si le roban los pesos.
