# Tabla Comparativa de Benchmarks — T7

**Fecha:** 2026-12-29 00:15  
**Corpus:** 1,701 ofertas  |  **Ground truth:** similitud SBERT ≥ p75  
**Umbral de relevancia (θ):** 0.6557  |  **N relevantes:** 426

## Métricas de evaluación

| Sistema | P@5 | P@10 | P@20 | nDCG@10 | nDCG@20 | MRR |
|---|---|---|---|---|---|---|
| Keyword Match | 0.800 | 0.700 | 0.700 | 0.773 | 0.749 | 1.000 |
| Jaccard BoW | 0.600 | 0.500 | 0.600 | 0.545 | 0.599 | 1.000 |
| TF-IDF | 0.600 | 0.600 | 0.650 | 0.543 | 0.590 | 0.500 |
| SBERT puro | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| SBERT Híbrido ⭐ | **1.000** | **1.000** | **1.000** | **1.000** | **1.000** | **1.000** |

## Mejora relativa del Sistema Propuesto (%)

| Baseline vs. SBERT Híbrido | P@5 | P@10 | P@20 | nDCG@10 | nDCG@20 | MRR |
|---|---|---|---|---|---|---|
| Keyword Match | +25.0% | +42.9% | +42.9% | +29.4% | +33.5% | +0.0% |
| Jaccard BoW | +66.7% | +100.0% | +66.7% | +83.4% | +66.9% | +0.0% |
| TF-IDF | +66.7% | +66.7% | +53.8% | +84.2% | +69.5% | +100.0% |
| SBERT puro | +0.0% | +0.0% | +0.0% | +0.0% | +0.0% | +0.0% |