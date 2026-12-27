---
titulo: "OpenAI dice haber demostrado la conjetura de Birch y Swinnerton-Dyer, el tercer problema del Milenio con ayuda de la IA"
fecha: 2026-12-19
publicada: 2026-12-26
resumen: "Un manuscrito de 896 páginas y 2,1 millones de líneas de prueba formal. Un matemático del MIT ha comprobado que las pruebas formales pasan, pero avisa de que cubren la versión «débil» de la conjetura, no la completa."
etiquetas: [matematicas, laboratorios]
icono: trofeo
color: oro
---
OpenAI anunció el 19 de diciembre una demostración de la **conjetura de Birch y Swinnerton-Dyer**, uno de los siete problemas del Milenio, que relaciona cuántas soluciones fraccionarias tiene una curva elíptica con una función asociada a ella ([Quanta Magazine](https://www.quantamagazine.org/updates/transformation/openai-claims-another-millennium-prize-problem/)). En octubre ya había presentado [avances parciales](/retos/bsd/).

- El manuscrito tiene **896 páginas** y usa una técnica nueva, la «geometría tensorial aritmética».
- Va acompañado de una prueba formal en el lenguaje Lean de casi **2,1 millones de líneas**, que un ordenador puede comprobar.
- Samit Dasgupta (Duke) cree que la IA merece «la mayor parte del mérito» y lo llama «construcción de teoría al más alto nivel». Bartosz Naskręcki lo ve como «el descubrimiento más profundo en teoría de números en muchos años».

## Lo que está comprobado y lo que no

El matemático del MIT Andrew Sutherland [repitió las comprobaciones](https://math.mit.edu/~drew/openai-bsd/): 48 en total, en máquinas aisladas y con cuatro verificadores distintos. **Todas pasaron.** Pero él mismo pone límites:

- Lo que está verificado formalmente es la versión **«débil»** de la conjetura (la parte del rango), no la fórmula completa. «Pasarla no significa que esté demostrada la conjetura completa».
- Un verificador comprueba que la prueba es válida, **no que el enunciado diga lo que creemos**. Si el enunciado formal está mal planteado, la prueba no vale para el problema real.
- Las herramientas usadas son poco habituales y solo se han probado con ejemplos sencillos.

Varios matemáticos han retado a OpenAI a presentar la prueba en público. El Instituto Clay no se ha pronunciado; con [Riemann](/retos/riemann/) dijo que no pagará hasta que las personas entiendan la demostración.

**Actualización (27 de diciembre).** OpenAI ha subido a su repositorio ocho manuscritos nuevos, con **2478 páginas** y código en Lean, en los que dice demostrar ya la **fórmula completa** de Birch y Swinnerton-Dyer, coeficiente principal incluido, no solo la versión débil ([CASRAI](https://casrai.org/news/openai-full-bsd-formula-proof-claim-2026), [repositorio](https://github.com/openai/math/pull/11)). Son borradores sin revisar: la parte formal deja huecos (un paso se apoya en resultados de fuera de Lean) y Sutherland aún no ha comprobado esta entrega. El Instituto Clay repite que no habrá premio hasta que las personas entiendan las pruebas.

## Por qué importa

Si se confirma, sería el tercer problema del Milenio resuelto con IA en cuatro meses, tras [Navier–Stokes](/retos/navier-stokes/) y Riemann. Y otra vez con el mismo problema de fondo: una prueba tan larga y tan nueva que ninguna persona puede revisarla entera pronto, así que la confianza pasa a depender de la verificación automática, que solo comprueba lo que se le pide.
