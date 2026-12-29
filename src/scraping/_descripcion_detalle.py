"""Extracción de la descripción en la página de detalle de Bumeran / ZonaJobs."""
from bs4 import BeautifulSoup

TITULO_DESCRIPCION = "Descripción del puesto"


def descripcion_detalle(soup: BeautifulSoup) -> str:
    """Devuelve el texto del bloque que sigue al título 'Descripción del puesto'."""
    ficha = soup.find(id="ficha-detalle")
    titulo = ficha and ficha.find(string=lambda t: t and t.strip() == TITULO_DESCRIPCION)
    if not titulo:
        return ""
    nodo = titulo.parent
    while nodo is not ficha and not nodo.find_next_sibling():
        nodo = nodo.parent
    bloque = nodo.find_next_sibling() if nodo is not ficha else None
    return bloque.get_text(separator=" ", strip=True) if bloque else ""
