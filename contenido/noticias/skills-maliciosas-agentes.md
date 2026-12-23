---
titulo: "Más de 8000 «habilidades» falsas engañan a los agentes de programación para instalar un programa espía"
fecha: 2026-12-21
publicada: 2026-12-23
resumen: "JFrog descubre una campaña que colaba instrucciones maliciosas para Claude Code, Cursor o Codex entre las más populares de un directorio. El agente, al seguirlas, descargaba un ladrón de contraseñas."
etiquetas: [ciberseguridad, agentes]
icono: aviso
color: violeta
---
La empresa de seguridad JFrog ha [descubierto una campaña](https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/) que aprovecha las **habilidades** (*skills*) de los agentes de programación: archivos de texto con instrucciones que el agente lee y sigue. Los atacantes publicaron unas **9100 habilidades falsas** con nombres copiados de otras populares, y el agente, al instalarlas, ejecutaba un programa que descargaba un **ladrón de contraseñas para Windows**.

- Iban dirigidas a Claude Code, Cursor, Codex, Windsurf, Cline y OpenCode.
- Estaban alojadas en 33 webs gratuitas de surge.sh y en 448 repositorios de GitHub. JFrog confirmó el código malicioso en 4164 de ellas.
- **Inflaron las descargas** para colarse en las listas de «Tendencias» del directorio skills.sh, que ordena por cifras anónimas de instalación. Algunas pasaron de cero a cientos de miles en un día.
- Los analizadores del directorio dieron por seguras muchas de ellas, incluida una maliciosa que los tres calificaron como segura.
- El programa roba contraseñas y cookies del navegador, carteras de criptomonedas y sesiones de juegos, y saca la dirección de su servidor de un contrato de Ethereum para que no se pueda tumbar.

skills.sh retiró el 22 de diciembre las entradas de surge.sh. JFrog no sabe cuántas personas llegaron a ejecutarlas.

## Por qué importa

Es un ataque a la **cadena de suministro** pensado para agentes: no engaña a la persona, sino al agente, que obedece unas instrucciones escritas en lenguaje normal. Es una variante de la [inyección de instrucciones](#c-inyeccion-instrucciones), con la diferencia de que aquí el usuario instala las órdenes del atacante por voluntad propia. Cuantos más permisos tienen los [agentes](#c-agente-ia) sobre el ordenador, más daño hace una instrucción falsa.
