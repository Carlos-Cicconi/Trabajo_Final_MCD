# Reporte del Motor de Matching — T6

**Fecha:** 2026-12-24 06:39  
**Configuración activa:** Híbrido 70/30  
**Modelo de embeddings:** paraphrase-multilingual-MiniLM-L12-v2  
**Corpus:** 1,137 ofertas  

## Métricas de evaluación

| Configuración | P@5 | P@10 | nDCG@10 | nDCG@20 | MRR |
|---|---|---|---|---|---|
| Solo SBERT | 1.000 | 0.800 | 0.858 | 0.657 | 1.000 |
| Híbrido 70/30 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| Híbrido 50/50 | 1.000 | 0.800 | 0.855 | 0.696 | 1.000 |
| Solo TF-IDF | 0.800 | 0.500 | 0.580 | 0.446 | 1.000 |

## Top 20 ofertas recomendadas

| Rank | Score | Título | Empresa | Keyword | Fuente | Modalidad |
|---|---|---|---|---|---|---|
| 1 | 0.8664 | Analista SSR de Compras | ADECCO RECURSOS HUMANOS ARGENT | Compras / Procurement | bumeran | Híbrido |
| 2 | 0.8459 | Analista Jr. de Compras | Pilar | ADECCO RECURSOS HUMANOS ARGENT | Compras / Procurement | bumeran | Presencial |
| 3 | 0.8394 | Analista Senior de Administración y Finanzas  | nan | Finanzas / CAPEX | kitempleo | nan |
| 4 | 0.8392 | Comprador CAPEX | Grassi SA | Compras / Procurement | linkedin | nan |
| 5 | 0.8334 | Manager de Compras Productivas (Mar del Plata | MSP CONSULTORA EN RRHH | Compras / Procurement | bumeran | Presencial |
| 6 | 0.8295 | Jefe De Planeamiento Y Control De Gestión Lid | nan | Control de Gestión | kitempleo | nan |
| 7 | 0.8254 | Lider De Compras (Buenos Aires) | nan | Compras / Procurement | kitempleo | nan |
| 8 | 0.8236 | Analista Senior De Administración Y Finanzas  | nan | Finanzas / CAPEX | kitempleo | nan |
| 9 | 0.8234 | Comprador Estrategico | Randstad Professionals | Compras / Procurement | randstad | nan |
| 10 | 0.8225 | Gerente de Compras | SINERGIA Búsquedas Laborales | Compras / Procurement | bumeran | Presencial |
| 11 | 0.8205 | Lider de Compras (Buenos Aires) | nan | Compras / Procurement | kitempleo | nan |
| 12 | 0.8198 | Ingeniero de Confiabilidad | Grassi SA | Ingeniero Industrial | linkedin | nan |
| 13 | 0.8127 | Analista de Control de Gestión (Buenos Aires) | nan | Control de Gestión | kitempleo | nan |
| 14 | 0.8109 | Lider De Compras Buenos Aires (Argentina) | nan | Compras / Procurement | kitempleo | nan |
| 15 | 0.8108 | Analista de Control de Gestión - Sector Agro  | nan | Control de Gestión | kitempleo | nan |
| 16 | 0.8102 | Especialista en Control de Gestión (Buenos Ai | nan | Control de Gestión | kitempleo | nan |
| 17 | 0.8065 | Jefe(a) de Procesos y Gestión de Demanda | nan | Control de Gestión | getonboard | Híbrido |
| 18 | 0.8064 | Control de gestion y costos industriales | METALCRIS S.A | Control de Gestión | zonajobs | Presencial |
| 19 | 0.8042 | Jefe de Compras presencial CABA Importante Em | nan | Compras / Procurement | kitempleo | nan |
| 20 | 0.8030 | Gerente de Administración y Finanzas (Buenos  | nan | Finanzas / CAPEX | kitempleo | nan |