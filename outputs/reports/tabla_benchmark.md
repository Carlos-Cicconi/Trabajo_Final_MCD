# Tabla Comparativa de Benchmarks — T7

**Fecha:** 2026-12-23 08:04  
**Corpus:** 1,027 ofertas  |  **Ground truth:** similitud SBERT ≥ p75  
**Umbral de relevancia (θ):** 0.6326  |  **N relevantes:** 257

## Métricas de evaluación

| Sistema | P@5 | P@10 | P@20 | nDCG@10 | nDCG@20 | MRR |
|---|---|---|---|---|---|---|
| Keyword Match | 1.000 | 0.800 | 0.500 | 0.870 | 0.638 | 1.000 |
| Jaccard BoW | 1.000 | 1.000 | 0.950 | 1.000 | 0.967 | 1.000 |
| TF-IDF | 1.000 | 1.000 | 0.950 | 1.000 | 0.967 | 1.000 |
| SBERT puro | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| SBERT Híbrido ⭐ | **1.000** | **1.000** | **1.000** | **1.000** | **1.000** | **1.000** |

## Mejora relativa del Sistema Propuesto (%)

| Baseline vs. SBERT Híbrido | P@5 | P@10 | P@20 | nDCG@10 | nDCG@20 | MRR |
|---|---|---|---|---|---|---|
| Keyword Match | +0.0% | +25.0% | +100.0% | +14.9% | +56.6% | +0.0% |
| Jaccard BoW | +0.0% | +0.0% | +5.3% | +0.0% | +3.5% | +0.0% |
| TF-IDF | +0.0% | +0.0% | +5.3% | +0.0% | +3.5% | +0.0% |
| SBERT puro | +0.0% | +0.0% | +0.0% | +0.0% | +0.0% | +0.0% |