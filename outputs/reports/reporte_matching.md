# Reporte del Motor de Matching — T6

**Fecha:** 2026-12-23 08:04  
**Configuración activa:** Híbrido 70/30  
**Modelo de embeddings:** paraphrase-multilingual-MiniLM-L12-v2  
**Corpus:** 1,027 ofertas  

## Métricas de evaluación

| Configuración | P@5 | P@10 | nDCG@10 | nDCG@20 | MRR |
|---|---|---|---|---|---|
| Solo SBERT | 1.000 | 0.700 | 0.792 | 0.648 | 1.000 |
| Híbrido 70/30 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| Híbrido 50/50 | 1.000 | 0.800 | 0.855 | 0.656 | 1.000 |
| Solo TF-IDF | 0.800 | 0.500 | 0.580 | 0.452 | 1.000 |

## Top 20 ofertas recomendadas

| Rank | Score | Título | Empresa | Keyword | Fuente | Modalidad |
|---|---|---|---|---|---|---|
| 1 | 0.8630 | Analista SSR de Compras | ADECCO RECURSOS HUMANOS ARGENT | Compras / Procurement | bumeran | Híbrido |
| 2 | 0.8549 | Manager de Compras Productivas (Mar del Plata | MSP CONSULTORA EN RRHH | Compras / Procurement | bumeran | Presencial |
| 3 | 0.8432 | Gerente de Compras | SINERGIA Búsquedas Laborales | Compras / Procurement | bumeran | Presencial |
| 4 | 0.8427 | Analista Jr. de Compras | Pilar | ADECCO RECURSOS HUMANOS ARGENT | Compras / Procurement | bumeran | Presencial |
| 5 | 0.8409 | Comprador CAPEX | Grassi SA | Compras / Procurement | linkedin | nan |
| 6 | 0.8384 | Analista Senior de Administración y Finanzas  | nan | Finanzas / CAPEX | kitempleo | nan |
| 7 | 0.8309 | Comprador Estrategico | Randstad Professionals | Compras / Procurement | randstad | nan |
| 8 | 0.8269 | Jefe De Planeamiento Y Control De Gestión Lid | nan | Control de Gestión | kitempleo | nan |
| 9 | 0.8225 | Analista Senior De Administración Y Finanzas  | nan | Finanzas / CAPEX | kitempleo | nan |
| 10 | 0.8212 | Lider De Compras (Buenos Aires) | nan | Compras / Procurement | kitempleo | nan |
| 11 | 0.8166 | Lider de Compras (Buenos Aires) | nan | Compras / Procurement | kitempleo | nan |
| 12 | 0.8119 | Analista de Control de Gestión (Buenos Aires) | nan | Control de Gestión | kitempleo | nan |
| 13 | 0.8103 | Especialista en Control de Gestión (Buenos Ai | nan | Control de Gestión | kitempleo | nan |
| 14 | 0.8087 | Jefe(a) de Procesos y Gestión de Demanda | nan | Control de Gestión | getonboard | Híbrido |
| 15 | 0.8072 | Lider De Compras Buenos Aires (Argentina) | nan | Compras / Procurement | kitempleo | nan |
| 16 | 0.8064 | Control de gestion y costos industriales | METALCRIS S.A | Control de Gestión | zonajobs | Presencial |
| 17 | 0.8033 | Gerente de Administración y Finanzas (Buenos  | nan | Finanzas / CAPEX | kitempleo | nan |
| 18 | 0.7994 | Jefe de Compras presencial CABA Importante Em | nan | Compras / Procurement | kitempleo | nan |
| 19 | 0.7975 | Analista de Control de Gestión | Supermercados Mayoristas YAGUA | Control de Gestión | bumeran | Híbrido |
| 20 | 0.7956 | Lider De Compras Buenos Aires | nan | Compras / Procurement | kitempleo | nan |