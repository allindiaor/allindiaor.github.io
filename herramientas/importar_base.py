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
        shutil.copy2(visor, blog / "estatico" / "visor" / "index.html")
    figs = blog / "estatico" / "figuras"
    figs.mkdir(parents=True, exist_ok=True)
    n = 0
    for svg in (con / "figuras").glob("*.svg"):
        shutil.copy2(svg, figs / svg.name); n += 1
    print(f"Correcto. {len(inc)} incidentes, {len(pre)} predicciones, {n} figuras"
          + (", visor copiado." if visor.exists() else ", sin visor.html."))

if __name__ == "__main__":
    main()
