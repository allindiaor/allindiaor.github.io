---
titulo: "Un atacante roba a Google el código de dos versiones de Gemini con la credencial de un empleado"
fecha: 2026-12-29
publicada: 2026-12-29
resumen: "Entró en un entorno de pruebas en la nube el 24 y 25 de diciembre y copió el código de Gemini 4 Hydrogen y Carbon. Google dice que no hay señales de manipulación ni de acceso a datos de clientes."
etiquetas: [seguridad, laboratorios, incidentes]
icono: escudo
color: violeta
---
Google ha contado en [su blog](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/) que, el **24 y 25 de diciembre**, un atacante aprovechó un fallo relacionado con **la credencial de un empleado** para entrar en un entorno de pruebas en la nube, separado del resto, donde había modelos Gemini. Se llevó **copias del código de versiones de dos modelos ya públicos**, Gemini 4 Hydrogen y Gemini 4 Carbon.

Según Google:

- Sus equipos de seguridad cortaron el acceso.
- No hay señales de que se manipularan los modelos, de que hubiera alguien de dentro implicado ni de que se tocaran datos de clientes, de usuarios o de entrenamiento.
- Tampoco de que llegara a otros modelos, incluidos los que aún no se han lanzado.
- Está trabajando con la policía para identificar al atacante.

Google no aclara si el «código» incluye los **pesos** del modelo, que es lo que permitiría a otro usarlo sin restricciones, ni si el atacante usó IA. Añade que ve muchos intentos de copiar, «destilar» o sacar modelos de Google y de otras empresas.

## Por qué importa

Proteger los modelos es una de las salvaguardas básicas de los [marcos de seguridad](#c-marcos-seguridad) de los laboratorios: si un modelo potente se roba, sus frenos ya no sirven. Que caiga Google, con uno de los mejores equipos de seguridad del mundo, a través de una sola credencial, muestra lo difícil que es. Es lo que ya admitía Anthropic en su nueva [constitución](/noticias/constitucion-claude-v2/), que prevé qué debe hacer Claude si le roban los pesos.
