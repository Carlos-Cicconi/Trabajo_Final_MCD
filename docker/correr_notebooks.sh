#!/usr/bin/env bash
# Ejecuta los notebooks T3 a T9 en orden y se detiene en el primero que falle.
set -euo pipefail
cd "$(dirname "$0")/.."
for n in T3_Limpieza_y_EDA T4_Preprocesamiento_TF-IDF T5_Embeddings_SBERT \
         T6_Motor_Matching T7_Benchmark T8_Analisis_Tuning T9_Prototipo_Dashboard; do
    echo "=== $n"
    jupyter nbconvert --to notebook --execute --inplace \
        --ExecutePreprocessor.timeout=-1 "notebooks/$n.ipynb"
done

# Paso propio de la rama operativa: ubicación y distancia de cada oferta
if [ -f src/matching/geolocalizar.py ]; then
    echo "=== geolocalizar"
    python src/matching/geolocalizar.py
fi
