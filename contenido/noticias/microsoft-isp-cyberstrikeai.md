---
titulo: "Microsoft vincula a una herramienta de ataque con IA la intrusión en un proveedor de internet: datos de abonados en siete minutos"
fecha: 2026-12-21
publicada: 2026-12-22
resumen: "Los equipos atacados se comunicaban con una consola de CyberStrikeAI controlada por el atacante, que luego la cambió por una versión renombrada de ARTEX. Microsoft no confirma que la IA hiciera el ataque sola."
etiquetas: [ciberseguridad, infraestructuras, agentes]
icono: escudo
color: violeta
---
Microsoft ha relacionado la intrusión en un **proveedor de internet**, sin nombre ni país, con una consola de **CyberStrikeAI** controlada por el atacante ([GBHackers](https://gbhackers.com/cyberstrikeai-powered-attack/), sobre el blog de Microsoft del 21 de diciembre). CyberStrikeAI es una plataforma de ataque que conecta agentes de IA con herramientas de seguridad; fue de código abierto hasta noviembre.

Lo que vio Microsoft:
- El atacante entró por una aplicación web pública y ejecutó órdenes en un servidor.
- A los **siete minutos** ya había leído configuraciones, sacado credenciales de la base de datos y consultado **registros de abonados**.
- A los 13 minutos había dejado puertas traseras en otros tres servidores. Cuando no pudo salir directamente, usó otro servidor como relé.
- Después sustituyó la consola por **Hounded**, una versión renombrada de [ARTEX](#i-artex-2026).

Microsoft es prudente: los equipos atacados se comunicaban con esa infraestructura, pero sus datos no muestran qué acciones hizo la herramienta. Cree que la IA pudo acelerar partes del ataque, sin que eso pruebe que fuera autónomo.

**Por qué importa.** Las telecomunicaciones son infraestructura crítica, y la velocidad, minutos de la entrada a los datos de abonados, es la que describen las operadoras de EE. UU. Lo seguimos en [Ataques a infraestructuras](/infraestructuras/).
