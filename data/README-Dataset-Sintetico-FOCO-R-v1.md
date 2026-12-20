# Dataset sintético FOCO-R v1 — listo el domingo 20/12/2026, para el objetivo del lunes 21/12

**Autor del modelo:** Juan Moisés de la Serna Tuya · ORCID 0000-0002-8401-8018
**Licencia propuesta al publicar:** CC BY 4.0 · **Estado:** paquete local verificado, **aún no publicado fuera**

## Qué es y qué no es
- 2.000 filas **100 % sintéticas** (semilla 20261220), generadas desde los 8 ítems puntuables y los 2 de contexto de `Indice-FOCO-R-Metodologia-2026-12-03.md`.
- Sirve para probar el cálculo, el clasificador de presión/manipulación (martes 22), la demo (miércoles 23) y el Monte Carlo de potencia/tamaño muestral (miércoles 23) **sin esperar encuestados reales**.
- **No** son encuestados, **no** estima prevalencia de fraude en México/España y **no** valida psicométricamente FOCO-R. Cualquier cifra de abajo describe el generador, no a la población.

## Archivos
- `foco_r_sintetico_v1.csv` — 2.000 filas + cabecera, 0 faltantes, sha256 `1071f681c7a428e9101d309d6470d42dbee91819cce1ad38018d3ddef0474fb7`
- `validacion_v1.json` — comprobaciones de rango y distribución

## Variables
`pais` (MX 883 · ES 812 · OTRO_HISPANOHABLANTE 305) y `edad` (18-24 … 65+) son cuotas de diseño del generador, no cuotas poblacionales.
Ítems 0-4 (Nunca=0 … Siempre=4): q1 compra rápida por miedo, q3 presión «solo hoy», q4 contacto urgente, q6 confianza por recomendación, q7 «demasiado bueno», q8 «a mí no me engañan».
Protectores en bruto (`_raw`, más = más protección): q2 revisa cuentas, q5 verifica identidad por otro canal; puntuados al revés en `q2_puntuado`/`q5_puntuado` (= 4 − raw).
Subíndice por dimensión = suma de sus 2 ítems puntuados / 8 × 100. **Índice FOCO-R = suma de los 8 / 32 × 100.**
Contexto sin puntuar: q9 víctima en 12 meses (NO 1.455 · INTENTARON_NO_CAI 398 · SI_UNA_VEZ 116 · SI_MAS_DE_UNA_VEZ 31), q10 conoce a una víctima. Su asociación con el índice está metida por construcción en el generador: no es un hallazgo.

## Validación del paquete (20/12/2026)
Índice media 48,49 · DE 22,56 · rango 0-100. Subíndices F 47,44 · O 49,71 · C 47,14 · R 49,66. Alfa de Cronbach sobre los 8 ítems puntuados: 0,806 — coherencia interna **del generador** (rasgo latente común + rasgos por dimensión), no fiabilidad del instrumento real.

## Semana 21-24/12 corregida
- **Lunes 21:** dataset v1 ya cerrado hoy; queda solo decidir dónde se publica (GitHub `tiomex-sketch43/foco-r-index` ya existe; Harvard Dataverse devolvió 500 el 19/12). El «aviso plazo Medellín» del objetivo semanal quedó obsoleto: ISSDP amplió al **18/01/2027**.
- **Martes 22:** clasificador presión/manipulación con métricas, entrenado sobre este v1. Ya no es plazo ISSDP.
- **Miércoles 23:** demo «pega el mensaje, ve la presión» + Monte Carlo potencia/tamaño muestral usando la DE sintética solo como escenario de planificación.
- **Jueves 24:** inventario de doblaje EN/UK de Shorts ganadores (top ya medido el 20/12) y cierre de semana.
- Diario sin cambio: YouTube 09:31, Medium ~11:18, redes ~12:45. Hoy 20/12, 19:18: informe semanal 14-20/12.
