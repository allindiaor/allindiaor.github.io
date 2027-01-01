---
titulo: "IA y ordenadores cuánticos: quién ayuda a quién"
fecha: 2027-01-01
resumen: "La IA ya ayuda a construir ordenadores cuánticos y a abaratar sus algoritmos, también los que romperían el cifrado. Lo contrario, que los cuánticos aceleren la IA, sigue casi todo por demostrar. Qué dicen los mejores informes, y qué plazos son creíbles."
categoria: Capacidades
etiquetas: [capacidades, ciberseguridad, computacion-cuantica]
icono: grafica
color: violeta
---
Se suele contar así: llegará el ordenador cuántico, se juntará con la inteligencia artificial y todo se disparará. Hemos leído los informes y artículos científicos más serios de los últimos meses, y lo que cuentan es más desigual. **La IA ya está ayudando a la computación cuántica. La ayuda en sentido contrario está casi toda por demostrar.** Y donde las dos se cruzan antes es en el cifrado.

**Primero, en palabras.** Imagina que **Pericles**, la IA que asesora al Gobierno, recibe dos preguntas de la ministra. La primera: «¿Serás mucho más lista cuando tengamos un ordenador cuántico?». Pericles contesta que no hay pruebas de eso. La segunda: «¿Cuándo podrá alguien leer nuestros secretos con uno?». Ahí Pericles duda más, porque la fecha depende de lo que tarden los ingenieros y también de lo que otras IA como ella consigan abaratar el ataque. Recomienda no esperar a saberlo.

## Dos ideas para entender el resto

Un ordenador cuántico no es un ordenador normal más rápido, ni [prueba todas las respuestas a la vez](https://pingarates.github.io/conceptos/ventaja-cuantica/). Aprovecha las leyes de la física cuántica para resolver de otra manera **[unos pocos tipos de problemas](https://pingarates.github.io/libro/que-puede-hacer/)**: [simular moléculas y materiales](https://pingarates.github.io/conceptos/simular-materia/), o encontrar los factores de un número enorme, que es lo que protege buena parte del cifrado.

Su unidad es el [**cúbit**](https://pingarates.github.io/conceptos/cubit/), y se equivoca mucho. Por eso se juntan muchos cúbits **físicos** para formar uno **lógico**, que [vigila y corrige sus propios errores](https://pingarates.github.io/conceptos/correccion-errores/). Cuando leas que una empresa tiene «tantos cúbits», pregunta de cuáles: los que cuentan para hacer algo útil son los lógicos.

Si quieres entender la física que hay detrás, el blog **Les Pingarates** la explica desde cero en [Cómo calcula un ordenador cuántico](https://pingarates.github.io/libro/como-calcula/).

## Lo que la IA ya hace por la cuántica

**Corregir errores.** Hay que adivinar qué ha fallado a partir de pistas indirectas, y en algunas máquinas hacerlo un millón de veces por segundo. En 2024, [AlphaQubit](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/alphaqubit-quantum-error-correction/), de Google DeepMind, cometía un 30 % menos de errores que un método rápido habitual, pero era demasiado lento. Su sucesor, [AlphaQubit 2](https://arxiv.org/abs/2512.07737), ya trabaja en menos de una millonésima de segundo por ciclo en los tamaños probados. En octubre, la empresa Quantinuum [probó también descodificadores con redes neuronales](https://arxiv.org/abs/2610.24077) en un experimento con su máquina Helios que bajó el error a unos 5 fallos por millón.

**Poner a punto las máquinas.** NVIDIA publicó en abril [Ising](https://nvidianews.nvidia.com/news/nvidia-launches-ising-the-worlds-first-open-ai-models-to-accelerate-the-path-to-useful-quantum-computers), unos modelos de IA abiertos que, según la propia empresa, reducen el ajuste de un procesador cuántico de días a horas.

**Inventar algoritmos más baratos.** Es lo más nuevo, y todo ha pasado este otoño:

- Agentes de Gemini 4 [diseñaron programas cuánticos](https://arxiv.org/abs/2611.09822) que abaratan 12 veces un cálculo para la fusión nuclear y 8 veces otro de fotoquímica. Cada programa lleva una demostración matemática comprobada por ordenador.
- Un equipo de Harvard y Anthropic [usó Claude](https://arxiv.org/abs/2610.22367) para rediseñar ocho piezas básicas de los programas cuánticos. En siete redujo a la vez las operaciones y los cúbits necesarios.

Conviene enfriar un poco estos números. Son **cálculos sobre el papel**: ninguno se ha ejecutado, porque no existe la máquina. El de la fusión todavía pide 4.338 cúbits lógicos, y el ordenador que IBM promete para 2029 tendrá 200. Además, los agentes de IA aún fallan en lo básico: un [estudio con 59 artículos](https://arxiv.org/abs/2611.02833) de este campo vio que a menudo no consiguen reproducir resultados ya publicados sin ayuda de un experto.

## ¿Y la cuántica, acelerará la IA?

Aquí es donde más se exagera. Entrenar un modelo como los actuales consiste en mover cantidades inmensas de datos, y justo eso se les da mal a los ordenadores cuánticos. Un [análisis muy citado](https://arxiv.org/abs/2307.00523), firmado en 2023 por investigadores de Microsoft, calculó que incluso una máquina futura y optimista, con 10.000 cúbits lógicos, leería datos unas **10.000 veces más despacio** que un solo chip de los de entonces. Su conclusión: la ventaja estará en problemas con pocos datos y mucho cálculo, como la química y los materiales. Otro [trabajo de revisión](https://arxiv.org/abs/2312.09121) añade que muchos de los modelos de «IA cuántica» que se pueden entrenar bien también podrían simularse en un ordenador normal.

La mejor noticia para los optimistas llegó en abril. Investigadores de Caltech, Google y otros centros [demostraron](https://arxiv.org/abs/2604.07639) que, en ciertas tareas de clasificación, un ordenador cuántico pequeño necesitaría entre 10.000 y un millón de veces menos **memoria** que uno normal, con menos de 60 cúbits lógicos. Es un resultado serio, pero su propio autor [avisa](https://quantumfrontiers.com/2026/04/09/unleashing-the-advantage-of-quantum-ai/) de que todavía no supone una utilidad inmediata para la IA generativa, como los grandes modelos de lenguaje.

Queda un camino indirecto: que los ordenadores cuánticos ayuden a descubrir materiales, y estos a fabricar mejores chips. Es razonable, pero nadie tiene una cifra ni una fecha.

## Donde se cruzan antes: el cifrado

Un ordenador cuántico lo bastante grande rompería el cifrado RSA y el de curva elíptica, los que protegen bancos, mensajes y criptomonedas. Lo haría con el [algoritmo de Shor](https://pingarates.github.io/conceptos/shor-grover/). La pregunta es cómo de grande, y la respuesta no deja de encoger.

![Cúbits físicos necesarios para romper una clave RSA de 2048 bits, según tres estimaciones teóricas.](/img/cubits-rsa.svg)

De los 20 millones de cúbits físicos calculados en 2019 se pasó a [menos de un millón](https://arxiv.org/abs/2505.15917) en 2025, y a [menos de 100.000](https://arxiv.org/abs/2602.11457) en febrero de 2026, aunque este último cálculo supone un tipo de máquina más difícil de construir. Para la curva elíptica, Google estimó en marzo [menos de medio millón](https://arxiv.org/abs/2603.28846), y un ataque que duraría minutos. Para comparar: Helios, una de las máquinas más precisas de hoy, tiene 98.

Ninguno de esos tres trabajos de 2025 y 2026 menciona ayuda de una IA. **Lo que cambia ahora es que la IA se ha sumado.** En noviembre, un grupo de la Universidad Tsinghua [usó un modelo de lenguaje](https://arxiv.org/abs/2611.31158) para rediseñar el ataque a RSA y dice haber recortado hasta un 79 % sus operaciones más costosas. Otro, de Singapur, [con ayuda de IA](https://postquantum.com/security-pqc/ai-shor-circuits-rsa-secp256k1/), [calcula](https://arxiv.org/abs/2611.08907) que el ataque duraría 2,7 días con menos de un millón de cúbits físicos. Son trabajos sin revisar por otros expertos y, de nuevo, sobre el papel.

Y la IA también busca grietas en el cifrado nuevo, el que debe resistir a los ordenadores cuánticos. El 30 de noviembre, Anthropic publicó un ataque cuántico hallado por sus modelos contra las matemáticas de dos de esos estándares. Un grupo de expertos, el CIRG, [lo considera inviable](https://cirg.org/statements/1/): contra las claves reales cuesta muchísimo más que los ataques ya conocidos. Su consejo es **seguir adelante con el cambio de cifrado**, no frenarlo. Lo contamos en [La IA y el cifrado](#c-ia-criptografia).

## ¿Qué plazos son creíbles?

| Quién | Qué dice | Cómo tomarlo |
|---|---|---|
| [IBM](https://www.ibm.com/quantum/blog/large-scale-ftqc) | 200 cúbits lógicos en 2029 (Starling) | Es un objetivo de empresa. El paso previsto para 2026, Kookaburra, [no consta como entregado](https://postquantum.com/engineering-news/ibm-quantum-roadmap-kookaburra/) |
| [Gobierno de EE. UU.](https://www.energy.gov/undersecretaryforscience/genesis-mission/quantum-genesis) | Un ordenador con corrección de errores y útil para la ciencia en 2028 | Es un concurso con premio, no una previsión |
| [Scott Aaronson](https://scottaaronson.blog/?p=9325), experto conocido por pinchar globos | Ve posible que antes de las elecciones de EE. UU. de 2028 se ejecute el algoritmo de Shor con corrección de errores | Le valdría factorizar el 15: una prueba de concepto, no romper claves reales |
| [Encuesta a 26 expertos](https://globalriskinstitute.org/publication/quantum-threat-timeline-report-2025b/) (Global Risk Institute) | Entre un 28 % y un 49 % de probabilidad de una máquina capaz de romper RSA-2048 en diez años; entre un 51 % y un 70 % en quince | La referencia más usada, aunque la muestra es pequeña y es anterior a los hallazgos de este otoño |

Nuestra lectura: máquinas útiles para la ciencia hacia el final de la década, si todo va bien; romper el cifrado actual, más probablemente en los años treinta, con mucha incertidumbre. Para protegerse no hace falta acertar la fecha. Quien guarde hoy mensajes cifrados podrá leerlos el día que tenga la máquina, y por eso [los plazos oficiales](https://qdayiscoming.com/articles/q-day-timeline) para cambiar los sistemas más delicados, en la UE y en EE. UU., se concentran en 2030 y 2031.

## Por qué nos importa en este blog

- **Los avisos pueden llegar tarde.** Los ingenieros avanzan a la vista de todos, con máquinas que se pueden contar. Un algoritmo mejor puede aparecer de un día para otro, y quien lo encuentre puede callárselo.
- **Ya hay puertas cerradas.** Google no publicó los detalles de su ataque a la curva elíptica, solo una prueba matemática de que existe. Y desde diciembre, los modelos más nuevos de Anthropic [desvían a otro anterior](#c-ia-criptografia) casi todas las consultas de investigación sobre criptografía y algoritmos cuánticos. Es prudente, pero deja en manos de unas pocas empresas decidir quién investiga.
- **Cada vez cuesta más comprobar lo que hace la IA.** Diseña programas para máquinas que no existen y que nadie puede probar. Las demostraciones verificadas por ordenador son una buena respuesta, y una idea que convendría llevar a otros campos. Más en [Automatización de la I+D](#c-automatizacion-id-ia).

## Qué vigilar en 2027

1. Si IBM enseña por fin su módulo Kookaburra o lo que lo sustituya.
2. Si alguien mantiene vivo un cúbit lógico con un fallo por cada millón de operaciones, el siguiente hito que se ha marcado Google.
3. Si los recortes hechos con IA en los ataques a RSA aguantan la revisión de otros expertos.
4. Si aparece una tarea de IA, útil y real, en la que un ordenador cuántico gane a uno normal. Hoy no conocemos ninguna.

## Para leer más

- Les Pingarates, [Ordenadores cuánticos: qué está demostrado y qué está prometido](https://pingarates.github.io/conceptos/estado-cuantica/): la situación a 1 de enero de 2027, con anuncios, réplicas y plazos. En español y para todos los públicos.
- Alexeev y otros, [*Artificial Intelligence for Quantum Computing*](https://arxiv.org/abs/2411.09131): el repaso de referencia sobre cómo ayuda la IA a la cuántica. Varios de sus autores son de NVIDIA.
- Chen y otros, [*When AI meets quantum information*](https://arxiv.org/abs/2607.00365) (julio de 2026): las dos direcciones, con sus límites.
- Hoefler, Häner y Troyer, [*Disentangling Hype from Practicality*](https://arxiv.org/abs/2307.00523): corto y claro sobre qué problemas merecen un ordenador cuántico.
- Mosca y Piani, [*Quantum Threat Timeline Report 2025*](https://globalriskinstitute.org/publication/quantum-threat-timeline-report-2025b/): la encuesta anual sobre plazos.
