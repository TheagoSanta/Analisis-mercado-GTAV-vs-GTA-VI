# Ajuste por inflación (parte de E2)

**Regla:** todo valor en dinero se expresa en **USD de noviembre de 2026**, el último CPI publicado al 17 dic 2026.

**Índice:** CPI-U, U.S. city average, all items, sin ajuste estacional (serie BLS `CUUR0000SA0`, base 1982-84=100).

| Mes | CPI-U | Uso |
|---|---|---|
| Septiembre 2013 | 234,149 | Mes de lanzamiento de GTA V |
| Noviembre 2026 | 336,040 | Mes de lanzamiento de GTA VI y "hoy" |

**Factor:** 336,040 / 234,149 = **1,4352**

> 1 USD de septiembre de 2013 equivale a **1,44 USD** de hoy (inflación acumulada del +43,5 %).

**Fórmula para cualquier mes *m*:** `valor_hoy = valor_original × CPI(nov 2026) / CPI(m)`

El notebook aplica el CPI de cada mes, no un factor único. Por eso un dato de 2011 y uno de 2014 se ajustan con su propio índice.

**Fuente:** BLS, comunicado CPI del 10 dic 2026. El valor de noviembre de 2026 es coherente con el de noviembre de 2025 (324,122 × 1,037 ≈ 336,1).
