"""Sección «Retos y logros de la IA» (/retos/), a partir de datos/retos.yaml."""
import datetime as dt
import html
import re

import yaml

ESTADOS = {  # estado -> (sello, clase de color, título del bloque)
    "logrado": ("Logrado", "ok", "Logros"),
    "revision": ("En revisión", "duda", "En revisión"),
    "abierto": ("Abierto", "pend", "Retos abiertos"),
}
INTRO_BLOQUE = {
    "logrado": "Hitos comprobados: lo que la IA ya ha conseguido y nadie discute.",
    "revision": "Resultados que un ordenador ha comprobado, pero que los matemáticos todavía no entienden ni aceptan del todo.",
    "abierto": "Problemas que siguen sin resolver, con lo que la IA ha intentado hasta ahora.",
}
# Los siete problemas del Milenio (Instituto Clay, 2000). Poincaré lo resolvió Perelman sin IA.
MILENIO = [("Poincaré", None), ("P frente a NP", "p-np"), ("Hodge", "hodge"), ("Riemann", "riemann"),
           ("Yang–Mills", "yang-mills"), ("Navier–Stokes", "navier-stokes"), ("Birch y Swinnerton-Dyer", "bsd")]
MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio",
         "agosto", "septiembre", "octubre", "noviembre", "diciembre"]


def esc(t):
    return html.escape(str(t), quote=True)


def fecha_larga(f):
    return f"{f.day} de {MESES[f.month - 1]} de {f.year}" if isinstance(f, dt.date) else str(f)


def mes_anio(f):
    return f"{MESES[f.month - 1]} de {f.year}" if isinstance(f, dt.date) else str(f)


def cargar(raiz):
    ruta = raiz / "datos" / "retos.yaml"
    if not ruta.exists():
        return []
    retos = yaml.safe_load(ruta.read_text(encoding="utf-8")) or []
    for r in retos:
        if r.get("estado") not in ESTADOS:
            raise SystemExit(f"Estado no válido en datos/retos.yaml ({r.get('id')}): {r.get('estado')!r}")
        r["url"] = f"/retos/{r['id']}/"
    return retos


def sello(r):
    t, c, _ = ESTADOS[r["estado"]]
    return f'<span class="sello s-{c}">{t}</span>'


def cuando(r):
    if r["estado"] == "abierto":
        return f"Planteado en {r['planteado']}" if r.get("planteado") else ""
    return mes_anio(r["fecha"]).capitalize() if r.get("fecha") else ""


def marcador(retos):
    cuenta = {e: sum(1 for r in retos if r["estado"] == e) for e in ESTADOS}
    textos = {"logrado": "logros", "revision": "en revisión", "abierto": "retos abiertos"}
    return '<div class="marcador marcador-3">' + "".join(
        f'<a class="marca-pred m-{ESTADOS[e][1]}" href="/retos/#{e}"><strong>{cuenta[e]}</strong><span>{textos[e]}</span></a>'
        for e in ESTADOS) + "</div>"


def tarjeta(r):
    meta = " · ".join(x for x in (esc(r.get("quien", "")), esc(cuando(r))) if x)
    mil = '<span class="milenio">Problema del Milenio</span>' if r.get("milenio") else ""
    return (f'<a class="reto r-{ESTADOS[r["estado"]][1]}" href="{r["url"]}">'
            f'<div class="reto-cab">{sello(r)}{mil}</div>'
            f'<h3>{esc(r["titulo"])}</h3><p>{esc(r["resumen"])}</p>'
            f'<span class="reto-pie">{meta}</span></a>')


def cronologia(retos):
    filas = sorted((r for r in retos if r["estado"] != "abierto" and isinstance(r.get("fecha"), dt.date)),
                   key=lambda r: r["fecha"])
    return '<ol class="crono-retos">' + "".join(
        f'<li class="c-{ESTADOS[r["estado"]][1]}"><span class="crono-fecha">{r["fecha"].year}</span>'
        f'<a href="{r["url"]}">{esc(r["titulo"])}</a> {sello(r)}</li>' for r in filas) + "</ol>"


def tabla_milenio(retos):
    por_id = {r["id"]: r for r in retos}
    celdas = []
    for nombre, rid in MILENIO:
        r = por_id.get(rid)
        if r is None:
            celdas.append(f'<div class="mil m-ok"><strong>{nombre}</strong><span>Resuelto por Perelman (2003), sin IA</span></div>')
        else:
            t, c, _ = ESTADOS[r["estado"]]
            celdas.append(f'<a class="mil m-{c}" href="{r["url"]}"><strong>{nombre}</strong><span>{t}</span></a>')
    return ('<section class="milenio-bloque"><h2 class="titulo-seccion">Los siete problemas del Milenio</h2>'
            '<p class="intro">En el año 2000, el Instituto Clay ofreció un millón de dólares por cada uno de siete grandes problemas de las matemáticas. '
            'Así están hoy.</p><div class="milenio-rejilla">' + "".join(celdas) + "</div></section>")


def resumen_portada(retos):
    """Bloque pequeño para la portada: marcador y los tres últimos movimientos."""
    if not retos:
        return ""
    ultimos = sorted((r for r in retos if isinstance(r.get("fecha"), dt.date)), key=lambda r: r["fecha"], reverse=True)[:3]
    filas = "".join(f'<a class="noticia" href="{r["url"]}"><span class="noticia-fecha">{r["fecha"].day} {MESES[r["fecha"].month - 1][:3]}</span>'
                    f'<span class="noticia-texto">{esc(r["titulo"])}</span>{sello(r)}</a>' for r in ultimos)
    return marcador(retos) + f'<div class="lista-noticias">{filas}</div>'


def construir(retos, escribir, pagina, cabecera_seccion, md_a_html, lateral):
    """Escribe /retos/ y una página por elemento. Devuelve entradas para el índice de búsqueda."""
    if not retos:
        return []
    bloques = []
    for e, (_, c, titulo) in ESTADOS.items():
        grupo = [r for r in retos if r["estado"] == e]  # revisión y abiertos: en el orden del YAML
        if e == "logrado":
            grupo.sort(key=lambda r: r.get("fecha") or dt.date(1900, 1, 1), reverse=True)
        if grupo:
            bloques.append(f'<section id="{e}" class="bloque-retos"><h2 class="titulo-seccion">{titulo}</h2>'
                           f'<p class="intro">{INTRO_BLOQUE[e]}</p><div class="retos">' + "".join(tarjeta(r) for r in grupo) + "</div></section>")
    cuerpo = (cabecera_seccion("Retos y logros de la IA", nivel="h1")
              + '<p class="entradilla">Qué ha conseguido ya la inteligencia artificial, qué afirma haber conseguido y qué sigue fuera de su alcance. '
              'Separamos con cuidado lo comprobado de lo que solo se reclama: en 2026, la frontera entre las dos cosas se ha vuelto muy fina.</p>'
              + f'<div class="panel-pred">{marcador(retos)}<h2 class="titulo-lateral">Cronología</h2>{cronologia(retos)}'
              '<p class="leyenda">Verde: logro comprobado. Ámbar: comprobado por ordenador, pendiente de revisión humana.</p></div>'
              + "".join(bloques[:2]) + tabla_milenio(retos) + "".join(bloques[2:]))
    escribir("retos/index.html", pagina("Retos y logros de la IA", cuerpo, "/retos/",
                                         "Marcador de lo que la IA ha logrado, lo que está en revisión y los grandes retos abiertos, como la hipótesis de Riemann.",
                                         lateral=lateral))
    indice = []
    rotulos = {"logrado": ("En qué consistía", "Qué hizo la IA", "Matices"),
               "revision": ("En qué consiste", "Qué ha hecho la IA", "Qué falta"),
               "abierto": ("En qué consiste", "Qué ha intentado la IA", "Qué falta")}
    for r in retos:
        r1, r2, r3 = rotulos[r["estado"]]
        partes = [f"<h2>{r1}</h2>" + md_a_html(r.get("que_es", ""))]
        if r.get("que_paso"):
            partes.append(f"<h2>{r2}</h2>" + md_a_html(r["que_paso"]))
        if r.get("que_falta"):
            partes.append(f"<h2>{r3}</h2>" + md_a_html(r["que_falta"]))
        fuentes = "".join(f'<li><a href="{esc(f["url"])}" rel="noopener">{esc(f["titulo"])}</a></li>' for f in r.get("fuentes", []))
        if fuentes:
            partes.append(f"<h2>Fuentes</h2><ul>{fuentes}</ul>")
        revisado = f'<p class="tenue">Revisado el {fecha_larga(r["revisado"])}.</p>' if r.get("revisado") else ""
        meta = " · ".join(x for x in (esc(r.get("quien", "")),
                                      esc(fecha_larga(r["fecha"])) if isinstance(r.get("fecha"), dt.date) and r["estado"] != "abierto" else esc(cuando(r))) if x)
        cuerpo = (f'<article class="entrada"><nav class="miga" aria-label="Ruta"><a href="/retos/">Retos y logros</a>'
                  f'{" · Problema del Milenio" if r.get("milenio") else ""}</nav>'
                  f'<h1 class="titulo-entrada">{esc(r["titulo"])}</h1><p class="entradilla">{esc(r["resumen"])}</p>'
                  f'<div class="meta">{sello(r)} {meta}</div><div class="prosa">{"".join(partes)}{revisado}'
                  f'<p><a href="/retos/">← Volver a Retos y logros</a></p></div></article>')
        escribir(f"retos/{r['id']}/index.html", pagina(r["titulo"], cuerpo, "/retos/", r["resumen"], lateral=lateral))
        texto = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", "".join(partes))).strip()
        indice.append({"t": r["titulo"], "u": r["url"], "r": r["resumen"], "f": cuando(r), "e": ["retos y logros"], "x": texto[:3000]})
    return indice
