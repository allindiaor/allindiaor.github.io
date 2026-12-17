# L'Allindiaor

Blog de divulgación sobre el desarrollo y los riesgos de la inteligencia artificial.
Se publica en https://allindiaor.github.io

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
---
Texto en Markdown...
```

Los enlaces a la base se escriben como en la base (`[transformer](#c-transformer)`) y llevan al visor;
las figuras, como `![Pie de figura](figuras/nombre.svg)`; las citas, `[@Autor 2024]`.

## Traer cambios de la base de conocimiento

```
python herramientas/importar_base.py "G:\Mi unidad\EN MARCHA\IA_WARNING"
```

Copia los incidentes, las predicciones, las figuras y `visor.html`. Nada más de la base se sube.

## Ver el sitio en tu ordenador

```
pip install -r requisitos.txt
python construir.py --borradores
cd _sitio
python -m http.server 8000
```

y abre http://localhost:8000
