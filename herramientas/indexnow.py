#!/usr/bin/env python3
"""Compara las huellas de contenido (huellas.json) con las publicadas y avisa a IndexNow (Bing, Yandex…)
de las páginas nuevas o cambiadas.

Uso:  python herramientas/indexnow.py HUELLAS_ANTERIORES HUELLAS_NUEVAS  -> imprime las URL que han cambiado
      python herramientas/indexnow.py --enviar ARCHIVO_CON_URLS         -> las envía a IndexNow
"""
import json
import pathlib
import sys
import urllib.request

import yaml

RAIZ = pathlib.Path(__file__).resolve().parent.parent
CFG = yaml.safe_load((RAIZ / "sitio.yaml").read_text(encoding="utf-8"))


def leer(ruta):
    p = pathlib.Path(ruta)
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        return None


def cambios(anterior, nuevo):
    viejo, nuevo = leer(anterior), leer(nuevo) or {}
    if viejo is None:  # primera vez o huellas no disponibles: solo la portada, para no avisar de todo de golpe
        return [CFG["url"].rstrip("/") + "/"] if nuevo else []
    return sorted(u for u, h in nuevo.items() if viejo.get(u) != h)


def enviar(urls):
    if not urls:
        print("IndexNow: nada nuevo que avisar.")
        return
    host = CFG["url"].split("//", 1)[1].rstrip("/")
    datos = {"host": host, "key": CFG["indexnow_clave"],
             "keyLocation": f"{CFG['url'].rstrip('/')}/{CFG['indexnow_clave']}.txt", "urlList": urls[:10000]}
    pet = urllib.request.Request("https://api.indexnow.org/indexnow", data=json.dumps(datos).encode(),
                                 headers={"Content-Type": "application/json; charset=utf-8"})
    try:
        with urllib.request.urlopen(pet, timeout=30) as r:
            print(f"IndexNow: {len(urls)} URL enviadas (respuesta {r.status}).")
    except Exception as e:  # un fallo aquí no debe romper la publicación
        print(f"IndexNow: no se pudo avisar ({e}).")


if __name__ == "__main__":
    if sys.argv[1] == "--enviar":
        enviar([l.strip() for l in pathlib.Path(sys.argv[2]).read_text().splitlines() if l.strip()])
    else:
        print("\n".join(cambios(sys.argv[1], sys.argv[2])))
