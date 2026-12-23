# Imagen con el entorno del proyecto. El código y los datos NO van adentro:
# compose.yaml monta la carpeta del repositorio en /app.
FROM python:3.12-slim-bookworm

ENV PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PLAYWRIGHT_BROWSERS_PATH=/opt/playwright \
    NLTK_DATA=/opt/nltk_data \
    SENTENCE_TRANSFORMERS_HOME=/opt/modelos \
    TZ=America/Argentina/Buenos_Aires

RUN apt-get update \
 && apt-get install -y --no-install-recommends libgomp1 tzdata \
 && rm -rf /var/lib/apt/lists/*

# torch CPU sale del índice de PyTorch. El resto está fijado en requirements.txt
# y se instala con --no-deps (ver recrear_venv.sh: pdfplumber y pillow chocan).
RUN pip install torch==2.6.0 --index-url https://download.pytorch.org/whl/cpu
COPY requirements.txt /tmp/requirements.txt
RUN grep -v '^torch==' /tmp/requirements.txt > /tmp/req.txt \
 && pip install --no-deps -r /tmp/req.txt \
 && rm /tmp/req.txt /tmp/requirements.txt

RUN playwright install --with-deps chromium

RUN python -m nltk.downloader -d /opt/nltk_data \
      punkt punkt_tab stopwords wordnet averaged_perceptron_tagger \
 && python -c "from sentence_transformers import SentenceTransformer as S; S('paraphrase-multilingual-MiniLM-L12-v2')"

# Mismo UID/GID que el usuario del host, para que los archivos generados sean suyos
ARG UID=1000
ARG GID=1000
RUN groupadd -g "$GID" app && useradd -m -u "$UID" -g "$GID" app \
 && chmod -R a+rX /opt
USER app
WORKDIR /app
