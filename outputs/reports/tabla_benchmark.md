# Tabla Comparativa de Benchmarks — T7

**Fecha:** 2026-12-24 08:41  
**Corpus:** 1,314 ofertas  |  **Ground truth:** similitud SBERT ≥ p75  
**Umbral de relevancia (θ):** 0.6412  |  **N relevantes:** 329

## Métricas de evaluación

| Sistema | P@5 | P@10 | P@20 | nDCG@10 | nDCG@20 | MRR |
|---|---|---|---|---|---|---|
| Keyword Match | 0.800 | 0.900 | 0.700 | 0.905 | 0.760 | 1.000 |
| Jaccard BoW | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| TF-IDF | 0.800 | 0.900 | 0.900 | 0.780 | 0.825 | 0.500 |
| SBERT puro | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| SBERT Híbrido ⭐ | **1.000** | **1.000** | **1.000** | **1.000** | **1.000** | **1.000** |

## Mejora relativa del Sistema Propuesto (%)

| Baseline vs. SBERT Híbrido | P@5 | P@10 | P@20 | nDCG@10 | nDCG@20 | MRR |
|---|---|---|---|---|---|---|
| Keyword Match | +25.0% | +11.1% | +42.9% | +10.5% | +31.6% | +0.0% |
| Jaccard BoW | +0.0% | +0.0% | +0.0% | +0.0% | +0.0% | +0.0% |
| TF-IDF | +25.0% | +11.1% | +11.1% | +28.2% | +21.2% | +100.0% |
| SBERT puro | +0.0% | +0.0% | +0.0% | +0.0% | +0.0% | +0.0% |