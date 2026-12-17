# E3 · Consultas SQL

**Motor:** SQLite (corre igual en Google Colab, sin instalar nada).
**Base:** `sql/gta.db`, creada con `python sql/cargar_base.py` a partir de los CSV de `datos/originales/`. Los CSV originales no se modifican.

## Origen de los datos (descargados el 17 dic 2026)

| Tabla | Filas | Fuente | Cómo se obtuvo |
|---|---:|---|---|
| `precios_acciones` | 2.398 | Yahoo Finance | `yfinance`, TTWO y ^GSPC, sep 2011–abr 2014 y nov 2024–16 dic 2026 (1.199 por ticker) |
| `interes_busqueda` | 1.376 | Google Trends | `pytrends`, 5 consultas (ver abajo) |
| `cpi` | 191 | FRED / BLS, serie CPIAUCNS | Descarga CSV, desde ene 2011 |
| `hitos_ventas` | 8 | Comunicados de Take-Two (SEC) y prensa | Recopilación manual, con enlace en cada fila |
| `evidencia_ausentismo` | 9 | Encuestas y prensa | Recopilación manual, con enlace en cada fila |
| `ventanas` | 9 | Definición propia (E1) | 5 ventanas de GTA V y 4 de GTA VI |

Consultas de Google Trends (`consulta`):

| Consulta | Términos | Región | Periodo | Filas |
|---|---|---|---|---:|
| `juegos_global_mensual` | GTA 5, GTA 6 | Global | 2011–2026, mensual | 368 |
| `juegos_global_gtav` | GTA 5, GTA 6 | Global | sep 2011–abr 2014, semanal | 280 |
| `juegos_global_gtavi` | GTA 5, GTA 6 | Global | nov 2024–dic 2026, semanal | 224 |
| `ausentismo_us_gtav` | sick day, call in sick | EE. UU. | sep 2011–abr 2014, semanal | 280 |
| `ausentismo_us_gtavi` | sick day, call in sick | EE. UU. | nov 2024–dic 2026, semanal | 224 |

---

## Consulta 1 · Retorno de TTWO frente al S&P 500 por ventana

Archivo: [`consulta_1_retorno_por_ventana.sql`](consulta_1_retorno_por_ventana.sql) · Indicador 1

| Conteo | Filas |
|---|---:|
| Filas en `precios_acciones` | 2.398 |
| Filas que caen dentro de alguna ventana (JOIN por rango de fechas) | 2.292 (1.146 por ticker) |
| Filas fuera de las ventanas (márgenes descargados de más) | 106 |
| **Filas del resultado** (una por juego y ventana) | **9** |

Resultado:

| Juego | Ventana | Días de bolsa | TTWO inicio | TTWO fin | Retorno TTWO | Retorno S&P 500 | Exceso (pp) |
|---|---|---:|---:|---:|---:|---:|---:|
| GTA V | 2 años antes | 251 | 13,78 | 10,93 | −20,68 % | +21,73 % | −42,41 |
| GTA V | 1 año antes | 123 | 11,15 | 15,68 | +40,63 % | +6,81 % | +33,82 |
| GTA V | 6 meses antes | 127 | 15,48 | 17,35 | +12,08 % | +9,37 % | +2,71 |
| GTA V | Mes de lanzamiento | 23 | 17,00 | 17,15 | +0,88 % | +1,67 % | −0,78 |
| GTA V | 6 meses después | 102 | 17,22 | 21,95 | +27,47 % | +6,55 % | +20,91 |
| GTA VI | 2 años antes | 250 | 186,01 | 239,09 | +28,54 % | +11,84 % | +16,70 |
| GTA VI | 1 año antes | 123 | 240,46 | 242,16 | +0,71 % | +11,46 % | −10,75 |
| GTA VI | 6 meses antes | 128 | 238,14 | 216,61 | −9,04 % | −0,41 % | −8,63 |
| GTA VI | Mes de lanzamiento | 19 | 208,65 | 201,58 | −3,39 % | −2,81 % | −0,58 |

**Primera lectura** (sin conclusiones todavía; eso es E8): en el mes de lanzamiento, ninguno de los dos juegos hizo subir la acción más que el mercado (−0,78 y −0,58 pp). En el caso de GTA V, la subida fuerte llegó **antes** (1 año antes: +33,8 pp) y **después** (6 meses después: +20,9 pp). Es el patrón conocido como *"compra el rumor, vende la noticia"*.

## Consulta 2 · Hitos de ventas en dólares de noviembre de 2026

Archivo: [`consulta_2_ventas_usd_hoy.sql`](consulta_2_ventas_usd_hoy.sql) · Indicador 2

| Conteo | Filas |
|---|---:|
| Filas en `hitos_ventas` | 8 |
| Filas con métrica de ingresos (población) | 4 |
| Filas excluidas (métrica en unidades, no se ajusta por inflación) | 4 |
| Filas en `cpi` usadas en el JOIN | 2 meses (sep 2013, nov 2026) |
| **Filas del resultado** | **4** |

Resultado:

| Hito | Juego | Fecha | Día | Métrica | Fuente | Nominal (M USD) | Factor | USD nov 2026 (M) |
|---|---|---|---:|---|---|---:|---:|---:|
| V01 | GTA V | 2013-09-17 | 0 | Ingresos retail | Estimación de la empresa | 800,0 | 1,4352 | **1.148,1** |
| V02 | GTA V | 2013-09-19 | 2 | Ingresos retail (3 días) | Estimación de la empresa | 1.000,0 | 1,4352 | **1.435,2** |
| VI03 | GTA VI | 2026-11-18 | −1 | Preventa (Sensor Tower) | Secundaria | 2.360,0 | 1,0000 | 2.360,0 |
| VI01 | GTA VI | 2026-11-19 | 0 | Ingresos retail | Estimación de la empresa | 3.790,0 | 1,0000 | **3.790,0** |

✅ **Control de aceptación de E2 cumplido:** V01 = 800 × 1,4352 = 1.148,1 M USD.

**Primera lectura:** en dólares de hoy, el primer día de GTA VI (3.790 M) equivale a **3,3 veces** el de GTA V (1.148 M). La prensa habla de "casi 5 veces" porque compara dólares nominales (3.790 ÷ 800 = 4,7). Esa diferencia ya es un hallazgo útil para la dirección: **sin ajustar por inflación, la comparación exagera el crecimiento en un 43 %**.

---

## Controles de calidad hechos (primer control de E2)

| Control | Resultado |
|---|---|
| ¿Se repite alguna combinación `fecha` + `ticker`? | 0 duplicados ✅ |
| ¿Todo hito y toda evidencia tienen `fuente_url`? | Sí, 17 de 17 ✅ |
| Último día de bolsa disponible | 16 dic 2026: el cierre del 17 dic aún no existía al descargar |
| El CPI de sep 2013 y nov 2026 coincide con E2 | 234,149 y 336,040 ✅ |

## Pendientes que vienen de E3

- GTA VI tiene 19 días de bolsa en su "mes" frente a 23 de GTA V. Se comparará también por días equivalentes en E4/E5.
- Las fechas exactas de los comunicados V03 y V05 están por confirmar (afectan `dias_desde_lanzamiento`, no los valores).
- VI01 y VI02 vienen de fuentes secundarias: falta verificarlos en el 8-K de Take-Two.
