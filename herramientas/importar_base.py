#!/usr/bin/env python3
"""Trae al blog lo que se publica desde la base de conocimiento.

Uso (desde la carpeta del blog):
    python herramientas/importar_base.py RUTA_A_IA_WARNING

Copia:
  - incidentes y predicciones (solo los datos de la ficha) → datos/*.json
  - visor.html → estatico/visor/index.html
  - figuras SVG → estatico/figuras/
No copia nada más: ni claude/, ni herramientas/, ni los .md de la base.
"""
import json, pathlib, re, shutil, sys
import yaml

MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto",
         "septiembre", "octubre", "noviembre", "diciembre"]
MES_CORTO = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"]

# El visor se genera en la base con el nombre interno del proyecto; en el blog lleva el nombre público
# y no muestra rutas internas.
CAMBIOS_VISOR = [
    ("<title>IA Warning · Visor</title>", "<title>Base de conocimiento · L'Allindiaor</title>"),
    ('<button class="brand" data-portada="1">IA Warning</button>', '<button class="brand" data-portada="1">L&#39;Allindiaor</button>'),
    ('<h1 id="dtit">IA Warning</h1>', '<h1 id="dtit">La base de L&#39;Allindiaor</h1>'),
    ("<footer>Proyecto IA WARNING · carpeta EN MARCHA/IA_WARNING · visor generado con visor/construir.py</footer>",
     '<footer>L&#39;Allindiaor · <a href="/">Volver al blog</a> · Contenido bajo licencia CC BY 4.0</footer>'),
    # Estadísticas de visitas sin cookies (GoatCounter), como en el resto del blog.
    ("</head>", '<script data-goatcounter="https://allindiaor.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script></head>'),
]

def front(ruta):
    m = re.match(r"^---\s*\n(.*?)\n---", ruta.read_text(encoding="utf-8"), re.S)
    return yaml.safe_load(m.group(1)) if m else {}

def texto_fecha(f, largo=False):
    f = str(f or "")
    if re.fullmatch(r"\d{4}-\d{2}(-\d{2})?", f):
        m = int(f[5:7]) - 1
        return f"{(MESES if largo else MES_CORTO)[m]} {f[:4]}"
    return f

def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    base = pathlib.Path(sys.argv[1]).resolve()
    con = base / "conocimiento"
    blog = pathlib.Path(__file__).resolve().parent.parent
    inc = []
    for r in sorted((con / "incidentes").glob("*.md")):
        d = front(r)
        inc.append({"id": d["id"], "nombre": d["nombre"], "resumen": d.get("resumen", ""),
                    "fecha": str(d.get("fecha", "")), "fecha_texto": texto_fecha(d.get("fecha"))})
    pre = []
    for r in sorted((con / "predicciones").glob("*.md")):
        d = front(r)
        pre.append({"id": d["id"], "enunciado": d["enunciado"], "quien": d.get("quien", ""),
                    "fecha": str(d.get("fecha", "")), "horizonte": str(d.get("horizonte", "")),
                    "horizonte_texto": texto_fecha(d.get("horizonte"), largo=True) or "sin fecha",
                    "situacion": d.get("situacion", "pendiente")})
    pre.sort(key=lambda p: p["horizonte"] or "9999")
    (blog / "datos").mkdir(exist_ok=True)
    for nombre, datos in (("incidentes", inc), ("predicciones", pre)):
        (blog / "datos" / f"{nombre}.json").write_text(json.dumps(datos, ensure_ascii=False, indent=1), encoding="utf-8")
    visor = base / "visor.html"
    if visor.exists():
        (blog / "estatico" / "visor").mkdir(parents=True, exist_ok=True)
        html = visor.read_text(encoding="utf-8")
        for viejo, nuevo in CAMBIOS_VISOR:
            html = html.replace(viejo, nuevo)
        (blog / "estatico" / "visor" / "index.html").write_text(html, encoding="utf-8")
    figs = blog / "estatico" / "figuras"
    figs.mkdir(parents=True, exist_ok=True)
    n = 0
    for svg in (con / "figuras").glob("*.svg"):
        shutil.copy2(svg, figs / svg.name); n += 1
    print(f"Correcto. {len(inc)} incidentes, {len(pre)} predicciones, {n} figuras"
          + (", visor copiado." if visor.exists() else ", sin visor.html."))

if __name__ == "__main__":
    main()
