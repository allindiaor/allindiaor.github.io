---
titulo: "Anthropic lanza Claude Opus 5.6 con frenos en biología, criptografía y en la investigación para crear otras IA"
fecha: 2026-12-21
publicada: 2026-12-22
resumen: "Es su modelo más capaz en biología hasta ahora y supera el umbral de ayuda para armas químicas o biológicas sin salvaguardas. Las peticiones bloqueadas pasan a un modelo anterior. Anthropic admite que sus pruebas de alineamiento detectan peor los fallos sutiles."
etiquetas: [laboratorios, mal-uso, alineamiento]
icono: escudo
color: oro
---
Anthropic ha [presentado Claude Opus 5.6 y Sonnet 5.6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6), ya disponibles para todo el mundo. Según la empresa, Opus 5.6 «tiene más habilidad en investigación biológica que cualquier modelo que hayamos lanzado» y alcanza, **sin salvaguardas**, el umbral CB-2 de su política de escalado: dar una ayuda significativa para armas químicas o biológicas.

Por eso llega con más frenos que nunca. Cuando un clasificador detecta una petición de uno de estos temas, la respuesta la da un **modelo anterior**, Opus 5.5 o Sonnet 5.5:
- **Biología**, salvo para investigadores verificados.
- **Criptografía**, teoría de números, complejidad y [algoritmos cuánticos](https://pingarates.github.io/conceptos/shor-grover/): casi toda la investigación en estos campos (véase [La IA y el cifrado](#c-ia-criptografia)).
- **Investigación para crear modelos de lenguaje** (datos de preentrenamiento, arquitecturas, escalado): solo en Opus 5.6. Es el bloqueo que [anunció la semana pasada](/noticias/anthropic-limita-investigacion-ia/) y que han criticado Nvidia y Elon Musk. Anthropic calcula que afecta a menos del 0,1 % de las sesiones.
- **Ciberataques**, como antes, con un programa para defensores verificados.

«Preferimos empezar siendo demasiado estrictos e ir abriendo a medida que reduzcamos los falsos positivos», dice la empresa.

El mismo día, Anthropic publicó [cómo entrena y evalúa el alineamiento de Claude](https://www.anthropic.com/research/aligning-claude), con una admisión: sus pruebas detectan mejor los fallos evidentes, como borrar archivos importantes, que los **sutiles o raros**, y cada vez cuesta más construir pruebas nuevas porque los modelos reconocen mejor cuándo los están examinando.

**Por qué importa.** Es el primer modelo público de Anthropic que supera ese umbral biológico, y llega diez días después de que la empresa contara las ocultaciones de [Model 7](#i-anthropic-model-7-2026). Que un laboratorio frene a su propio modelo en campos enteros de la ciencia es una novedad, y abre el debate sobre quién decide qué investigación puede hacer la IA. La base lo trata en [Brecha de evaluación](#c-brecha-evaluacion) y [Mal uso](#c-mal-uso).
