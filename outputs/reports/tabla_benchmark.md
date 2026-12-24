# Tabla Comparativa de Benchmarks — T7

**Fecha:** 2026-12-24 06:39  
**Corpus:** 1,137 ofertas  |  **Ground truth:** similitud SBERT ≥ p75  
**Umbral de relevancia (θ):** 0.6266  |  **N relevantes:** 285

## Métricas de evaluación

| Sistema | P@5 | P@10 | P@20 | nDCG@10 | nDCG@20 | MRR |
|---|---|---|---|---|---|---|
| Keyword Match | 0.800 | 0.800 | 0.500 | 0.716 | 0.540 | 0.500 |
| Jaccard BoW | 1.000 | 1.000 | 0.950 | 1.000 | 0.967 | 1.000 |
| TF-IDF | 1.000 | 1.000 | 0.950 | 1.000 | 0.965 | 1.000 |
| SBERT puro | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| SBERT Híbrido ⭐ | **1.000** | **1.000** | **1.000** | **1.000** | **1.000** | **1.000** |

## Mejora relativa del Sistema Propuesto (%)

| Baseline vs. SBERT Híbrido | P@5 | P@10 | P@20 | nDCG@10 | nDCG@20 | MRR |
|---|---|---|---|---|---|---|
| Keyword Match | +25.0% | +25.0% | +100.0% | +39.6% | +85.1% | +100.0% |
| Jaccard BoW | +0.0% | +0.0% | +5.3% | +0.0% | +3.5% | +0.0% |
| TF-IDF | +0.0% | +0.0% | +5.3% | +0.0% | +3.6% | +0.0% |
| SBERT puro | +0.0% | +0.0% | +0.0% | +0.0% | +0.0% | +0.0% |