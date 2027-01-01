"""Sección «Ataques a infraestructuras» (/infraestructuras/), a partir de datos/infraestructuras.yaml."""
import calendar
import datetime as dt
import html
import itertools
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
DIAS = ["lun", "mar", "mié", "jue", "vie", "sáb", "dom"]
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
    casos.sort(key=lambda c: (-c["fecha"].toordinal(), list(ESTADOS).index(c["estado"])))  # el mismo día, primero los ataques con IA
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


def n_casos(n):
    return f"{n} caso" + ("" if n == 1 else "s")


def atributo_sectores(c):
    return f'data-sectores="{" ".join(c.get("sectores", []))}"'


def marca(c):
    return f'<i class="marca-caso mc-{c["estado"]}" {atributo_sectores(c)}></i>'


def meses_calendario(casos, hoy):
    """Meses seguidos hasta hoy. Si hay un hueco de más de tres meses sin casos, el calendario empieza después (lo anterior queda en la lista)."""
    con_casos = {c["fecha"].year * 12 + c["fecha"].month - 1 for c in casos}
    ultimo = max(con_casos | {hoy.year * 12 + hoy.month - 1})
    primero = ultimo
    for m in sorted(con_casos, reverse=True):
        if primero - m > 4:
            break
        primero = min(primero, m)
    return [divmod(m, 12) for m in range(primero, ultimo + 1)]


def calendario(casos, hoy):
    meses = []
    for ano, m0 in meses_calendario(casos, hoy):
        del_mes = [c for c in casos if (c["fecha"].year, c["fecha"].month) == (ano, m0 + 1)]
        celdas = ['<span class="dia-sem" aria-hidden="true">' + d + "</span>" for d in "LMXJVSD"]
        celdas += ["<span></span>"] * dt.date(ano, m0 + 1, 1).weekday()
        for d in range(1, calendar.monthrange(ano, m0 + 1)[1] + 1):
            f = dt.date(ano, m0 + 1, d)
            lista = [c for c in del_mes if c["fecha"] == f and not c.get("solo_mes")]
            clase = "ci-dia" + (" ci-hoy" if f == hoy else "")
            if lista:
                celdas.append(f'<a class="{clase} ci-con" href="#dia-{f}" title="{esc(" · ".join(c["titulo"] for c in lista))}" '
                              f'aria-label="{d} de {MESES[m0]}: {n_casos(len(lista))}"><b>{d}</b>'
                              f'<span class="ci-marcas">{"".join(marca(c) for c in lista)}</span></a>')
            else:
                celdas.append(f'<span class="{clase}"><b>{d}</b></span>')
        sin_dia = [c for c in del_mes if c.get("solo_mes")]
        pie = (f'<a class="ci-sin-dia" href="#mes-{ano}-{m0 + 1:02d}-sin-dia">{"".join(marca(c) for c in sin_dia)} Sin día exacto</a>' if sin_dia else "")
        meses.append(f'<div class="ci-mes"><h3>{MESES[m0].capitalize()} de {ano} <span class="ci-total" data-total>{n_casos(len(del_mes)) if del_mes else "sin casos"}</span></h3>'
                     f'<div class="ci-rejilla">{"".join(celdas)}</div>{pie}</div>')
    leyenda = "".join(f'<span><i class="marca-caso mc-{e}"></i> {v[0]}</span>' for e, v in ESTADOS.items())
    return ('<section class="cal-infra" aria-labelledby="cal-infra-t"><div class="ci-cab"><h2 id="cal-infra-t" class="titulo-seccion">Día a día</h2>'
            '<div class="ci-botones" hidden><button type="button" class="boton-icono" data-mover="-1" aria-label="Meses anteriores">‹</button>'
            '<button type="button" class="boton-icono" data-mover="1" aria-label="Meses siguientes">›</button></div></div>'
            f'<div class="ci-leyenda">{leyenda}</div><div class="ci-meses" tabindex="0" role="group" aria-label="Calendario por meses">{"".join(meses)}</div>'
            '<p class="cal-nota">Cada marca es un caso; pulsa un día para ver qué pasó. La fecha es la del ataque o, si no se sabe, la del día en que se conoció. '
            'El registro empezó el 20 de diciembre de 2026: lo anterior está menos completo, así que más marcas no siempre significa más ataques.</p></section>')


def caso_lista(c):
    meta = " · ".join(esc(x) for x in [c.get("pais", "")] + [SECTORES[s] for s in c.get("sectores", [])] if x)
    return (f'<a class="caso-dia" href="{c["url"]}" {atributo_sectores(c)}><span class="caso-cab">{marca(c)}{sello(c)}</span>'
            f'<strong>{esc(c["titulo"])}</strong><span class="caso-meta">{meta}</span></a>')


def lista_por_fecha(casos):
    meses = []
    for (ano, mes), grupo in itertools.groupby(casos, key=lambda c: (c["fecha"].year, c["fecha"].month)):
        grupo = list(grupo)
        dias = []
        con_dia = [c for c in grupo if not c.get("solo_mes")]
        for f, lista in itertools.groupby(con_dia, key=lambda c: c["fecha"]):
            dias.append(f'<div class="dia-infra" id="dia-{f}"><div class="dia-fecha"><strong>{f.day}</strong><span>{DIAS[f.weekday()]}</span></div>'
                        f'<div class="dia-casos">{"".join(caso_lista(c) for c in lista)}</div></div>')
        sin_dia = [c for c in grupo if c.get("solo_mes")]
        if sin_dia:
            dias.append(f'<div class="dia-infra" id="mes-{ano}-{mes:02d}-sin-dia"><div class="dia-fecha"><span>Sin día exacto</span></div>'
                        f'<div class="dia-casos">{"".join(caso_lista(c) for c in sin_dia)}</div></div>')
        meses.append(f'<details class="mes-infra"{" open" if len(meses) < 2 else ""}><summary>{MESES[mes - 1].capitalize()} de {ano} '
                     f'<span data-total>{n_casos(len(grupo))}</span></summary>{"".join(dias)}</details>')
    return "".join(meses)


def resumen_portada(casos):
    if not casos:
        return ""
    filas = "".join(f'<a class="noticia" href="{c["url"]}"><span class="noticia-fecha">{c["fecha"].day} {MESES[c["fecha"].month - 1][:3]}</span>'
                    f'<span class="noticia-texto">{esc(c["titulo"])}</span>{sello(c)}</a>' for c in casos[:3])
    return marcador(casos) + f'<div class="lista-noticias">{filas}</div>'


def construir(casos, escribir, pagina, cabecera_seccion, md_a_html, lateral, hoy):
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
              + f'<div class="panel-pred">{marcador(casos)}</div><div class="registro-infra">' + filtro + calendario(casos, hoy)
              + '<div class="vistas-infra" role="group" aria-label="Ordenar los casos" hidden>'
              '<button type="button" data-vista="fecha" aria-pressed="true">Por fecha</button>'
              '<button type="button" data-vista="tipo" aria-pressed="false">Por tipo de caso</button></div>'
              + f'<div id="vista-fecha">{lista_por_fecha(casos)}</div><div id="vista-tipo">{"".join(bloques)}</div></div>')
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
