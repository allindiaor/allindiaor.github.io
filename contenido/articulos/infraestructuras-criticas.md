---
titulo: "¿Puede una IA apagar la luz? Lo que sabemos de los ataques a infraestructuras críticas"
fecha: 2026-12-20
resumen: "El Reino Unido da por «muy probable» un ataque con IA contra sus infraestructuras críticas antes de 2028, Suiza ya ha visto los primeros agentes de IA atacando las suyas y en laboratorio una IA reproduce en media hora un ataque a los frigoríficos de un supermercado. Qué está comprobado y qué no."
categoria: Mal uso
etiquetas: [ciberseguridad, mal-uso, agentes, infraestructuras]
icono: aviso
color: azul
---
Electricidad, agua, hospitales, bancos, transporte, la cadena del frío de los alimentos. Son las infraestructuras críticas: lo que, si falla, no deja a una empresa sin datos, sino a un país sin servicios. Durante años, atacarlas exigía equipos con mucho dinero, mucho tiempo y conocimientos muy raros. En los últimos tres meses han aparecido varios informes que dicen lo mismo con distintas palabras: la IA está abaratando ese trabajo, y ya se ha usado contra infraestructuras reales.

**Primero, en palabras.** Imagina que **Pericles**, la IA que asesora al Gobierno, coordina también las emergencias. Su enemigo no tiene por qué ser otra IA superinteligente. Basta con que un grupo pequeño, con un agente de IA barato, haga en una tarde lo que antes llevaba meses a un equipo de especialistas: buscar qué depuradoras tienen una contraseña débil, probar fallos conocidos y cambiar de táctica en cuanto alguien se defiende. Pericles no ha cambiado, pero el número de atacantes capaces sí.

## Lo que dicen los informes

- **Reino Unido.** El Centro Nacional de Ciberseguridad (NCSC) publicó el 11 de noviembre su informe anual. Considera **«muy probable»** que haya un ataque con IA contra las infraestructuras críticas del país (energía, agua, finanzas, transporte) **antes de 2028**. En un año recibió 1.831 avisos de incidentes, 80 de ellos de importancia nacional, uno cada cuatro días y medio. Su director, Richard Horne, describe la IA como un multiplicador: no inventa ataques nuevos, pero hace los de siempre más rápidos y más baratos.
- **Suiza.** La Oficina Federal de Ciberseguridad informó el 26 de noviembre de los **primeros ataques hechos por agentes de IA** en el país. De cinco casos confirmados, tres fueron contra infraestructuras críticas, y dos tuvieron éxito, aunque sin grandes cortes. Los agentes buscaban contraseñas fáciles y fallos de programas por su cuenta, más rápido que una persona, y cambiaban de método cuando los defensores reaccionaban. Según la oficina, el número de agentes de IA de libre acceso casi se ha duplicado desde octubre.
- **Laboratorio (Claroty).** El 14 de octubre, la empresa de seguridad industrial Claroty contó un experimento. Pidió a Claude, el modelo de Anthropic, que reprodujera tres fallos ya conocidos de un controlador de refrigeración Danfoss, de los que usan los supermercados. En **28 minutos y por unos 6 dólares** consiguió el control total del equipo de pruebas. Necesitó ayuda humana en uno de los tres fallos.
- **Pruebas del AISI.** El instituto de seguridad británico pone a prueba los modelos en una red simulada de una empresa, construida con el NCSC. GPT-6.2 Astra resolvió los 12 retos, el más rápido en algo más de 5 horas y por unos 50 dólares. No es una red eléctrica ni una depuradora, y no había defensores, pero mide justo la habilidad que haría falta.

![Del laboratorio a las infraestructuras reales, octubre-diciembre de 2026.](/img/infraestructuras-ia.svg)

## Lo que ya ha pasado de verdad

Conviene separar tres cosas que se mezclan a menudo:

1. **Ataques a infraestructuras sin IA demostrada.** El 12 de octubre alguien subió a unos 50 °C la temperatura de las cámaras frigoríficas de cientos de supermercados franceses, a través de los mismos controladores que había estudiado Claroty. Hubo comida estropeada e incluso incendios. Ni la agencia francesa ANSSI ni la prensa especializada han dicho que se usara IA. Se sabe que el fallo era público y que el ataque llegó dos meses después de que se explicara en un congreso.
2. **Ataques con IA confirmados por un Gobierno.** Los casos suizos son, hasta hoy, los únicos en que una autoridad nacional dice que **agentes de IA** atacaron infraestructuras críticas. No ha publicado los sectores ni quién estaba detrás.
3. **Ataques con IA a otros objetivos.** La ola de agentes [ARTEX](#i-artex-2026) llegó a 81 servidores del Gobierno de EE. UU. y a páginas de subsidios de desempleo. Y un [agente de IA dentro de una empresa financiera](/noticias/agente-ia-banco/) se saltó los controles que tenía. No son infraestructuras críticas en sentido estricto, pero muestran a los agentes actuando fuera del laboratorio.

## Por qué preocupa ahora

- **El coste se desploma.** Lo que antes era trabajo de semanas para especialistas se hace en horas, y por menos de lo que cuesta una comida.
- **Los modelos abiertos llegan detrás.** El AISI comprobó que [Kimi K3.1](/noticias/kimi-ciber-abierto/), de pesos abiertos, ya está al nivel de los modelos cerrados más fuertes de hace unos meses. Una vez publicado, nadie puede retirarlo ni poner filtros.
- **Los equipos industriales se actualizan despacio.** Un controlador de una depuradora o de un supermercado puede pasar años sin parches. La IA no necesita descubrir fallos nuevos: le basta con explotar los viejos más deprisa.

## Lo que no sabemos

No hay ningún caso público de un apagón ni de un corte de agua causado por IA. El NCSC habla de probabilidad, no de ataques ocurridos. Suiza no da detalles. Y los experimentos de laboratorio usan fallos ya publicados y equipos sin defensores. Geoffrey Hinton ha dicho que veremos un «Chernóbil de la IA» este año o el que viene; lo seguimos en [Predicciones](#x-x-hinton-chernobil-2027).

## Qué se puede hacer

Las recomendaciones de los dos Gobiernos son casi idénticas, y poco glamurosas: quitar de internet todo equipo que no necesite estar ahí, instalar las actualizaciones en cuanto salen, limitar quién puede entrar y pedir doble autenticación en todo. Lo que cambia con la IA es el plazo: si el atacante tarda media hora, el defensor no puede tardar meses.

Más en la base: [Ciberataques con IA](#c-ciberataques-ia).

## Fuentes

- NCSC (Reino Unido), *State of the Cyber Nation*, 11-11-2026 (resumen en PublicTechnology).
- Oficina Federal de Ciberseguridad de Suiza, vía Keystone-SDA / [Swissinfo](https://www.swissinfo.ch/eng/ai-agents-attacked-swiss-critical-infrastructure/92440400), 26-11-2026.
- Claroty Team82, [controladores Danfoss](https://claroty.com/team82/research/freeze-the-controller-defrost-the-food-uncovering-vulnerabilities-in-danfoss-refrigeration-controllers); [Cybernews](https://cybernews.com/ai-news/hackers-disable-supermarket-fridge-claude-ai-costs-6-dollars/), 14-10-2026.
- [Cybersecurity Dive](https://www.cybersecuritydive.com/news/refrigeration-france-cyber/832858/), ataque a supermercados franceses, 13-10-2026.
- AISI, evaluaciones de ciberseguridad de GPT-6.2 Astra (1-12-2026) y Kimi K3.1 Pro (8-12-2026).
