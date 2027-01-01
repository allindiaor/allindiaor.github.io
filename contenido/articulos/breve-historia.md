---
titulo: "Breve historia de la IA: setenta años de avances y de avisos"
fecha: 2026-12-12
resumen: "De las reglas escritas a mano a las redes que aprenden de datos, dos inviernos y una advertencia que viene de Turing."
categoria: Fundamentos
etiquetas: [historia, aprendizaje automático, pérdida de control]
icono: reloj
color: verde
---
La inteligencia artificial tiene setenta años, y la preocupación por perder su control es casi igual de antigua. Este artículo cuenta, en pocas páginas, cómo se pasó de escribir la inteligencia a mano a entrenarla con datos, por qué hubo dos inviernos antes del verano actual y quién avisó, y cuándo, de los riesgos que trata este blog.

**Primero, en palabras.** El Gobierno de **Pericles** lleva décadas intentando automatizar sus decisiones. En los años ochenta compró un sistema de reglas escritas por sus funcionarios, que funcionaba con los casos de siempre y fallaba con los raros; cuando se vio lo caro que era mantenerlo, se abandonó. Treinta años después probó otra cosa: dar a una red neuronal millones de expedientes y mucha potencia de cálculo, sin enseñarle reglas. Así nació Pericles. Funciona mucho mejor que todo lo anterior, pero nadie sabe del todo cómo, y los avisos que unos pocos pioneros hicieron en los años cincuenta han dejado de sonar a ciencia ficción.

## De las reglas a los datos

Durante sus primeras décadas, la IA fue sobre todo [IA simbólica](#c-ia-simbolica): programar a mano reglas y símbolos. El nombre «inteligencia artificial» nace en la propuesta del seminario de Dartmouth de 1956, que confiaba en describir cada rasgo de la inteligencia con tanta precisión que una máquina pudiera simularlo [@McCarthy y otros 1955]. En los años ochenta, esa línea dio los sistemas expertos, útiles en tareas estrechas y frágiles fuera de ellas [@Russell y Norvig 2021, cap. 1].

En paralelo, una minoría trabajaba con [redes neuronales](#c-red-neuronal), que aprenden de ejemplos. El perceptrón de 1958 despertó grandes esperanzas; sus límites, señalados en 1969, las enfriaron; la retropropagación, popularizada en 1986, permitió entrenar redes con varias capas [@Rumelhart y otros 1986].

![Setenta años de IA, de Turing a los agentes.](figuras/linea-historia.svg)

## Dos inviernos

Las promesas fueron más deprisa que los resultados, y hubo dos [inviernos de la IA](#c-inviernos-ia): a mediados de los setenta, tras el informe Lighthill que concluyó en el Reino Unido que la IA no había cumplido sus objetivos, y a finales de los ochenta, cuando se hundió el negocio de los sistemas expertos [@Lighthill 1973; @Russell y Norvig 2021, cap. 1]. La lección es incómoda para todos: los expertos se han equivocado mucho, primero por optimismo y, desde 2012, por quedarse cortos.

## El giro de 2012

En 2012, una red neuronal profunda entrenada con tarjetas gráficas, AlexNet, ganó el concurso de reconocimiento de imágenes ImageNet con un error de alrededor del 15 %, frente a casi el 26 % de los mejores sistemas anteriores [@Krizhevsky y otros 2012]. En tres años, los sistemas superaban a una persona entrenada en esa prueba [@Russakovsky y otros 2015; @He y otros 2016]. Después llegaron AlphaGo (2016), el [transformer](#c-transformer) (2017), los grandes [modelos de lenguaje](#c-modelo-lenguaje) y, a finales de 2022, ChatGPT.

![El salto de 2012 en ImageNet.](figuras/imagenet-error.svg)

Richard Sutton resumió en 2019 lo aprendido en una [lección amarga](#c-leccion-amarga): a la larga, los métodos generales que aprovechan cada vez más cómputo ganan a los que intentan meter en la máquina el conocimiento humano [@Sutton 2019]. Es la idea que hay detrás de las [leyes de escalado](#c-leyes-escalado) y del artículo [¿Cuándo llegará la IA general?](/articulos/cuando-llegara-la-ia-general/).

## Los avisos, desde el principio

La preocupación por la pérdida de control no la inventaron los críticos de hoy. Turing advirtió en 1951 que cabía esperar que las máquinas acabaran «tomando el control» [@Turing 1951]. Wiener pidió en 1960 estar muy seguros de que el propósito que se da a una máquina es el que de verdad deseamos [@Wiener 1960]: es, sesenta años antes, el problema de la [especificación errónea](#c-especificacion-erronea). Y Good describió en 1965 la [explosión de inteligencia](#c-explosion-inteligencia), con su condición: que la máquina fuera «lo bastante dócil para decirnos cómo mantenerla bajo control» [@Good 1965]. El informe internacional reconoce esta genealogía [@Informe internacional sobre la seguridad de la IA 2026, §2.2.2, p. 77].

![Setenta años de advertencias.](figuras/linea-avisos.svg)

Durante décadas, esos avisos fueron marginales. Cambió con los libros de Bostrom (2014) y Russell (2019), con la salida de Hinton de Google en 2023 para hablar libremente del riesgo, con la declaración firmada ese año por cientos de investigadores que pedía tratar el riesgo de extinción por la IA como una prioridad mundial, y con la cumbre de Bletchley Park, de la que nació el informe internacional que sirve de fuente principal a este blog [@Bostrom 2014; @Russell 2019; @CAIS 2023].

## Lo que enseña la historia

| Lección | Qué significa hoy |
|---|---|
| Las predicciones sobre la IA fallan mucho, en las dos direcciones | Desconfiar de cualquier plazo seguro, sea alarmista o tranquilizador ([P3](#p-3)) |
| Ganó el método que se puede escalar, no el más comprensible | Los sistemas más capaces son también los más difíciles de entender ([interpretabilidad](#c-interpretabilidad)) |
| El progreso depende sobre todo del cómputo | Se puede medir y, en parte, gobernar ([umbrales de cómputo](#c-umbrales-computo)) |
| La preocupación por el control es tan antigua como la IA | No es una moda: lo nuevo es que los sistemas empiezan a parecerse a lo que se temía |
