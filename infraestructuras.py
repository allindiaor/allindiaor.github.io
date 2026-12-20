"""Sección «Ataques a infraestructuras» (/infraestructuras/), a partir de datos/infraestructuras.yaml."""
import datetime as dt
import html
import re

import yaml

ESTADOS = {  # estado -> (sello, clase de color, título del bloque, texto del marcador)
    "ia": ("Ataque con IA", "ko", "Ataques reales con IA", "ataques con IA"),
    "laboratorio": ("Laboratorio", "duda", "Demostrado en laboratorio", "en laboratorio"),
    "sin-ia": ("Sin IA demostrada", "gris", "Ataques reales sin IA demostrada", "sin IA demostrada"),
    "aviso": ("Aviso", "pend", "Avisos y previsiones oficiales", "avisos"),
}
INTRO = {
    "ia": "Casos en los que una autoridad o la empresa investigadora confirma que se usó IA contra servicios reales.",
    "laboratorio": "Lo que la IA ha conseguido en pruebas controladas, sin víctimas. Mide lo que ya podría hacer.",
    "sin-ia": "Ataques reales a infraestructuras en los que no consta el uso de IA. Muestran el daño posible y los puntos débiles.",
    "aviso": "Lo que prevén o advierten agencias de ciberseguridad, supervisores y los propios sectores.",
}
SECTORES = {"agua": "Agua", "energia": "Energía", "finanzas": "Finanzas", "sanidad": "Sanidad",
            "transporte": "Transporte", "telecomunicaciones": "Telecomunicaciones", "alimentacion": "Alimentación",
            "administracion": "Administración", "industria": "Industria"}
MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio",
         "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
ARTICULO = "/articulos/infraestructuras-criticas/"


def esc(t):
    return html.escape(str(t), quote=True)


def fecha_txt(c, larga=False):
    f = c["fecha"]
    if larga and not c.get("solo_mes"):
        return f"{f.day} de {MESES[f.month - 1]} de {f.year}"
    return f"{MESES[f.month - 1]} de {f.year}"


def cargar(raiz):
    ruta = raiz / "datos" / "infraestructuras.yaml"
    if not ruta.exists():
        return []
    casos = yaml.safe_load(ruta.read_text(encoding="utf-8")) or []
    for c in casos:
        if c.get("estado") not in ESTADOS:
            raise SystemExit(f"Estado no válido en datos/infraestructuras.yaml ({c.get('id')}): {c.get('estado')!r}")
        malos = [s for s in c.get("sectores", []) if s not in SECTORES]
        if malos or not isinstance(c.get("fecha"), dt.date):
            raise SystemExit(f"Sector o fecha no válidos en datos/infraestructuras.yaml ({c.get('id')}): {malos or c.get('fecha')!r}")
        c["url"] = f"/infraestructuras/{c['id']}/"
    casos.sort(key=lambda c: c["fecha"], reverse=True)
    return casos


def sello(c):
    t, k, _, _ = ESTADOS[c["estado"]]
    return f'<span class="sello s-{k}">{t}</span>'


def chips(c):
    return "".join(f'<span class="chip-sector">{SECTORES[s]}</span>' for s in c.get("sectores", []))


def marcador(casos):
    cuenta = {e: sum(1 for c in casos if c["estado"] == e) for e in ESTADOS}
    return '<div class="marcador marcador-4">' + "".join(
        f'<a class="marca-pred m-{v[1]}" href="/infraestructuras/#{e}"><strong>{cuenta[e]}</strong><span>{v[3]}</span></a>'
        for e, v in ESTADOS.items()) + "</div>"


def tarjeta(c):
    meta = " · ".join(esc(x) for x in (c.get("pais", ""), fecha_txt(c)) if x)
    return (f'<a class="reto r-{ESTADOS[c["estado"]][1]}" href="{c["url"]}" data-sectores="{" ".join(c.get("sectores", []))}">'
            f'<div class="reto-cab">{sello(c)}{chips(c)}</div>'
            f'<h3>{esc(c["titulo"])}</h3><p>{esc(c["resumen"])}</p>'
            f'<span class="reto-pie">{meta}</span></a>')


def resumen_portada(casos):
    if not casos:
        return ""
    filas = "".join(f'<a class="noticia" href="{c["url"]}"><span class="noticia-fecha">{c["fecha"].day} {MESES[c["fecha"].month - 1][:3]}</span>'
                    f'<span class="noticia-texto">{esc(c["titulo"])}</span>{sello(c)}</a>' for c in casos[:3])
    return marcador(casos) + f'<div class="lista-noticias">{filas}</div>'


def construir(casos, escribir, pagina, cabecera_seccion, md_a_html, lateral):
    if not casos:
        return []
    usados = [s for s in SECTORES if any(s in c.get("sectores", []) for c in casos)]
    filtro = ('<div class="filtro-sectores" role="group" aria-label="Filtrar por sector">'
              '<button type="button" class="chip-filtro activo" data-sector="">Todos</button>'
              + "".join(f'<button type="button" class="chip-filtro" data-sector="{s}">{SECTORES[s]}</button>' for s in usados) + "</div>")
    bloques = []
    for e, (_, k, titulo, _) in ESTADOS.items():
        grupo = [c for c in casos if c["estado"] == e]
        if grupo:
            bloques.append(f'<section id="{e}" class="bloque-retos bloque-infra"><h2 class="titulo-seccion">{titulo}</h2>'
                           f'<p class="intro">{INTRO[e]}</p><div class="retos">' + "".join(tarjeta(c) for c in grupo) + "</div></section>")
    cuerpo = (cabecera_seccion("Ataques a infraestructuras", nivel="h1")
              + '<p class="entradilla">Registro de ataques a servicios esenciales (agua, energía, finanzas, sanidad, transporte, telecomunicaciones, alimentación) '
              'en los que interviene o podría intervenir la inteligencia artificial. Cada caso lleva un sello que separa lo confirmado de lo demostrado en laboratorio, '
              f'lo que no tiene IA demostrada y lo que solo se prevé. La explicación de fondo está en el artículo <a href="{ARTICULO}">¿Puede una IA apagar la luz?</a></p>'
              + f'<div class="panel-pred">{marcador(casos)}</div>' + filtro + "".join(bloques))
    escribir("infraestructuras/index.html", pagina("Ataques a infraestructuras", cuerpo, "/infraestructuras/",
                                                   "Registro de ataques con IA a infraestructuras críticas (agua, energía, finanzas, sanidad, transporte), separando lo confirmado de lo demostrado en laboratorio y lo previsto.",
                                                   lateral=lateral))
    indice = []
    for c in casos:
        partes = ["<h2>Qué pasó</h2>" + md_a_html(c.get("que_paso", ""))]
        if c.get("por_que_importa"):
            partes.append("<h2>Por qué importa</h2>" + md_a_html(c["por_que_importa"]))
        fuentes = "".join(f'<li><a href="{esc(f["url"])}" rel="noopener">{esc(f["titulo"])}</a></li>' for f in c.get("fuentes", []))
        if fuentes:
            partes.append(f"<h2>Fuentes</h2><ul>{fuentes}</ul>")
        meta = " · ".join(esc(x) for x in (c.get("quien", ""), c.get("pais", ""), fecha_txt(c, larga=True)) if x)
        cuerpo = (f'<article class="entrada"><nav class="miga" aria-label="Ruta"><a href="/infraestructuras/">Ataques a infraestructuras</a></nav>'
                  f'<h1 class="titulo-entrada">{esc(c["titulo"])}</h1><p class="entradilla">{esc(c["resumen"])}</p>'
                  f'<div class="meta">{sello(c)} {chips(c)} {meta}</div><div class="prosa">{"".join(partes)}'
                  f'<p>Contexto: <a href="{ARTICULO}">¿Puede una IA apagar la luz?</a> · <a href="/infraestructuras/">← Volver al registro</a></p></div></article>')
        escribir(f"infraestructuras/{c['id']}/index.html", pagina(c["titulo"], cuerpo, "/infraestructuras/", c["resumen"], lateral=lateral))
        texto = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", "".join(partes))).strip()
        indice.append({"t": c["titulo"], "u": c["url"], "r": c["resumen"], "f": fecha_txt(c), "e": ["infraestructuras"], "x": texto[:3000]})
    return indice
