# E7 · Reconciliación
**Proyecto:** GTA V (2013) frente a GTA VI (2026) · **Fecha:** 17 dic 2026
**Cuaderno:** `notebooks/03_reconciliacion.ipynb` · **Tabla completa (46 filas):** `docs/E7_tabla_reconciliacion.csv`

## 1 · Qué se reconcilia y por qué
Un directivo solo debe usar una cifra del tablero si la misma cifra sale **igual por otro camino**. Cada indicador se calculó por tres caminos independientes:

| Camino | Parte de | Herramienta |
|---|---|---|
| A · SQL | `datos/originales/` (sin limpiar) | SQLite con las consultas de `sql/` |
| B · pandas | `datos/limpios/` (base limpia de E4) | se recalcula en el cuaderno 03, sin leer los resultados de E5 |
| C · Tablero | `tablero/*.csv` y lo que muestra el dashboard de E6 | archivos que alimentan el tablero |

> Power BI no se usó (decisión pendiente, ver `PENDIENTES.md`). El tercer camino es el dashboard de E6, que cumple el mismo papel: es lo que ve el usuario final.

**Tolerancia:** 0,01 (las cifras se publican con 2 decimales o en décimas de millón).
**Orden de investigación** cuando algo no coincide: 1 registros → 2 filtros y unidades → 3 fórmula y agregación → 4 redondeo.

## 2 · Tabla de reconciliación (resumen)

| # | Chequeo | Qué se compara | Esperado | Obtenido | ¿Coincide? | Explicación |
|---|---|---|---|---|---|---|
| 1 | Registros | Filas de precios (originales vs limpias) | 2.398 | 2.398 | Sí | No se borra ninguna fila (regla de E4) |
| 2 | Registros | Filas de interés de búsqueda | 1.376 | 1.376 | Sí | 146 quedan marcadas en `en_revision.csv`, no borradas |
| 3 | Registros | Hitos de ventas / evidencia de ausentismo | 8 / 9 | 8 / 9 | Sí | 4 y 7 marcadas para revisión |
| 4 | Registros | Meses de CPI | 191 | 191 | Sí | Mismo filtro en ambos caminos (desde ene 2011) |
| 5 | Registros | Días de precios dentro de alguna ventana | 2.292 | 2.292 | Sí | JOIN por rango (SQL) = columna `ventana` (pandas) |
| 6 | Indicador 1 | Exceso TTWO − S&P 500, **9 ventanas** | SQL | pandas y tablero | **Sí, 9 de 9** | Diferencia 0,00 en todas |
| 7 | Indicador 1 | Días de bolsa por ventana, 9 ventanas | SQL | pandas y tablero | Sí, 9 de 9 | — |
| 8 | Indicador 2 | **V01 · día 1 GTA V (M USD nov 2026)** | 1.148,1 | 1.148,1 / 1.148,1 | **Sí** | Cifra de control del proyecto |
| 9 | Indicador 2 | VI01 · día 1 GTA VI | 3.790,0 | 3.790,0 / 3.790,0 | Sí | — |
| 10 | Indicador 2 | VI03 · Sensor Tower | 2.360,0 | 2.360,0 / no está | Sí (a propósito) | No va al tablero: no es comparable con Take-Two |
| 11 | Indicador 4 | "Call in sick" vs 8 semanas previas | +1,5 % / +31,9 % | igual | Sí | SQL excluye la semana parcial igual que pandas |
| 12 | Indicador 6 | Volumen semana de lanzamiento | 3,28× / 2,35× | igual | Sí | — |
| 13 | Tablero | Tarjeta día 1 GTA V | 1.148,1 | **1.148 M** | Sí (redondeo) | El tablero muestra millones enteros |
| 14 | Tablero | Tarjetas día 1 GTA VI y 6 meses GTA V | 3.790 / 2.816 | 3.790 M / 2.816 M | Sí | Solo formato (punto de miles) |
| 15 | Publicado | V01 y V02 nominales | 800 / 1.000 M | 800 / 1.000 M | Sí | Comunicados de Take-Two en la SEC |
| 16 | Publicado | CPI sep 2013 / nov 2026 | 234,149 / 336,040 | igual | Sí | FRED / BLS, CPIAUCNS |
| 17 | Publicado | Factor de inflación | 1,4352 | 1,4352 | Sí | — |
| 18 | Publicado | VI01 en fuente primaria | 8-K de Take-Two | prensa que cita a Take-Two | **Pendiente** | La cifra coincide, pero falta verla en el documento oficial |
| 19 | Prueba de rutina | Retorno TTWO mes de GTA V **a mano** | 0,88 % (SQL) | 17,00 → 17,15 USD = 0,88 % | Sí | — |
| 20 | Prueba de límite | Días en dos ventanas a la vez | 0 | 0 | Sí | 17 oct 2013 → mes; 18 oct → 6 meses después |
| 21 | Prueba de límite | Días de bolsa en el mes de GTA VI | **20** | **19** | **No (explicado)** | Ver bitácora, fila 3 |
| 22 | Prueba de límite | Semana 0 de GTA VI en Google Trends | 15 nov (domingo) | 15 nov | Sí | Error corregido en E5 (bitácora E4, fila 14) |

**Resultado:** 44 filas coinciden exactamente, 1 coincide salvo redondeo de presentación y 1 no coincide por un motivo explicado y aceptado. Ninguna diferencia queda sin explicación. Las 5 cifras de control del cuaderno dan ✅.

## 3 · Bitácora de reconciliación

| # | Qué se encontró | Paso del método | Causa | Decisión |
|---|---|---|---|---|
| 1 | El original de CPI tiene 1.367 meses y la base SQL 191 | 2 · Filtros | Filtro de periodo (desde 2011), documentado en E4 | Se aplica el mismo filtro en ambos caminos; coincide |
| 2 | La tarjeta del tablero muestra 1.148 M y el dato es 1.148,1 M | 4 · Redondeo | El tablero redondea a millones enteros para leerse rápido | Se acepta. La cifra exacta sigue en la tabla de detalle y en el CSV |
| 3 | El mes de GTA VI tiene 19 días de bolsa y se esperaban 20 | 1 · Registros | Los precios se descargaron el 16 dic: el cierre del 17 dic aún no existía | Se acepta y se declara como **límite**: el mes de GTA VI tiene un día menos que el de GTA V (19 vs 23 días) |
| 4 | VI03 (Sensor Tower) aparece en la consulta SQL 2 y no en el tablero | 2 · Filtros | La consulta toma todos los hitos de ingresos; el tablero solo los comparables | Correcto: VI03 es una estimación de terceros, solo PS/Xbox |
| 5 | En la primera ejecución, la prueba de límite 1 no encontraba las fechas | 2 · Unidades | La prueba comparaba fechas como texto contra fechas reales (error del cuaderno, no de los datos) | Se convierten a fecha y se vuelve a ejecutar: pasa |
| 6 | Errores corregidos antes de esta etapa: semana 0 mal asignada y ventanas mensuales del indicador 5 | 3 · Fórmula | Ver bitácora de E4 (fila 14) y ficha de E5 | Ya estaban corregidos; esta reconciliación lo confirma |

## 4 · Qué queda pendiente
- Verificar **VI01 (3.790 M USD)** en el 8-K de Take-Two. Si cambia, solo hay que editar `datos/originales/hitos_ventas.csv` y ejecutar de nuevo los cuadernos 01, 02 y 03.
- Cuando exista el cierre del 17 dic 2026, la fila 21 pasará a 20 = 20.
