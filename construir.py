#!/usr/bin/env python3
"""Genera el sitio estático de L'Allindiaor en _sitio/.

Uso (desde la carpeta del blog):
    python construir.py            # genera _sitio/
    python construir.py --borradores   # incluye también las entradas con borrador: true

Lee:
    sitio.yaml                      configuración
    contenido/articulos/*.md        artículos (front matter YAML + Markdown)
    contenido/noticias/*.md         noticias cortas
    contenido/paginas/*.md          páginas sueltas (acerca.md…)
    datos/incidentes.json           exportados de la base con herramientas/importar_base.py
    datos/predicciones.json
    estatico/                       se copia tal cual (CSS, JS, logo, figuras, visor)
"""
import datetime as dt
import html
import json
import pathlib
import re
import shutil
import sys
import unicodedata

import markdown
import yaml

RAIZ = pathlib.Path(__file__).resolve().parent
SALIDA = RAIZ / "_sitio"
BORRADORES = "--borradores" in sys.argv

MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio",
         "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
MES_CORTO = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"]

# Iconos de trazo (viewBox 0 0 24 24) para las tarjetas.
ICONOS = {
    "escudo": "M12 3l8 4v5c0 5-3.5 8-8 9-4.5-1-8-4-8-9V7z M9 12l2 2 4-4",
    "reloj": "M12 7v5l3 3 M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0",
    "grafica": "M3 20h18 M5 16l4-5 4 3 6-8",
    "bombilla": "M9 18h6 M10 21h4 M12 3a6 6 0 0 0-4 10.5c.7.7 1 1.5 1 2.5h6c0-1 .3-1.8 1-2.5A6 6 0 0 0 12 3",
    "trofeo": "M8 21h8 M12 17v4 M7 4h10v5a5 5 0 0 1-10 0z M17 6h3v2a3 3 0 0 1-3 3 M7 6H4v2a3 3 0 0 0 3 3",
    "ojo": "M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z M12 9a3 3 0 1 0 0 6 3 3 0 0 0 0-6",
    "aviso": "M12 3l9 16H3z M12 10v4 M12 17h.01",
    "balanza": "M12 3v18 M5 21h14 M4 8h16 M7 8l-3 6a3 3 0 0 0 6 0z M17 8l-3 6a3 3 0 0 0 6 0z",
    "libro": "M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z M4 19V5",
}
COLORES = {"oro": "c-oro", "azul": "c-azul", "verde": "c-verde", "violeta": "c-violeta"}


# ---------------------------------------------------------------- utilidades

def slug(texto):
    t = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")


def esc(t):
    return html.escape(str(t), quote=True)


def fecha_larga(f):
    return f"{f.day} de {MESES[f.month - 1]} de {f.year}"


def fecha_corta(f):
    return f"{f.day} {MES_CORTO[f.month - 1]} {f.year}"


def leer_md(ruta):
    texto = ruta.read_text(encoding="utf-8")
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", texto, re.S)
    if not m:
        sys.exit(f"Falta el front matter (--- … ---) en {ruta}")
    meta = yaml.safe_load(m.group(1)) or {}
    return meta, m.group(2)


def a_fecha(v, ruta):
    if isinstance(v, dt.date):
        return v
    try:
        return dt.date.fromisoformat(str(v))
    except ValueError:
        sys.exit(f"Fecha no válida ({v!r}) en {ruta}: usa AAAA-MM-DD")


def preparar_md(texto):
    """Adapta el Markdown de la base: enlaces a fichas → visor, figuras, citas."""
    texto = re.sub(r"\]\(#([a-z]{1,2}-[^)\s]+)\)", r"](/visor/#\1)", texto)
    texto = re.sub(r"\]\((?:\.\./)*figuras/", "](/figuras/", texto)
    texto = re.sub(r"\[@([^\]]+)\]",
                   lambda m: '<span class="cita">(' + esc(m.group(1).replace("@", "")) + ")</span>",
                   texto)
    return texto


def md_a_html(texto):
    h = markdown.markdown(preparar_md(texto),
                          extensions=["tables", "fenced_code", "attr_list", "footnotes", "sane_lists"])
    # Imagen sola en un párrafo → figura con pie (el texto alternativo).
    h = re.sub(r'<p><img alt="([^"]*)" src="([^"]+)"\s*/?></p>',
               r'<figure><img src="\2" alt="\1" loading="lazy"><figcaption>\1</figcaption></figure>', h)
    h = h.replace("<table>", '<div class="tabla"><table>').replace("</table>", "</table></div>")
    return h


def texto_plano(h):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", h)).strip()


def minutos_lectura(texto):
    return max(1, round(len(texto.split()) / 220))


# ---------------------------------------------------------------- contenido

def cargar_entradas(tipo):
    entradas = []
    for ruta in sorted((RAIZ / "contenido" / tipo).glob("*.md")):
        meta, cuerpo = leer_md(ruta)
        if meta.get("borrador") and not BORRADORES:
            continue
        for campo in ("titulo", "fecha"):
            if campo not in meta:
                sys.exit(f"Falta «{campo}» en {ruta}")
        e = dict(meta)
        e["tipo"] = tipo
        e["slug"] = meta.get("slug") or ruta.stem
        e["fecha"] = a_fecha(meta["fecha"], ruta)
        e["etiquetas"] = meta.get("etiquetas") or []
        e["html"] = md_a_html(cuerpo)
        e["minutos"] = minutos_lectura(cuerpo)
        e["url"] = f"/{tipo}/{e['slug']}/"
        e.setdefault("resumen", "")
        e["color"] = COLORES.get(meta.get("color", "azul"), "c-azul")
        e["icono"] = ICONOS.get(meta.get("icono", "libro"), ICONOS["libro"])
        entradas.append(e)
    entradas.sort(key=lambda e: e["fecha"], reverse=True)
    return entradas


def cargar_datos(nombre):
    ruta = RAIZ / "datos" / f"{nombre}.json"
    return json.loads(ruta.read_text(encoding="utf-8")) if ruta.exists() else []


# ---------------------------------------------------------------- plantillas

CFG = yaml.safe_load((RAIZ / "sitio.yaml").read_text(encoding="utf-8"))

LOGO = ('<svg class="logo" width="40" height="40" viewBox="0 0 48 48" aria-hidden="true">'
        '<path class="logo-picos" d="M4 20 L13 9 L19 15 L26 5 L34 15 L38 12 L44 20"/>'
        '<path class="logo-ojo" d="M6 32 C 14 22, 34 22, 42 32 C 34 42, 14 42, 6 32 Z"/>'
        '<circle cx="24" cy="32" r="6" fill="#f6c400"/><circle cx="24" cy="32" r="2.4" fill="#17191e"/></svg>')

ICONO_BUSCAR = ('<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
                'stroke-width="2" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg>')
ICONO_LUNA = ('<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
              'stroke-width="2" aria-hidden="true"><path d="M21 13A9 9 0 1 1 11 3a7 7 0 0 0 10 10z"/></svg>')


def pagina(titulo, cuerpo, activa="/", descripcion=None, con_lateral=True, lateral=""):
    titulo_doc = CFG["titulo"] if titulo is None else f"{titulo} · {CFG['titulo']}"
    menu = "".join(
        f'<a class="nav{" activa" if m["url"] == activa else ""}" href="{m["url"]}"'
        f'{" aria-current=\"page\"" if m["url"] == activa else ""}>{esc(m["nombre"])}</a>'
        for m in CFG["menu"])
    principal = (f'<div class="contenedor rejilla"><main id="contenido" class="principal">{cuerpo}</main>'
                 f'<aside class="lateral" aria-label="Barra lateral">{lateral}</aside></div>'
                 if con_lateral else f'<main id="contenido" class="contenedor solo">{cuerpo}</main>')
    return f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(titulo_doc)}</title>
<meta name="description" content="{esc(descripcion or CFG['descripcion'])}">
<link rel="icon" href="/logo.svg" type="image/svg+xml">
<link rel="alternate" type="application/rss+xml" title="{esc(CFG['titulo'])}" href="/feed.xml">
<link rel="stylesheet" href="/estilo.css">
<script>try{{var t=localStorage.getItem('tema');if(t)document.documentElement.dataset.tema=t}}catch(e){{}}</script>
<script src="/sitio.js" defer></script>
<script data-goatcounter="https://allindiaor.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>
</head>
<body>
<a class="saltar" href="#contenido">Saltar al contenido</a>
<header class="cabecera"><div class="contenedor cabecera-fila">
<a class="marca" href="/">{LOGO}<span><span class="marca-nombre">{esc(CFG['titulo'])}</span><span class="marca-lema">{esc(CFG['lema'])}</span></span></a>
<nav class="menu" aria-label="Secciones">{menu}</nav>
<div class="botones"><a class="boton-icono" href="/buscar/" aria-label="Buscar">{ICONO_BUSCAR}</a>
<button class="boton-icono" id="cambiar-tema" type="button" aria-label="Cambiar entre modo claro y oscuro">{ICONO_LUNA}</button></div>
</div></header>
{principal}
<footer class="pie"><div class="contenedor pie-fila">
<span>{esc(CFG['titulo'])} · {esc(CFG['descripcion'])}</span>
<span>Fechu n'Asturies · <a href="/feed.xml">RSS</a> · Contenido bajo licencia {esc(CFG['licencia'])}</span>
</div></footer>
</body>
</html>
"""


def tarjeta(e):
    return f"""<a class="tarjeta" href="{e['url']}">
<div class="tarjeta-imagen {e['color']}"><svg width="64" height="64" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{e['icono']}"/></svg></div>
<div class="tarjeta-cuerpo"><span class="categoria {e['color']}">{esc(e.get('categoria', 'Artículo'))}</span>
<h3>{esc(e['titulo'])}</h3><p>{esc(e['resumen'])}</p><span class="meta">{fecha_corta(e['fecha'])}</span></div></a>"""


def fila_noticia(n):
    etiqueta = n["etiquetas"][0] if n["etiquetas"] else ""
    return (f'<a class="noticia" href="{n["url"]}"><span class="noticia-fecha">{n["fecha"].day} {MES_CORTO[n["fecha"].month - 1]}</span>'
            f'<span class="noticia-texto">{esc(n["titulo"])}</span>'
            + (f'<span class="etiqueta">{esc(etiqueta)}</span>' if etiqueta else "") + "</a>")


def tarjeta_prediccion(p):
    return f"""<a class="prediccion" href="/visor/#x-{esc(p['id'])}">
<div class="prediccion-cab"><span class="plazo">Plazo: {esc(p['horizonte_texto'])}</span><span>{esc(p.get('quien', ''))}</span></div>
<p>{esc(p['enunciado'])}</p><span class="estado estado-{slug(p.get('situacion', 'pendiente'))}">{esc(p.get('situacion', 'pendiente').capitalize())}</span></a>"""


def lateral(entradas, etiquetas, meses):
    recientes = "".join(f'<a href="{e["url"]}">{esc(e["titulo"])}</a>' for e in entradas[:5])
    nubes = "".join(f'<a class="etiqueta" href="/etiquetas/{slug(t)}/">{esc(t)}</a>'
                    for t, _ in sorted(etiquetas.items(), key=lambda x: (-len(x[1]), x[0]))[:14])
    archivo = "".join(f'<a href="/archivo/#{k}"><span>{esc(nombre)}</span><span class="tenue">{n}</span></a>'
                      for k, nombre, n in meses[:6])
    return f"""<section class="bloque"><h2 class="titulo-lateral">Actualizado recientemente</h2><div class="recientes">{recientes}</div></section>
<section class="bloque caja" id="calendario" aria-label="Calendario de entradas"><noscript>Activa JavaScript para ver el calendario.</noscript></section>
<section class="bloque"><h2 class="titulo-lateral">Etiquetas</h2><div class="nube">{nubes}</div><a class="mas" href="/etiquetas/">Todas las etiquetas →</a></section>
<section class="bloque"><h2 class="titulo-lateral">Archivo</h2><div class="archivo-lista">{archivo}</div></section>
<section class="bloque caja"><h2 class="titulo-serif">Explorar la base de conocimiento</h2><p class="texto-caja">Conceptos, experimentos, autores, normas y fuentes, enlazados entre sí, con el libro completo por capítulos.</p><a class="boton oro" href="/visor/">Abrir el visor →</a></section>
<section class="bloque caja suave"><h2 class="titulo-serif">Sigue a L'Allindiaor</h2><p>Recibe cada entrada nueva en tu lector de noticias. El boletín por correo llegará pronto.</p><a class="boton" href="/feed.xml">Suscribirse por RSS</a></section>"""


def cabecera_seccion(titulo, ver_url=None, ver_texto="Ver todos →", nivel="h2"):
    ver = f'<a class="ver" href="{ver_url}">{ver_texto}</a>' if ver_url else ""
    return f'<div class="cab-seccion"><{nivel} class="titulo-seccion">{esc(titulo)}</{nivel}>{ver}</div>'


# ---------------------------------------------------------------- construcción

def escribir(ruta_rel, contenido):
    destino = SALIDA / ruta_rel
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(contenido, encoding="utf-8")


def main():
    articulos = cargar_entradas("articulos")
    noticias = cargar_entradas("noticias")
    paginas = {p.stem: leer_md(p) for p in (RAIZ / "contenido" / "paginas").glob("*.md")}
    incidentes = sorted(cargar_datos("incidentes"), key=lambda i: i["fecha"], reverse=True)
    predicciones = cargar_datos("predicciones")
    todas = sorted(articulos + noticias, key=lambda e: e["fecha"], reverse=True)

    etiquetas = {}
    for e in todas:
        for t in e["etiquetas"]:
            etiquetas.setdefault(t, []).append(e)
    meses = {}
    for e in todas:
        meses.setdefault(e["fecha"].strftime("%Y-%m"), []).append(e)
    lista_meses = [(k, f"{MESES[int(k[5:]) - 1].capitalize()} {k[:4]}", len(v))
                   for k, v in sorted(meses.items(), reverse=True)]
    lat = lateral(todas, etiquetas, lista_meses)

    if SALIDA.exists():
        shutil.rmtree(SALIDA)
    shutil.copytree(RAIZ / "estatico", SALIDA)

    # Portada
    destacado = next((a for a in articulos if a.get("destacado")), articulos[0] if articulos else None)
    partes = []
    if destacado:
        figura = (LOGO.replace('width="40" height="40"', 'width="240" height="240"') if destacado.get("imagen") == "/logo.svg" else
                  f'<img src="{esc(destacado["imagen"])}" alt="">' if destacado.get("imagen") else
                  f'<svg width="120" height="120" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.2" aria-hidden="true"><path d="{destacado["icono"]}"/></svg>')
        partes.append(f"""<a class="destacado" href="{destacado['url']}">
<div class="destacado-imagen {destacado['color']}">{figura}</div>
<div class="destacado-texto"><div class="sobretitulo"><span class="marca-destacado">Destacado</span>{(' · ' + esc(destacado.get('categoria'))) if destacado.get('categoria') else ''}</div>
<h1 class="titulo-destacado">{esc(destacado['titulo'])}</h1><p>{esc(destacado['resumen'])}</p>
<div class="meta">Por {esc(CFG['autor'])} · {fecha_corta(destacado['fecha'])} · {destacado['minutos']} min de lectura</div></div></a>""")
    if noticias:
        partes.append('<section aria-labelledby="h-noticias">'
                      + cabecera_seccion("Últimas noticias", "/noticias/", "Todas las noticias →").replace('class="titulo-seccion"', 'class="titulo-seccion" id="h-noticias"')
                      + '<div class="lista-noticias">' + "".join(fila_noticia(n) for n in noticias[:5]) + "</div></section>")
    resto = [a for a in articulos if a is not destacado][:6]
    if resto:
        partes.append("<section>" + cabecera_seccion("Artículos recientes", "/articulos/")
                      + '<div class="tarjetas">' + "".join(tarjeta(a) for a in resto) + "</div></section>")
    pend = [p for p in predicciones if p.get("situacion", "pendiente") == "pendiente"][:3]
    if pend:
        partes.append("<section>" + cabecera_seccion("Predicciones en seguimiento", "/predicciones/", "Ver todas →")
                      + '<div class="predicciones">' + "".join(tarjeta_prediccion(p) for p in pend) + "</div></section>")
    escribir("index.html", pagina(None, "".join(partes), "/", lateral=lat))

    # Entradas individuales
    for e in todas:
        etq = "".join(f'<a class="etiqueta" href="/etiquetas/{slug(t)}/">{esc(t)}</a>' for t in e["etiquetas"])
        seccion = "Artículos" if e["tipo"] == "articulos" else "Noticias"
        cuerpo = f"""<article class="entrada">
<nav class="miga" aria-label="Ruta"><a href="/{e['tipo']}/">{seccion}</a>{(' · ' + esc(e['categoria'])) if e.get('categoria') else ''}</nav>
<h1 class="titulo-entrada">{esc(e['titulo'])}</h1>
{f'<p class="entradilla">{esc(e["resumen"])}</p>' if e['resumen'] else ''}
<div class="meta">Por {esc(CFG['autor'])} · <time datetime="{e['fecha'].isoformat()}">{fecha_larga(e['fecha'])}</time> · {e['minutos']} min de lectura</div>
<div class="prosa">{e['html']}</div>
<div class="nube pie-entrada">{etq}</div></article>"""
        escribir(f"{e['tipo']}/{e['slug']}/index.html",
                 pagina(e["titulo"], cuerpo, f"/{e['tipo']}/", e["resumen"], lateral=lat))

    # Listados
    escribir("articulos/index.html", pagina("Artículos",
             cabecera_seccion("Artículos", nivel="h1") + '<div class="tarjetas">' + "".join(tarjeta(a) for a in articulos) + "</div>",
             "/articulos/", lateral=lat))
    escribir("noticias/index.html", pagina("Noticias",
             cabecera_seccion("Noticias", nivel="h1") + '<div class="lista-noticias">' + "".join(fila_noticia(n) for n in noticias) + "</div>",
             "/noticias/", lateral=lat))

    inc = "".join(f"""<a class="incidente" href="/visor/#i-{esc(i['id'])}"><span class="noticia-fecha">{esc(i['fecha_texto'])}</span>
<span><strong>{esc(i['nombre'])}</strong><span class="tenue bloque-texto">{esc(i['resumen'])}</span></span></a>""" for i in incidentes)
    escribir("incidentes/index.html", pagina("Incidentes",
             cabecera_seccion("Incidentes", nivel="h1")
             + '<p class="intro">Casos reales en los que un sistema de IA causó o estuvo a punto de causar daños. Cada uno abre su ficha completa, con fuentes, en la base de conocimiento.</p>'
             + f'<div class="lista-incidentes">{inc}</div>', "/incidentes/", lateral=lat))
    escribir("predicciones/index.html", pagina("Predicciones",
             cabecera_seccion("Predicciones", nivel="h1")
             + '<p class="intro">Qué se ha predicho sobre la IA, quién y para cuándo. Las revisamos cuando vence el plazo.</p>'
             + '<div class="predicciones">' + "".join(tarjeta_prediccion(p) for p in predicciones) + "</div>",
             "/predicciones/", lateral=lat))

    # Etiquetas y archivo
    for t, es in etiquetas.items():
        escribir(f"etiquetas/{slug(t)}/index.html", pagina(f"Etiqueta: {t}",
                 cabecera_seccion(f"Etiqueta: {t}", "/etiquetas/", "Todas las etiquetas →", nivel="h1")
                 + '<div class="lista-noticias">' + "".join(fila_noticia(e) for e in es) + "</div>", "", lateral=lat))
    escribir("etiquetas/index.html", pagina("Etiquetas",
             cabecera_seccion("Etiquetas", nivel="h1") + '<div class="nube grande">'
             + "".join(f'<a class="etiqueta" href="/etiquetas/{slug(t)}/">{esc(t)} <span class="tenue">{len(es)}</span></a>'
                       for t, es in sorted(etiquetas.items())) + "</div>", "", lateral=lat))
    arch = "".join(f'<section id="{k}"><h2 class="titulo-seccion">{esc(nombre)}</h2><div class="lista-noticias">'
                   + "".join(fila_noticia(e) for e in meses[k]) + "</div></section>" for k, nombre, _ in lista_meses)
    escribir("archivo/index.html", pagina("Archivo", cabecera_seccion("Archivo", nivel="h1") + arch, "", lateral=lat))

    # Páginas sueltas
    for nombre, (meta, cuerpo) in paginas.items():
        escribir(f"{nombre}/index.html", pagina(meta.get("titulo", nombre),
                 f'<article class="entrada"><h1 class="titulo-entrada">{esc(meta.get("titulo", nombre))}</h1><div class="prosa">{md_a_html(cuerpo)}</div></article>',
                 f"/{nombre}/", meta.get("resumen"), lateral=lat))

    # Buscador
    escribir("buscar/index.html", pagina("Buscar", """<h1 class="titulo-seccion">Buscar</h1>
<label class="etiqueta-campo" for="q">Qué buscas</label><input id="q" class="campo" type="search" autocomplete="off" placeholder="Por ejemplo: interpretabilidad">
<div id="resultados" class="lista-noticias" aria-live="polite"></div>""", "", lateral=lat))
    indice = [{"t": e["titulo"], "u": e["url"], "r": e["resumen"], "f": fecha_corta(e["fecha"]),
               "e": e["etiquetas"], "x": texto_plano(e["html"])[:3000]} for e in todas]
    indice += [{"t": i["nombre"], "u": f"/visor/#i-{i['id']}", "r": i["resumen"], "f": i["fecha_texto"], "e": ["incidente"], "x": ""} for i in incidentes]
    escribir("indice-busqueda.json", json.dumps(indice, ensure_ascii=False))
    escribir("entradas.json", json.dumps([{"f": e["fecha"].isoformat(), "t": e["titulo"], "u": e["url"]} for e in todas], ensure_ascii=False))

    # RSS
    items = "".join(f"""<item><title>{esc(e['titulo'])}</title><link>{CFG['url']}{e['url']}</link><guid>{CFG['url']}{e['url']}</guid>
<pubDate>{dt.datetime.combine(e['fecha'], dt.time(8)).strftime('%a, %d %b %Y %H:%M:%S +0000')}</pubDate><description>{esc(e['resumen'])}</description></item>""" for e in todas[:30])
    escribir("feed.xml", f"""<?xml version="1.0" encoding="utf-8"?>
<rss version="2.0"><channel><title>{esc(CFG['titulo'])}</title><link>{CFG['url']}/</link>
<description>{esc(CFG['descripcion'])}</description><language>es</language>{items}</channel></rss>
""")
    escribir("404.html", pagina("Página no encontrada", '<h1 class="titulo-seccion">Esta página no existe</h1><p>Vuelve a la <a href="/">portada</a> o usa el <a href="/buscar/">buscador</a>.</p>', "", lateral=lat))

    print(f"Correcto. {len(articulos)} artículos, {len(noticias)} noticias, {len(incidentes)} incidentes, "
          f"{len(predicciones)} predicciones → {SALIDA.relative_to(RAIZ)}/")


if __name__ == "__main__":
    main()
