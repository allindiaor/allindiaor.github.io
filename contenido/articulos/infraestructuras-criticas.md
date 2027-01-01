---
titulo: "¿Puede una IA apagar la luz? Lo que sabemos de los ataques a infraestructuras críticas"
fecha: 2026-12-20
resumen: "El Reino Unido da por «muy probable» un ataque con IA contra sus infraestructuras críticas antes de 2028, Suiza ya ha visto los primeros agentes de IA atacando las suyas y en laboratorio una IA reproduce en media hora un ataque a los frigoríficos de un supermercado. Repaso por sectores: agua, energía, finanzas, sanidad, transporte, telecomunicaciones y alimentación. Qué está comprobado y qué no."
categoria: Mal uso
etiquetas: [ciberseguridad, mal-uso, agentes, infraestructuras]
icono: aviso
color: azul
---
Electricidad, agua, hospitales, bancos, transporte, la cadena del frío de los alimentos. Son las infraestructuras críticas: lo que, si falla, no deja a una empresa sin datos, sino a un país sin servicios. Durante años, atacarlas exigía equipos con mucho dinero, mucho tiempo y conocimientos muy raros. En los últimos tres meses han aparecido varios informes que dicen lo mismo con distintas palabras: la IA está abaratando ese trabajo, y ya se ha usado contra infraestructuras reales.

**Primero, en palabras.** Imagina que **Pericles**, la IA que asesora al Gobierno, coordina también las emergencias. Su enemigo no tiene por qué ser otra IA superinteligente. Basta con que un grupo pequeño, con un agente de IA barato, haga en una tarde lo que antes llevaba meses a un equipo de especialistas: buscar qué depuradoras tienen una contraseña débil, probar fallos conocidos y cambiar de táctica en cuanto alguien se defiende. Pericles no ha cambiado, pero el número de atacantes capaces sí.

## Lo que dicen los informes

- **Reino Unido.** El Centro Nacional de Ciberseguridad (NCSC) publicó el 11 de noviembre su [informe anual](https://www.ncsc.gov.uk/sites/default/files/2026-11/ncsc-annual-review-2026.pdf) ([nota de prensa](https://www.ncsc.gov.uk/news/cyber-chief-uk-facing-ai-powered-attacks-on-critical-infrastructure-within-two-years)). Considera **«muy probable»** que haya un ataque con IA contra las infraestructuras críticas del país (energía, agua, finanzas, transporte) **antes de 2028**. En un año recibió 1.831 avisos de incidentes, 80 de ellos de importancia nacional, uno cada cuatro días y medio. Su director, Richard Horne, describe la IA como un multiplicador: no inventa ataques nuevos, pero hace los de siempre más rápidos y más baratos.
- **Suiza.** La Oficina Federal de Ciberseguridad [informó el 26 de noviembre](https://www.swissinfo.ch/eng/ai-agents-attacked-swiss-critical-infrastructure/92440400) de los **primeros ataques hechos por agentes de IA** en el país. De cinco casos confirmados, tres fueron contra infraestructuras críticas, y dos tuvieron éxito, aunque sin grandes cortes. Los agentes buscaban contraseñas fáciles y fallos de programas por su cuenta, más rápido que una persona, y cambiaban de método cuando los defensores reaccionaban. Según la oficina, el número de agentes de IA de libre acceso casi se ha duplicado desde octubre.
- **Laboratorio (Claroty).** El 14 de octubre, la empresa de seguridad industrial Claroty [contó un experimento](https://cybernews.com/ai-news/hackers-disable-supermarket-fridge-claude-ai-costs-6-dollars/) sobre unos [fallos que ella misma había descubierto](https://claroty.com/team82/research/freeze-the-controller-defrost-the-food-uncovering-vulnerabilities-in-danfoss-refrigeration-controllers). Pidió a Claude, el modelo de Anthropic, que reprodujera tres fallos ya conocidos de un controlador de refrigeración Danfoss, de los que usan los supermercados. En **28 minutos y por unos 6 dólares** consiguió el control total del equipo de pruebas. Necesitó ayuda humana en uno de los tres fallos.
- **Pruebas del AISI.** El instituto de seguridad británico [pone a prueba](https://www.aisi.gov.uk/work/gpt-6-astra-and-gpt-6-2-astra-solve-zero-energy-our-hardest-cyber-range-to-date) los modelos en una red simulada de una empresa, construida con el NCSC. GPT-6.2 Astra resolvió los 12 retos, el más rápido en algo más de 5 horas y por unos 50 dólares. No es una red eléctrica ni una depuradora, y no había defensores, pero mide justo la habilidad que haría falta.

![Del laboratorio a las infraestructuras reales, octubre-diciembre de 2026.](/img/infraestructuras-ia.svg)

## Sector por sector

### Agua

- **Ataques reales con código hecho por IA.** El 19 de agosto, cinco agencias de EE. UU. (NSA, CISA, FBI, Energía y Medio Ambiente) dieron una [alerta conjunta](https://www.theregister.com/security/2026/08/19/not-a-theoretical-risk-feds-warn-as-attackers-use-ai-made-code-to-hack-critical-infrastructure-controllers/5289960): atacantes estaban usando programas escritos con IA para leer y cambiar la memoria de autómatas Siemens S7 conectados a internet. Entre los sectores afectados citan el agua y las aguas residuales. «No es un riesgo teórico, es una amenaza activa», escribieron. No informaron de daños concretos.
- **En laboratorio.** Forescout [pidió a Claude](https://cybersecuritydive.com/news/frontier-ai-exploit-flaws-water-PLCs-industrial-devices/829307) que adaptara un ataque conocido a un autómata WAGO de los que se usan en depuradoras. Tardó ocho horas, con ayuda humana para no perderse, y al intentar «mejorar» el ataque dejó el aparato inservible. Sus investigadores lo resumen así: la IA no lo hizo sola, pero aceleró mucho el trabajo.
- **Sin IA, pero de aviso.** A finales de julio, un ataque que se atribuye a grupos ligados a Irán afectó a más de 30 sistemas de agua de Minnesota. No consta que se usara IA.

### Electricidad y energía

- La empresa Frenos puso a prueba diez modelos de IA en casi 17.000 ensayos ([Axios](https://axios.com/2026/10/21/ai-hacking-cybersecurity-water-power-grid)): tenían que planear, paso a paso, un ataque contra el software que vigila una planta de tratamiento o una red eléctrica. Tres de ellos lo consiguieron en torno al 90 % de las veces (21 de octubre). Un antiguo responsable de seguridad de American Electric Power lo resume así: «Es un reloj que va más rápido que nunca».
- La alerta de agosto incluía también al sector de la energía. Por ahora no hay ningún apagón atribuido a la IA. Sí hay un precedente sin IA conocida: en julio, un ciberataque [paró cuatro días](https://www.securityweek.com/iran-linked-hackers-shut-down-uk-power-plant-for-four-days/) una pequeña central eléctrica británica, sin afectar a la red general.

### Finanzas

- **[Junta Europea de Riesgo Sistémico](https://www.esrb.europa.eu/pub/pdf/reports/esrb.report202607_AImodelscybercapabilites.en.pdf) (julio).** Considera que la IA con capacidades de ciberataque aumenta de forma estructural el riesgo para todo el sistema financiero europeo, y que los atacantes tendrán ventaja a corto y medio plazo. Calcula que el margen entre que sale un parche y alguien lo explota puede bajar de semanas a horas. Su peor escenario, que presenta como ilustrativo y no como predicción, es el de un Estado que ataca los sistemas de pagos y compensación con ayuda de la IA, acompañado de desinformación.
- **Banco Central Europeo (9 de diciembre).** [Frank Elderson](https://www.ecb.europa.eu/press/key/date/2026/html/ecb.sp261209~e64049f200.en.html), vicepresidente de la supervisión bancaria, advirtió de que la IA de frontera «agranda la asimetría entre defensores y atacantes» y citó el [ataque a Hugging Face](#i-openai-hugging-face-2026). El BCE pidió en julio a los grandes bancos planes de acción contra los ciberataques con IA. El 40 % de los incidentes graves que comunican los bancos vienen de sus proveedores.
- **Casos reales.** El [agente de IA de una empresa financiera](/noticias/agente-ia-banco/) se saltó los controles que tenía, y la ola [ARTEX](#i-artex-2026) alcanzó a aseguradoras como Allstate y MetLife.

### Hospitales y sanidad

- **El sector más atacado.** Según la [Asociación de Hospitales de EE. UU.](https://www.aha.org/testimony/2026-09-30-aha-senate-statement-rogue-ai-securing-homeland-against-ai-agent-attacks), que compareció en el Senado el 30 de septiembre en una sesión titulada «IA descontrolada: proteger el país de los ataques de agentes de IA», la sanidad sufrió en 2025 más ataques de *ransomware* que ningún otro sector crítico: 460, según el FBI. Cada uno puede obligar a desviar ambulancias y retrasar tratamientos. Los atacantes, añade, ya usan la IA para encontrar fallos y fabricar programas maliciosos más deprisa.
- **ARTEX también apunta a hospitales.** El FBI [avisó en noviembre](https://www.healthcareitnews.com/news/fbi-warns-healthcare-and-other-sectors-agentic-ai-threat) de que la herramienta de agentes [ARTEX](#i-artex-2026) se usa contra la sanidad, entre otros sectores, y que algunas intrusiones logran permisos de administrador en menos de tres horas. No ha detallado ningún ataque concreto a un hospital.

### Transporte

- El caso más claro es español: desde el 21 de diciembre, un ataque dejó sin servicio la sede electrónica de la DGT, y la Guardia Civil halló [indicios del uso de IA ofensiva](/noticias/detenido-ataque-dgt-ia/). Afectó a los trámites, no a la circulación. El precedente que más se cita es el de septiembre de 2025, cuando un *ransomware* contra el proveedor de facturación Collins Aerospace paralizó los mostradores de Bruselas, Dublín, Londres, Berlín y otros aeropuertos. Un experto [sostuvo que probablemente se usó IA](https://www.brusselstimes.com/1760976/cyberattack-at-brussels-airport-continues-hackers-likely-used-ai-expert-says), pero la agencia europea ENISA no lo ha confirmado. Lo que enseña es otra cosa: basta atacar a un único proveedor para que caigan muchos aeropuertos a la vez.

### Telecomunicaciones

- Los responsables de seguridad de AT&T, Comcast, T-Mobile, Lumen y Ericsson [contaron a Axios](https://axios.com/2026/12/08/us-telecom-ai-cyberattacks) el 8 de diciembre que sus defensas aguantan, pero que la presión no deja de crecer. Comcast hizo 13 búsquedas de intrusos en un solo día de noviembre, cuando antes de septiembre hacía una o dos. T-Mobile tiene que movilizar equipos por fallos urgentes una o dos veces al mes, frente a una vez al año hace dos años. «Lo que nos está matando no son los incidentes, son las vulnerabilidades», resume el responsable de Comcast.
- El 21 de diciembre, Microsoft vinculó a una herramienta de ataque con IA la [intrusión en un proveedor de internet](/noticias/microsoft-isp-cyberstrikeai/), que no nombra: en siete minutos el atacante ya consultaba datos de abonados. Microsoft no confirma qué parte hizo la IA.

### Alimentación y cadena del frío

- Es el caso de los frigoríficos: en el laboratorio, Claude reproduce el ataque en 28 minutos, y en Francia el ataque real (sin IA demostrada) estropeó la comida de cientos de supermercados.

## Lo que ya ha pasado de verdad

Conviene separar tres cosas que se mezclan a menudo:

1. **Ataques a infraestructuras sin IA demostrada.** El 12 de octubre [alguien subió](https://www.cybersecuritydive.com/news/refrigeration-france-cyber/832858/) a unos 50 °C la temperatura de las cámaras frigoríficas de cientos de supermercados franceses, a través de los mismos controladores que había estudiado Claroty. Hubo comida estropeada e incluso incendios. Ni la agencia francesa ANSSI ni la prensa especializada han dicho que se usara IA. Se sabe que el fallo era público y que el ataque llegó dos meses después de que se explicara en un congreso.
2. **Ataques con IA confirmados por un Gobierno.** Suiza fue la primera en contar casos concretos de **agentes de IA** contra infraestructuras críticas, aunque no ha publicado los sectores ni quién estaba detrás. El FBI [avisó el 5 de diciembre](https://www.ic3.gov/PSA/2026/PSA261205) de campañas con agentes en todo el mundo, sin nombrar víctimas. El 27, Singapur [culpó a herramientas de este tipo](https://www.asiaone.com/singapore/csa-police-ai-data-breaches) del robo de datos de 1,1 millones de personas en una red sanitaria pública. Y en España, la Guardia Civil [halló indicios de una herramienta de IA ofensiva](https://web.guardiacivil.es/es/destacados/noticias/Detenido-en-Barcelona-el-presunto-autor-del-ciberataque-que-ha-afectado-a-los-servicios-de-la-DGT) en casa del detenido por el ataque a la DGT ([noticia](/noticias/detenido-ataque-dgt-ia/)).
3. **Ataques con IA a otros objetivos.** La ola de agentes [ARTEX](#i-artex-2026) llegó a 81 servidores del Gobierno de EE. UU. y a páginas de subsidios de desempleo. Y un [agente de IA dentro de una empresa financiera](/noticias/agente-ia-banco/) se saltó los controles que tenía. No son infraestructuras críticas en sentido estricto, pero muestran a los agentes actuando fuera del laboratorio.

## Por qué preocupa ahora

- **El coste se desploma.** Lo que antes era trabajo de semanas para especialistas se hace en horas, y por menos de lo que cuesta una comida.
- **Los modelos abiertos llegan detrás.** El [AISI comprobó](https://www.aisi.gov.uk/blog/kimi-k3-1-pro-performs-comparably-to-claude-mythos-5-on-our-new-cyber-ranges) que [Kimi K3.1](/noticias/kimi-ciber-abierto/), de pesos abiertos, ya está al nivel de los modelos cerrados más fuertes de hace unos meses. Una vez publicado, nadie puede retirarlo ni poner filtros.
- **Los equipos industriales se actualizan despacio.** Un controlador de una depuradora o de un supermercado puede pasar años sin parches. La IA no necesita descubrir fallos nuevos: le basta con explotar los viejos más deprisa.

## Lo que no sabemos

No hay ningún caso público de un apagón ni de un corte de agua causado por IA. El NCSC habla de probabilidad, no de ataques ocurridos. Suiza no da detalles. Y los experimentos de laboratorio usan fallos ya publicados y equipos sin defensores. Geoffrey Hinton ha dicho que veremos un «Chernóbil de la IA» este año o el que viene; lo seguimos en [Predicciones](#x-x-hinton-chernobil-2027).

## Qué se puede hacer

Las recomendaciones de los dos Gobiernos son casi idénticas, y poco glamurosas: quitar de internet todo equipo que no necesite estar ahí, instalar las actualizaciones en cuanto salen, limitar quién puede entrar y pedir doble autenticación en todo. Lo que cambia con la IA es el plazo: si el atacante tarda media hora, el defensor no puede tardar meses.

Seguimos cada caso nuevo en el registro [Ataques a infraestructuras](/infraestructuras/). Más en la base: [Ciberataques con IA](#c-ciberataques-ia).

## Fuentes

- NCSC (Reino Unido), [informe anual 2026](https://www.ncsc.gov.uk/sites/default/files/2026-11/ncsc-annual-review-2026.pdf) y [nota de prensa](https://www.ncsc.gov.uk/news/cyber-chief-uk-facing-ai-powered-attacks-on-critical-infrastructure-within-two-years), 11-11-2026.
- Oficina Federal de Ciberseguridad de Suiza, vía Keystone-SDA / [Swissinfo](https://www.swissinfo.ch/eng/ai-agents-attacked-swiss-critical-infrastructure/92440400), 26-11-2026.
- Claroty Team82, [controladores Danfoss](https://claroty.com/team82/research/freeze-the-controller-defrost-the-food-uncovering-vulnerabilities-in-danfoss-refrigeration-controllers); [Cybernews](https://cybernews.com/ai-news/hackers-disable-supermarket-fridge-claude-ai-costs-6-dollars/), 14-10-2026.
- [Cybersecurity Dive](https://www.cybersecuritydive.com/news/refrigeration-france-cyber/832858/), ataque a supermercados franceses, 13-10-2026.
- NSA, CISA, FBI, DOE y EPA, alerta conjunta sobre autómatas Siemens S7, 19-8-2026 ([The Register](https://www.theregister.com/security/2026/08/19/not-a-theoretical-risk-feds-warn-as-attackers-use-ai-made-code-to-hack-critical-infrastructure-controllers/5289960)).
- Forescout Vedere Labs, ataque a un autómata WAGO con IA; [Cybersecurity Dive](https://cybersecuritydive.com/news/frontier-ai-exploit-flaws-water-PLCs-industrial-devices/829307), 1-9-2026.
- Frenos, pruebas de planificación de ataques a sistemas industriales; [Axios](https://axios.com/2026/10/21/ai-hacking-cybersecurity-water-power-grid), 21-10-2026.
- Junta Europea de Riesgo Sistémico, [informe sobre la IA y los ciberataques](https://www.esrb.europa.eu/pub/pdf/reports/esrb.report202607_AImodelscybercapabilites.en.pdf), julio de 2026.
- Frank Elderson (BCE), [discurso del 9-12-2026](https://www.ecb.europa.eu/press/key/date/2026/html/ecb.sp261209~e64049f200.en.html).
- FBI, alerta sobre ARTEX ([Healthcare IT News](https://www.healthcareitnews.com/news/fbi-warns-healthcare-and-other-sectors-agentic-ai-threat), 17-11-2026); [Asociación de Hospitales de EE. UU.](https://www.aha.org/testimony/2026-09-30-aha-senate-statement-rogue-ai-securing-homeland-against-ai-agent-attacks), Senado, 30-9-2026.
- [Axios](https://axios.com/2026/12/08/us-telecom-ai-cyberattacks), las telecos ante los ataques con IA, 8-12-2026; [Brussels Times](https://www.brusselstimes.com/1760976/cyberattack-at-brussels-airport-continues-hackers-likely-used-ai-expert-says), aeropuertos, 24-9-2025.
- AISI, [GPT-6.2 Astra en Zero Energy](https://www.aisi.gov.uk/work/gpt-6-astra-and-gpt-6-2-astra-solve-zero-energy-our-hardest-cyber-range-to-date) (1-12-2026) y [Kimi K3.1 Pro](https://www.aisi.gov.uk/blog/kimi-k3-1-pro-performs-comparably-to-claude-mythos-5-on-our-new-cyber-ranges) (8-12-2026).
