"""Ubicación de una oferta a partir de los datos JobPosting (ld+json) de su página."""
import json


def ubicacion_ldjson(soup) -> str:
    """Devuelve "Ciudad, Provincia" (o lo que haya), o "" si la página no la informa."""
    for script in soup.find_all("script", type="application/ld+json"):
        try:
            datos = json.loads(script.get_text(), strict=False)
        except ValueError:
            continue
        for item in (datos if isinstance(datos, list) else datos.get("@graph", [datos])):
            lugar = item.get("jobLocation") if isinstance(item, dict) else None
            if isinstance(lugar, list):
                lugar = lugar[0] if lugar else None
            if not isinstance(lugar, dict):
                continue
            dir_ = lugar.get("address") or {}
            partes = [str(dir_.get(k) or "").strip() for k in ("addressRegion", "addressLocality")]
            partes = [p for p in partes if p]
            if partes:
                return ", ".join(partes)
    return ""
