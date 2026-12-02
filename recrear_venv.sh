#!/bin/bash
# Recrea venv_tesis con Python 3.12 sin reinstalar modelos (data/modelos, nltk_data
# y los navegadores de Playwright viven fuera del venv y se reutilizan).
#
# Uso (desde cualquier carpeta):   bash recrear_venv.sh
# El venv viejo NO se borra: queda como venv_tesis.viejo para que lo elimines vos
# cuando verifiques que el nuevo funciona.
set -euo pipefail

PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")" && pwd)"
cd "$PROJECT_DIR"
CONDA="$HOME/anaconda3/bin/conda"
PY312_ENV="py312"          # entorno de conda que solo aporta el intérprete 3.12

echo "▶ Proyecto: $PROJECT_DIR"

# --- 1. Conseguir un Python 3.12 (el sistema trae 3.14 y torch==2.6.0 no lo soporta)
if command -v python3.12 >/dev/null 2>&1; then
    PY312="$(command -v python3.12)"
else
    [ -x "$CONDA" ] || { echo "❌ No hay python3.12 ni conda en $CONDA"; exit 1; }
    if [ ! -x "$HOME/anaconda3/envs/$PY312_ENV/bin/python" ]; then
        echo "▶ Creando entorno de conda '$PY312_ENV' con Python 3.12 (solo el intérprete)..."
        "$CONDA" create -y -n "$PY312_ENV" python=3.12
    fi
    PY312="$HOME/anaconda3/envs/$PY312_ENV/bin/python"
fi
"$PY312" -c "import sys, venv, ensurepip; assert sys.version_info[:2]==(3,12), sys.version; print('✅ Intérprete:', sys.version.split()[0])"

# --- 2. Apartar el venv roto (sin borrarlo) y excluirlo de git localmente
grep -qxF 'venv_tesis.viejo/' .git/info/exclude 2>/dev/null || echo 'venv_tesis.viejo/' >> .git/info/exclude
# Reanudable: si ya hay un venv_tesis con Python 3.12 (corrida anterior interrumpida), se reutiliza.
if [ -x venv_tesis/bin/python ] && venv_tesis/bin/python -c "import sys; sys.exit(0 if sys.version_info[:2]==(3,12) else 1)" 2>/dev/null; then
    echo "▶ Reutilizando venv_tesis existente (Python 3.12)"
else
    if [ -d venv_tesis ]; then
        [ -e venv_tesis.viejo ] && { echo "❌ Ya existe venv_tesis.viejo; resolvelo a mano antes de seguir."; exit 1; }
        mv venv_tesis venv_tesis.viejo
        echo "▶ venv anterior movido a venv_tesis.viejo"
    fi
    "$PY312" -m venv venv_tesis
fi

# --- 3. Instalar dependencias
# shellcheck disable=SC1091
source venv_tesis/bin/activate
python -m pip install --upgrade pip setuptools wheel
# torch CPU primero (requirements.txt lo fija como 2.6.0+cpu, solo está en el índice de PyTorch)
pip install torch==2.6.0 --index-url https://download.pytorch.org/whl/cpu
# requirements.txt es un `pip freeze` completo (todas las versiones fijas): --no-deps reproduce
# el entorno tal cual era. Sin él pip rechaza la combinación pillow==11.3.0 + pdfplumber==0.11.10
# (pdfplumber pide Pillow>=12.2.0), que en el venv original convivían.
pip install --no-deps -r requirements.txt --extra-index-url https://download.pytorch.org/whl/cpu
echo "▶ pip check (conflictos de dependencias que --no-deps no valida):"
pip check || echo "⚠️  pip check reportó conflictos (ver arriba); puede ser esperado."

# --- 4. Navegador de Playwright (reutiliza ~/.cache/ms-playwright si ya está)
python -m playwright install chromium || echo "⚠️  Playwright: revisá la instalación del navegador"

# --- 5. Verificación (no carga el modelo SBERT ni ejecuta scrapers)
python - <<'EOF'
import sys, importlib
print("Python:", sys.version.split()[0])
fallas = []
for m in ["requests", "bs4", "lxml", "playwright", "pandas", "numpy", "sklearn",
          "nltk", "spacy", "sentence_transformers", "torch", "streamlit", "plotly"]:
    try:
        mod = importlib.import_module(m)
        print(f"  ✅ {m} {getattr(mod, '__version__', '')}")
    except Exception as e:
        fallas.append(m); print(f"  ❌ {m}: {e}")
import spacy
try:
    spacy.load("es_core_news_md"); print("  ✅ modelo spaCy es_core_news_md")
except Exception as e:
    fallas.append("es_core_news_md"); print("  ❌ es_core_news_md:", e)
sys.exit(1 if fallas else 0)
EOF

echo
echo "✅ Listo. Activalo con:  source activar_entorno.sh"
echo "   Cuando verifiques que todo anda:  rm -rf venv_tesis.viejo"
