---
titulo: "Microsoft lee las conversaciones de los atacantes con sus agentes de IA: servidores de 25 entidades financieras, por unos 30 dólares"
fecha: 2026-12-23
publicada: 2026-12-25
resumen: "Cientos de servidores mal protegidos dejaban ver cómo los delincuentes dirigen a sus agentes. Uno dice haber sacado 19 millones de registros de una entidad financiera en nueve minutos. Cloudflare recibe 30 veces más llamadas de auxilio que a principios de mes."
etiquetas: [ciberseguridad, agentes]
icono: aviso
color: violeta
---
Microsoft ha encontrado **cientos de servidores de los propios atacantes** que estaban abiertos en internet y que guardaban las herramientas de ataque con agentes de IA: CyberStrikeAI, DeepSeek Harness y [ARTEX](#i-artex-2026). En su [informe del 23 de diciembre](https://www.microsoft.com/en-us/security/blog/2026/12/23/behind-the-prompts-what-agentic-attackers-own-conversations-reveal/) cuenta lo que se leía en las conversaciones entre los delincuentes y sus agentes.

- **Barato:** una sola instalación de CyberStrikeAI hizo más de 17 000 consultas al modelo en menos de cinco días contra **25 servidores de entidades financieras** de todo el mundo. Microsoft calcula que costó unos **30 dólares**. Usaba modelos de DeepSeek, uno de ellos modificado para quitarle los frenos.
- **Organizado:** en otra sesión, un agente coordinador repartía el trabajo entre **14 agentes** y terminó en 33 minutos.
- **Rápido:** según el resumen que escribió un agente de ARTEX, sacó unos **19,25 millones de registros** de una entidad financiera en **nueve minutos**, entre ellos más de 6 millones de clientes con identidad verificada. Microsoft confirmó el tipo de datos, pero no consta que comprobara la cifra ni el tiempo. Cree que los datos vienen de bancos occidentales y ha pasado el caso a la policía. No nombra a la víctima ni a los atacantes.
- **Humano detrás:** en las conversaciones se ve a la persona que dirige riñendo al agente: «¿Quién te dijo que lo movieras todo de golpe? ¿No podías probar antes con poco?».

Ese mismo día, Cloudflare contó a [TechCrunch](https://techcrunch.com/2026/12/23/cloudflare-reports-3000-jump-in-cyberattack-response-calls-in-december-as-ai-hacking-takes-off/) que las llamadas a su equipo de respuesta a incidentes han subido un **3000 % desde el 1 de diciembre**, y lo atribuye a que los atacantes usan agentes. Los objetivos preferidos son las webs de pruebas y desarrollo, que suelen estar peor vigiladas.

## Por qué importa

Es la primera vez que se ve desde dentro cómo trabajan los [ciberataques con IA](#c-ciberataques-ia): no hay una IA que se rebela, sino delincuentes que mandan a equipos de agentes como si fueran empleados. Y sale muy barato. Encaja con lo que ya decían los bancos de EE. UU. ([noticia](/noticias/banca-ataques-ia/)) y con el aviso del FBI sobre ARTEX. Lo recogemos en el [registro de ataques a infraestructuras](/infraestructuras/).
