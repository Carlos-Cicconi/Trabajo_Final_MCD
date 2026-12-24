#!/usr/bin/env python3
"""
Geolocaliza las ofertas del ranking y marca cuáles sirven según modalidad y
distancia a Rosario. Solo para la rama `operativa` (búsqueda de empleo): no
modifica el puntaje de afinidad.

    python src/matching/geolocalizar.py [--max-km 70]

Salida: outputs/rankings/ranking_geolocalizado.csv
Las coordenadas salen de Nominatim (OpenStreetMap) y se guardan en
data/geo/geocache.json, así cada ubicación se consulta una sola vez.
"""
import argparse
import json
import math
import re
import time
from pathlib import Path

import pandas as pd
import requests

RAIZ = Path(__file__).resolve().parents[2]
CONSOLIDADO = RAIZ / "data/raw/consolidado/ofertas_consolidadas.csv"
LIMPIAS = RAIZ / "data/processed/ofertas_limpias.csv"
RANKING = RAIZ / "outputs/rankings/ranking_final_optimizado.csv"
SALIDA = RAIZ / "outputs/rankings/ranking_geolocalizado.csv"
CACHE = RAIZ / "data/geo/geocache.json"

ROSARIO = (-32.9468, -60.6393)
# Provincias con algún punto a menos de ~70 km de Rosario
PROVINCIAS_CERCANAS = {"Santa Fe", "Buenos Aires", "Entre Ríos"}
PAIS_GENERICO = {"", "argentina", "sin datos", "n/a", "remoto", "latin america",
                 "latinoamérica", "latam"}
# Nombres ambiguos (ciudad o provincia): no se les asigna un punto
AMBIGUAS = {"buenos aires": "Buenos Aires", "santa fe": "Santa Fe"}
EXTRANJERO = re.compile(
    r"estados unidos|united states|\bchile\b|uruguay|paraguay|bolivia|brasil|brazil|"
    r"per[uú]|colombia|m[eé]xico|espa[ñn]a|ecuador|venezuela|canad[aá]|reino unido|"
    r"united kingdom|alemania|germany|india|costa rica|panam[aá]|guatemala", re.I)

HIBRIDO = re.compile(
    r"(?<!nube )h[ií]brid[oa]\b(?! cloud)|\bhybrid\b(?! (cloud|search|retrieval))|"
    r"\d\s*(d[ií]as?|days?)[^.\n]{0,30}(home ?office|remot|presencial|en (la )?oficina|in[- ]office)|"
    r"(home ?office|remot\w+)[^.\n]{0,20}\d\s*(d[ií]as|veces)")
NO_REMOTO = re.compile(
    r"no (es|ser[aá]|se (trata|acepta|ofrece))[^.\n]{0,25}remot|"
    r"sin (opci[oó]n|posibilidad) de (trabajo )?remot")
REMOTO = re.compile(
    r"100\s*% (remot|home ?office)|full[- ]?remot|fully remote|remote[- ]first|"
    r"(trabajo|posici[oó]n|puesto|modalidad|esquema|empleo)( de trabajo)?\s*:?\s*"
    r"(100% )?(remot[oa]|teletrabajo|home ?office)|remote (position|role|job|work)\b|"
    r"work(ing)? remotely|\(remot[oe]\)")
PRESENCIAL = re.compile(r"presencial|on[- ]?site\b|in[- ]person")


def modalidad(portal, titulo, ubicacion, descripcion):
    """(modalidad, origen del dato)."""
    if isinstance(portal, str) and portal.strip():
        return portal.strip(), "portal"
    texto = f"{titulo}\n{ubicacion}\n{descripcion}".lower()
    if HIBRIDO.search(texto):
        return "Híbrido", "texto"
    if NO_REMOTO.search(texto):
        return "Presencial", "texto"
    presencial = PRESENCIAL.search(texto)
    remoto = REMOTO.search(texto) or re.search(r"remot[oe]", f"{titulo} {ubicacion}".lower())
    if remoto and not presencial:
        return "Remoto", "texto"
    if presencial:
        return "Presencial", "texto"
    # No se asume "remoto" por el filtro f_WT=2 de LinkedIn: la mayoría de sus
    # ofertas que declaran modalidad son presenciales o híbridas
    return "Sin datos", ""


def normalizar(ubicacion):
    u = str(ubicacion if isinstance(ubicacion, str) else "").strip()
    u = re.sub(r"(?i)\s+y alrededores|\s+metropolitan area|-GBA\b", "", u)
    u = re.sub(r"(?i)^(greater|gran|área metropolitana de)\s+", "", u).strip(" ,")
    for patron, completo in ((r"\bGdor\.", "Gobernador"), (r"\bGral\.", "General"),
                             (r"^Municipio de\b", "")):
        u = re.sub(patron, completo, u).strip()
    if re.search(r"(?i)capital federal|\bcaba\b|ciudad aut[oó]noma", u):
        return "Ciudad Autónoma de Buenos Aires, Argentina"
    return u


def consultar(texto, cache, sesion):
    """Datos de Nominatim para una ubicación ({} si no la encuentra, None si falló)."""
    if texto in cache:
        return cache[texto]
    intentos = [{}] if EXTRANJERO.search(texto) else [{"countrycodes": "ar"}, {}]
    for extra in intentos:
        try:
            time.sleep(1.1)  # límite de uso de Nominatim: 1 consulta por segundo
            r = sesion.get("https://nominatim.openstreetmap.org/search", timeout=20,
                           params={"q": texto, "format": "jsonv2", "limit": 1,
                                   "addressdetails": 1, "accept-language": "es", **extra})
            r.raise_for_status()
            datos = r.json()
        except (requests.RequestException, ValueError):
            return None
        if datos:
            d, dir_ = datos[0], datos[0].get("address", {})
            cache[texto] = {
                "lat": float(d["lat"]), "lon": float(d["lon"]),
                "pais": dir_.get("country_code", ""), "provincia": dir_.get("state", ""),
                "precision": {"country": "país", "state": "provincia"}.get(d.get("addresstype"), "ciudad"),
            }
            return cache[texto]
    cache[texto] = {}
    return cache[texto]


def geolocalizar(ubicacion, cache, sesion):
    u = normalizar(ubicacion)
    base = re.sub(r"(?i),\s*argentina$|\s+province$", "", u).strip().lower()
    if base in PAIS_GENERICO:
        return {"precision": "país", "pais": "ar"}
    if base in AMBIGUAS:
        return {"precision": "provincia", "pais": "ar", "provincia": AMBIGUAS[base]}
    return consultar(u, cache, sesion) or {"precision": "desconocida", "pais": ""}


def km(lat, lon):
    a1, o1, a2, o2 = map(math.radians, (*ROSARIO, lat, lon))
    h = math.sin((a2 - a1) / 2) ** 2 + math.cos(a1) * math.cos(a2) * math.sin((o2 - o1) / 2) ** 2
    return round(2 * 6371 * math.asin(math.sqrt(h)), 1)


def apta(mod, distancia, geo, max_km):
    """"Sí", "No" o "A confirmar" (lo dudoso nunca se descarta)."""
    if distancia is not None and distancia <= max_km:
        return "Sí"
    exterior = geo.get("pais") not in ("ar", "", None)
    if mod == "Remoto":
        return "A confirmar" if exterior else "Sí"
    if mod in ("Híbrido", "Presencial"):
        if exterior or distancia is not None:
            return "No"
        provincia = geo.get("provincia")
        return "No" if provincia and provincia not in PROVINCIAS_CERCANAS else "A confirmar"
    return "A confirmar"


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--max-km", type=float, default=70,
                    help="distancia máxima para puestos presenciales o híbridos")
    args = ap.parse_args()

    ranking = pd.read_csv(RANKING)
    ubic = pd.read_csv(CONSOLIDADO, low_memory=False).set_index("id_consolidado")["ubicacion"]
    limpias = pd.read_csv(LIMPIAS, low_memory=False).set_index("id_consolidado")

    CACHE.parent.mkdir(parents=True, exist_ok=True)
    cache = json.loads(CACHE.read_text(encoding="utf-8")) if CACHE.exists() else {}
    sesion = requests.Session()
    sesion.headers["User-Agent"] = "geolocalizacion-ofertas/1.0"

    filas = []
    for o in ranking.itertuples():
        u = ubic.get(o.id_consolidado, o.ubicacion)
        limpia = limpias.loc[o.id_consolidado]
        mod, origen = modalidad(limpia["modalidad"], o.titulo, u, limpia["descripcion"])
        geo = geolocalizar(u, cache, sesion)
        # Solo una ubicación a nivel ciudad permite medir la distancia
        ciudad = geo.get("precision") == "ciudad"
        distancia = km(geo["lat"], geo["lon"]) if ciudad else None
        filas.append({
            "ubicacion": u, "modalidad_inferida": mod, "modalidad_origen": origen,
            "latitud": geo["lat"] if ciudad else None,
            "longitud": geo["lon"] if ciudad else None,
            "distancia_km": distancia, "precision_ubicacion": geo.get("precision"),
            "apta": apta(mod, distancia, geo, args.max_km),
        })
        if len(filas) % 100 == 0:
            CACHE.write_text(json.dumps(cache, ensure_ascii=False, indent=1), encoding="utf-8")
            print(f"{len(filas)} de {len(ranking)}", flush=True)

    CACHE.write_text(json.dumps(cache, ensure_ascii=False, indent=1), encoding="utf-8")
    extra = pd.DataFrame(filas, index=ranking.index)
    ranking = ranking.drop(columns=["ubicacion", "modalidad"], errors="ignore").join(extra)
    ranking.to_csv(SALIDA, index=False, encoding="utf-8")
    print(f"Guardado {SALIDA.relative_to(RAIZ)}: {len(ranking)} ofertas")
    print(ranking["apta"].value_counts().to_string())


if __name__ == "__main__":
    main()
