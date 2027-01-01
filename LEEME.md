# L'Allindiaor

Blog de divulgación sobre el desarrollo y los riesgos de la inteligencia artificial.
Se publica en https://allindiaor.es

## Cómo está hecho

Un sitio estático generado con Python (`construir.py`), sin dependencias raras: solo `markdown` y `pyyaml`.
Cada vez que se sube un cambio a la rama `main`, GitHub lo genera y lo publica solo
(`.github/workflows/publicar.yml`).

## Escribir una entrada

Crea un archivo `.md` en `contenido/articulos/` o `contenido/noticias/` con esta cabecera:

```
---
titulo: "Título de la entrada"
fecha: 2026-12-20
resumen: "Una o dos frases que salen en la portada."
categoria: Alineamiento          # solo artículos
etiquetas: [agentes, gobernanza]
icono: escudo                    # escudo, reloj, grafica, bombilla, trofeo, ojo, aviso, balanza, libro
color: azul                      # azul, oro, verde, violeta
destacado: true                  # opcional: el artículo grande de la portada
borrador: true                   # opcional: no se publica hasta quitarlo
publicada: 2026-12-20            # opcional: día en que sale en el blog si es distinto de «fecha» (manda en el orden de «Últimas noticias»)
---
Texto en Markdown...
```

Los enlaces a la base se escriben como en la base (`[transformer](#c-transformer)`) y llevan a la página de esa ficha en el blog;
las figuras, como `![Pie de figura](figuras/nombre.svg)`; las citas, `[@Autor 2024]`.

## Traer cambios de la base de conocimiento

```
python herramientas/importar_base.py "G:\Mi unidad\EN MARCHA\IA_WARNING"
```

Genera `datos/base.json` (fichas, capítulos y preguntas, sin notas internas ni campos `falta`) y copia las figuras. Con eso `construir.py` crea las páginas de «La base»: libro, conceptos, incidentes, experimentos, predicciones, normas, preguntas, autores y fuentes. Nada más de la base se sube.

## Ver el sitio en tu ordenador

```
pip install -r requisitos.txt
python construir.py --borradores
cd _sitio
python -m http.server 8000
```

y abre http://localhost:8000

## Seguimiento de predicciones

`datos/seguimiento.yaml` da a cada predicción un título corto y, si se puede medir, un indicador de progreso (valor actual, objetivo, fecha y fuente). La portada y /predicciones/ muestran con eso el marcador, la línea de tiempo y las barras de progreso. El estado (pendiente, cumplida, fallida, en-duda, parcial) viene de la base. El sitio se reconstruye cada día para que las cuentas atrás estén al día.

## Entradas programadas

Una entrada con `fecha` futura no se publica hasta ese día: el sitio se reconstruye cada mañana (hacia las 5:17, hora peninsular) y la saca sola. El texto ya está en el repositorio público, así que quien mire el código puede leerlo antes.

## Buscadores

`construir.py` genera `sitemap.xml` y `robots.txt` y pone en cada página la URL canónica, la descripción y las etiquetas para compartir (la imagen es `estatico/compartir.png`). Los artículos y noticias llevan además datos estructurados de artículo. Para dar de alta el sitio en Google Search Console o Bing Webmaster Tools, pon el código de verificación que te den en `verificacion_google` o `verificacion_bing` de `sitio.yaml`.

## Retos y logros de la IA

`datos/retos.yaml` alimenta la página /retos/: el marcador (logros, en revisión, retos abiertos), la cronología, la tabla de los siete problemas del Milenio y una página por elemento con «En qué consiste», «Qué ha hecho la IA», «Qué falta» y las fuentes. Para añadir uno, copia un bloque del archivo y cambia sus campos; el estado puede ser `logrado`, `revision` o `abierto`. Las figuras propias del blog van en `estatico/img/` (no en `estatico/figuras/`, que `importar_base.py` vacía al importar).

## Novedades

La portada muestra solo las noticias. La página /novedades/ (enlazada desde Noticias) mezcla las noticias (se añaden solas) con las novedades de la página que no son artículos: fichas o capítulos de la base actualizados, predicciones y secciones nuevas. Esas se escriben a mano en `datos/novedades.yaml` (fecha, tipo Base/Sección/Predicción, texto breve para el público y enlace). Después de cada cambio en la base, añade allí una línea.

El destacado de la portada es siempre el artículo más reciente (a igual fecha, el fijado); la presentación queda en «Empieza aquí».

## Aviso a buscadores (IndexNow)

Cada publicación compara las huellas del contenido (`huellas.json`) con las de la versión anterior y avisa a Bing, Yandex y otros buscadores, mediante IndexNow, de las páginas nuevas o cambiadas (`herramientas/indexnow.py`, paso «avisar» del flujo). La clave está en `sitio.yaml` (`indexnow_clave`) y en el archivo `estatico/<clave>.txt`. Es pública por diseño.

## Ataques a infraestructuras (/infraestructuras/)

Registro en `datos/infraestructuras.yaml`, generado por `infraestructuras.py`. Cada caso: id, titulo, estado (`ia`, `laboratorio`, `sin-ia`, `aviso`), sectores (agua, energia, finanzas, sanidad, transporte, telecomunicaciones, alimentacion, administracion, industria), fecha (con `solo_mes: true` si solo se sabe el mes), pais, quien, resumen, que_paso, por_que_importa y fuentes. La revisión diaria añade aquí cada caso nuevo.

El calendario «Día a día» y la lista «Por fecha» salen solos de ese mismo archivo: no hay que mantener nada aparte. `fecha` es el día del ataque o, si no se sabe, el día en que se conoció; con `solo_mes: true` el caso aparece como «Sin día exacto». Cada día con casos tiene su enlace, por ejemplo `/infraestructuras/#dia-2026-12-18`.
