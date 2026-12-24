# Reporte del Motor de Matching — T6

**Fecha:** 2026-12-24 08:40  
**Configuración activa:** Híbrido 70/30  
**Modelo de embeddings:** paraphrase-multilingual-MiniLM-L12-v2  
**Corpus:** 1,314 ofertas  

## Métricas de evaluación

| Configuración | P@5 | P@10 | nDCG@10 | nDCG@20 | MRR |
|---|---|---|---|---|---|
| Solo SBERT | 1.000 | 0.800 | 0.858 | 0.657 | 1.000 |
| Híbrido 70/30 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| Híbrido 50/50 | 0.800 | 0.800 | 0.842 | 0.787 | 1.000 |
| Solo TF-IDF | 0.800 | 0.600 | 0.565 | 0.438 | 0.500 |

## Top 20 ofertas recomendadas

| Rank | Score | Título | Empresa | Keyword | Fuente | Modalidad |
|---|---|---|---|---|---|---|
| 1 | 0.8525 | Manager de Compras Productivas (Mar del Plata | MSP CONSULTORA EN RRHH | Compras / Procurement | bumeran | Presencial |
| 2 | 0.8446 | Analista SSR de Compras | ADECCO RECURSOS HUMANOS ARGENT | Compras / Procurement | bumeran | Híbrido |
| 3 | 0.8427 | Gerente de Compras | SINERGIA Búsquedas Laborales | Compras / Procurement | bumeran | Presencial |
| 4 | 0.8378 | Comprador CAPEX | Grassi SA | Compras / Procurement | linkedin | nan |
| 5 | 0.8335 | Analista Senior de Administración y Finanzas  | nan | Finanzas / CAPEX | kitempleo | nan |
| 6 | 0.8314 | Jefe De Planeamiento Y Control De Gestión Lid | nan | Control de Gestión | kitempleo | nan |
| 7 | 0.8301 | Lider De Compras (Buenos Aires) | nan | Compras / Procurement | kitempleo | nan |
| 8 | 0.8254 | Analista Jr. de Compras | Pilar | ADECCO RECURSOS HUMANOS ARGENT | Compras / Procurement | bumeran | Presencial |
| 9 | 0.8240 | Comprador Estrategico | Randstad Professionals | Compras / Procurement | randstad | nan |
| 10 | 0.8232 | Lider de Compras (Buenos Aires) | nan | Compras / Procurement | kitempleo | nan |
| 11 | 0.8174 | Analista Senior De Administración Y Finanzas  | nan | Finanzas / CAPEX | kitempleo | nan |
| 12 | 0.8172 | Ingeniero de Confiabilidad | Grassi SA | Ingeniero Industrial | linkedin | nan |
| 13 | 0.8129 | Lider De Compras Buenos Aires (Argentina) | nan | Compras / Procurement | kitempleo | nan |
| 14 | 0.8067 | Analista de Control de Gestión (Buenos Aires) | nan | Control de Gestión | kitempleo | nan |
| 15 | 0.8060 | Especialista en Control de Gestión (Buenos Ai | nan | Control de Gestión | kitempleo | nan |
| 16 | 0.8051 | Control de gestion y costos industriales | METALCRIS S.A | Control de Gestión | zonajobs | Presencial |
| 17 | 0.8051 | Analista de Control de Gestión Económica (pre | nan | Control de Gestión | kitempleo | nan |
| 18 | 0.8046 | Analista de Control de Gestión - Sector Agro  | nan | Control de Gestión | kitempleo | nan |
| 19 | 0.8021 | Jefe(a) de Procesos y Gestión de Demanda | nan | Control de Gestión | getonboard | Híbrido |
| 20 | 0.8015 | Lider De Compras Buenos Aires | nan | Compras / Procurement | kitempleo | nan |