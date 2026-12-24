# CLAUDE.md

Este archivo brinda guía a Claude Code (claude.ai/code) al trabajar con código de este repositorio.

## Propósito de esta rama: `operativa`

Esta rama se usa para **buscar empleo en forma activa**, scrapeando con mayor frecuencia que en la tesis. La rama `main` es la de la tesis.

- **No mergear `operativa` en `main`** (ni abrir un PR hacia `main`): las corridas frecuentes cambian datos y resultados, y podrían pisar los que usa la tesis.
- Las correcciones de código que también sirvan a la tesis van en un commit aparte, sin datos ni salidas, para poder llevarlas a `main` con `git cherry-pick <hash>`.
- El consolidado es acumulativo y los filtros normales solo revisan ofertas nuevas: correr periódicamente `python src/scraping/run_scraping.py --purgar-consolidado` para eliminar las vencidas o con links caídos.
- **Fuentes desactivadas solo en esta rama** (en `main` siguen activas, para no alterar la comparabilidad de la tesis): `jobrapido_scraper.py` (solo entrega links patrocinados de sesión que vencen en pocos días, y el verificador no puede validarlos: ver el comentario en `SCRAPERS_REGISTRO`) y `freelancer_ar_scraper.py` (el sitio pasó a ser un blog y su API ya no expone ofertas). Quedan 8 fuentes activas. Los datos viejos de ambas siguen en el consolidado hasta que se corra `--purgar-consolidado`, que eliminará las ya vencidas.
- `run_scraping.py` marca con ⚠️ (y guarda `advertencia` en el reporte `run_*.json`) a las fuentes que terminan sin error pero con 0 ofertas, para detectar fuentes rotas.
- **Geolocalización (solo en esta rama):** `python src/matching/geolocalizar.py --max-km 70` (lo ejecuta también `docker/correr_notebooks.sh`) genera `outputs/rankings/ranking_geolocalizado.csv` con coordenadas, distancia en línea recta a Rosario y la columna `apta` (remoto, o a menos de `--max-km`); lo dudoso queda como "A confirmar". El dashboard lo usa si existe. No asumir que las ofertas de LinkedIn son remotas por `f_WT=2`: la mayoría de las que declaran modalidad no lo son.
- Esta sección es propia de cada rama: no copiarla a `main`.

## Descripción general del proyecto

Proyecto de tesis de maestría ("Sistema de Recomendación Laboral - Motor de Matching Inteligente", Maestría en Explotación de Datos, Universidad Austral — Carlos Cicconi). Es un pipeline de punta a punta que scrapea ofertas laborales de múltiples portales de empleo argentinos/LatAm, las limpia y vectoriza (TF-IDF y embeddings SBERT), las matchea contra el CV de un candidato, y presenta los resultados en un dashboard de Streamlit. El plan de trabajo está organizado en tareas numeradas (T2–T9) que mapean directamente a módulos de `src/` y notebooks.

## Configuración del entorno

```bash
source activar_entorno.sh      # activa venv_tesis y cambia al directorio raíz del proyecto
```

`setup_entorno.sh` es el instalador desde cero (crea `venv_tesis`, instala dependencias fijadas desde `requirements.txt`, descarga el modelo de spaCy `es_core_news_md`, recursos de NLTK, y el modelo SentenceTransformer `paraphrase-multilingual-MiniLM-L12-v2` en `data/modelos/`). Volver a ejecutarlo borra y recrea `venv_tesis`, así que no correrlo sin necesidad.

No hay comandos de lint/test/build configurados — este es un pipeline de investigación/tesis, no una aplicación empaquetada. Validar los cambios ejecutando manualmente el script/notebook correspondiente.

`.gitignore` excluye `venv_tesis/` y `data/modelos/` (el modelo SBERT descargado) junto con extensiones binarias comunes (`*.so`, `*.bin`, `*.pt`, `*.safetensors`) — estos no deben volver a commitearse, se regeneran con `setup_entorno.sh`.

### Docker

Alternativa al venv: la imagen (`Dockerfile`) tiene solo el entorno (Python 3.12, dependencias, Chromium y modelos); `compose.yaml` monta la carpeta del repositorio en `/app`, así que el código y los datos quedan en el host.

```bash
docker compose build                                             # tras cambiar requirements.txt o Dockerfile
docker compose up dashboard                                      # http://localhost:8501
docker compose run --rm scraper                                  # scraping completo
docker compose up notebooks                                      # JupyterLab (puerto 8888)
docker compose run --rm notebooks bash docker/correr_notebooks.sh  # ejecuta T3–T9
```

Ambas ramas usan la misma imagen (`trabajo-final-mcd:latest`). Antes de reconstruirla con dependencias distintas, etiquetar la que se usó para resultados de la tesis (`docker tag trabajo-final-mcd:latest trabajo-final-mcd:tesis`).

## Arquitectura

### 1. Scraping (`src/scraping/`, tarea T2)

Un módulo scraper por portal de empleo (`adecco_scraper.py`, `bumeran_scraper.py`, `computrabajo_scraper.py`, `freelancer_ar_scraper.py`, `getonboard_scraper.py`, `jobleads_scraper.py`, `jobomas_scraper.py`, `jobrapido_scraper.py`, `kitempleo_scraper.py`, `linkedin_scraper.py`, `opcionempleo_scraper.py`, `randstad_scraper.py`, `workana_scraper.py`, `zonajobs_scraper.py`). Cada uno es ejecutable de forma independiente (`if __name__ == "__main__"`) y registra su propio log en `logs/<scraper>_<timestamp>.log`.

`buscojobs_scraper.py`, `jobleads_scraper.py`, `jobomas_scraper.py` y `workana_scraper.py` existen pero están **desactivados** (comentados) en `SCRAPERS_REGISTRO` de `run_scraping.py`: en los cuatro casos se confirmó que el endpoint SSR/listado usado ignora el keyword de búsqueda y siempre devuelve el mismo listado genérico del sitio (probado con keywords muy distintas → mismos IDs, mismo orden) — el filtrado real ocurre client-side contra un endpoint no identificado sin inspección de tráfico de red en un navegador con JS. No reactivar sin encontrar y adaptar el scraper a ese endpoint real (ver el comentario de cada uno en `SCRAPERS_REGISTRO` para el detalle).

`opcionempleo_scraper.py` también existe pero está **desactivado**: el sitio usa Cloudflare Turnstile y devuelve HTTP 200 con una página de "Verificación requerida" en vez del contenido real, incluso probando con Playwright headless y con `playwright-stealth` — esto hace que `verificar_link_activo()` nunca pueda confirmar ni descartar la vigencia real de sus ofertas (quedan como "no concluyente por verificación anti-bot"), lo que dejó pasar al menos una oferta ya vencida sin detectar en el dashboard. Reemplazado por `kitempleo_scraper.py` (HTML SSR clásico sin Cloudflare, filtrado por keyword server-side verificado con dos keywords distintas → IDs de empleo distintos) para mantener 10 fuentes activas.

`run_scraping.py` es el orquestador que corre todos (o un subconjunto) de los scrapers en secuencia y consolida su salida:

```bash
python src/scraping/run_scraping.py                        # corre todos los scrapers con las keywords de data/cvs/keywords.json (default)
python src/scraping/run_scraping.py --cv otro/keywords.json # usa un keywords.json distinto (otro candidato/perfil)
python src/scraping/run_scraping.py --solo linkedin         # corre un solo scraper
python src/scraping/run_scraping.py --skip workana          # omite uno o más scrapers
python src/scraping/run_scraping.py --solo-consolidar       # re-consolida sin scrapear
python src/scraping/run_scraping.py --max-dias 60           # cambia la ventana de "antigüedad máxima" (90 días por defecto)
python src/scraping/run_scraping.py --no-check-links        # omite la verificación de links activos (corre más rápido)
python src/scraping/run_scraping.py --link-workers 16        # cambia el paralelismo de la verificación de links (8 por defecto)
python src/scraping/run_scraping.py --purgar-consolidado     # no scrapea: revalida TODO lo ya consolidado y elimina lo que ya no corresponde
```

Ninguno de los scrapers trae keywords hardcodeadas: cada uno (incluidos los desactivados en `SCRAPERS_REGISTRO`, como `opcionempleo_scraper.py`) arma su `SEARCH_QUERIES` por defecto leyendo `data/cvs/keywords.json` vía `src/scraping/_keywords_loader.py`, tanto si se ejecuta solo (`python src/scraping/linkedin_scraper.py`) como desde el orquestador. `run_scraping.py --cv <otro.json>` inyecta un `keywords.json` distinto sin tocar ese default. `SCRAPERS_REGISTRO` incluye además, por fuente, el formato de query que necesita cada scraper (`location`/`search`/`string`/`keyword_label`).

Cada scraper por fuente escribe su salida cruda directamente en `data/raw/` siguiendo una convención de nombres fija: `ofertas_<sitio>_<fecha>.csv` (snapshot diario), `<sitio>.db` (SQLite acumulativo, leído por el orquestador para consolidar), y `stats_<sitio>_<fecha_hora>.json` (estadísticas por corrida). `SCRAPERS_REGISTRO` de `run_scraping.py` mapea cada módulo scraper a su archivo `<sitio>.db`.

Reglas de consolidación aplicadas por el orquestador: las ofertas más antiguas que `--max-dias` se descartan, los duplicados (por `id_consolidado` = hash de fuente + job_id) nunca se vuelven a insertar, y las ofertas cuyo link ya no está activo (HTTP 404/410, o frases como "oferta no disponible"/"job is no longer available" en el cuerpo) se descartan salvo `--no-check-links`. La verificación de links se hace en paralelo (`--link-workers`, default 8) y es permisiva ante ambigüedad (timeouts, bloqueos anti-bot 403/429, errores 5xx) para no perder ofertas válidas por falsos positivos — la lógica vive en `verificar_link_activo()`/`filtrar_links_activos()` en `run_scraping.py`. Las salidas son acumulativas, no se sobrescriben:

Importante: estos tres filtros (antigüedad, duplicado, link activo) solo se aplican a ofertas **nuevas** en el momento de insertarlas — nunca revalidan lo que ya está en el consolidado maestro de corridas anteriores. Para limpiar retroactivamente ofertas ya consolidadas que quedaron viejas o cuyo link murió después de haber sido insertadas, usar `--purgar-consolidado`: recorre todo `ofertas_consolidadas.db`, reaplica el filtro de antigüedad y el de link activo, borra lo que ya no corresponde y reescribe DB + CSV completos (`purgar_consolidado()` / `_reescribir_csv_completo()`). Genera `data/raw/consolidado/purga_<timestamp>.json` con el detalle.
- `data/raw/consolidado/ofertas_consolidadas.csv` / `.db` (SQLite) — dataset consolidado maestro, columnas canónicas definidas en `COLUMNAS` en `run_scraping.py`.
- `data/raw/consolidado/run_<timestamp>.json` — reporte por corrida.
- `data/raw/diagnostico/` — snapshots de HTML crudo por fuente/query, conservados para depurar roturas de scrapers.

`cv_keyword_extractor.py` lee un CV en PDF y produce el `keywords.json` que consume `run_scraping.py --cv`: extrae palabras clave de búsqueda (matching contra vocabulario curado, o vía `--llm` llamando a la API de Claude) y la ubicación del candidato (regex + diccionario de provincias/ciudades de Argentina) para sesgar/filtrar las búsquedas.

Nota: los scrapers y `run_scraping.py` derivan `BASE_DIR` de `Path(__file__).resolve().parents[2]`, y `activar_entorno.sh` / `setup_entorno.sh` calculan `PROJECT_DIR` desde su propia ubicación, así que el repo se puede mover o clonar en cualquier ruta. Los notebooks calculan su `ROOT` por su cuenta (las rutas absolutas que aparecen en sus salidas guardadas son solo resultados de ejecuciones previas).

### 2. Preprocesamiento, modelado, matching (`src/preprocessing/`, `src/models/`, `src/matching/`, tareas T4–T6)

Actualmente son directorios vacíos/placeholder — la lógica correspondiente vive en los notebooks (ver abajo) y todavía no fue extraída a módulos reutilizables. Al productivizar la lógica de los notebooks, es acá donde debe ir.

### 3. Notebooks (`notebooks/`, tareas T3–T9)

Secuenciales, cada uno correspondiente a un capítulo/entregable de la tesis:
- `T3_Limpieza_y_EDA.ipynb` — limpieza y análisis exploratorio de los datos scrapeados consolidados.
- `T4_Preprocesamiento_TF-IDF.ipynb` — preprocesamiento de texto y vectorización TF-IDF.
- `T5_Embeddings_SBERT.ipynb` — generación de embeddings SBERT (escribe en `data/embeddings/`).
- `T6_Motor_Matching.ipynb` — el motor de matching/similitud entre CV y ofertas.
- `T7_Benchmark.ipynb` — benchmarking de los distintos enfoques de matching.
- `T8_Analisis_Tuning.ipynb` — análisis y tuning de hiperparámetros.
- `T9_Prototipo_Dashboard.ipynb` — prototipado para el dashboard de Streamlit.

Los artefactos derivados de estos notebooks se guardan en `data/processed/`, `data/embeddings/`, y `outputs/` (`models/`, `rankings/`, `reports/`, `figures/`, `resultados/`).

### 4. Dashboard (`dashboard/app.py`, tarea T9)

Prototipo Streamlit para demostrar el motor de matching.

```bash
streamlit run dashboard/app.py
```

Las rutas se resuelven en relación al directorio padre de `dashboard/app.py` (`_ROOT`), leyendo desde `data/processed/`, `data/embeddings/`, `outputs/models/`, `outputs/rankings/`, `outputs/reports/`. Usa TF-IDF + PCA + similitud coseno (scikit-learn) junto con Plotly para visualización.

### Resumen del flujo de datos

```
scrapers (src/scraping/*_scraper.py)
  → run_scraping.py consolida → data/raw/consolidado/ofertas_consolidadas.{csv,db}
  → notebooks T3 (limpieza/EDA) → data/processed/
  → notebooks T4/T5 (TF-IDF, SBERT) → data/embeddings/, outputs/models/
  → notebook T6 (motor de matching) → outputs/rankings/, outputs/reports/
  → dashboard/app.py lee data/processed/, data/embeddings/, outputs/
```

Lado de entrada del CV: `cv_keyword_extractor.py` (PDF → `data/cvs/keywords.json`) alimenta tanto a `run_scraping.py --cv` (queries de búsqueda/ubicación) como al motor de matching (perfil del candidato).

## Contexto histórico de decisiones

`docs/contexto_tesis/CONTEXTO_CONVERSACIONES.md` sintetiza decisiones de diseño y arquitectura tomadas en conversaciones previas con Claude AI durante el desarrollo de este proyecto — por qué se descartaron ciertas fuentes/enfoques (ej. Indeed por bloqueo Cloudflare), estructuras de datos/API reales de cada scraper, bugs ya corregidos y sus causas raíz, y el razonamiento detrás de la reorganización de carpetas actual. Consultarlo antes de tocar scrapers, el extractor de keywords del CV, o la estructura de carpetas del proyecto.
