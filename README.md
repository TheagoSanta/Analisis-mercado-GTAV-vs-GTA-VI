# El efecto de un megalanzamiento: GTA V (2013) frente a GTA VI (2026)

**Proyecto final · Análisis de Datos Básico · EstudIA (UdeA)** · Versión candidata **v1.0** · 17 dic 2026
**Autor/a:** _[tu nombre]_

> ¿Qué pasa con el mercado y con la gente cuando sale un videojuego del tamaño de GTA? Este proyecto compara los dos últimos lanzamientos de la saga con datos públicos y cuenta lo que una empresa **ajena** a Rockstar o Take-Two puede aprender para decidir.

---

## 1 · Pregunta y usuario
**Pregunta:** ¿cómo cambiaron el mercado (acción de Take-Two, ingresos) y el comportamiento social (interés de búsqueda y señales de ausentismo) en los 2 años previos, el mes de lanzamiento y los 6 meses siguientes de GTA V (17 sep 2013) y de GTA VI (19 nov 2026)?

**Usuario:** el comité directivo de una empresa que no es Rockstar ni Take-Two:
- **RR. HH. y Operaciones:** ¿hay que anticipar turnos o permisos la semana del lanzamiento?
- **Inversión y Finanzas:** ¿cuándo exponerse a la acción y qué ingresos esperar a 6 meses?

No es un modelo predictivo: el objetivo son conclusiones claras, con sus límites.

## 2 · Fuentes
| Tabla | Fuente | Periodo | Filas |
|---|---|---|---|
| `precios_acciones` | Yahoo Finance (TTWO y S&P 500, cierre diario) | sep 2011 – abr 2014 y nov 2024 – 16 dic 2026 | 2.398 |
| `interes_busqueda` | Google Trends ("GTA 5"/"GTA 6" global; "call in sick"/"sick day" EE. UU.) | mismos periodos | 1.376 |
| `cpi` | FRED / BLS, CPI-U sin ajuste estacional (CPIAUCNS) | 1913 – nov 2026 | 1.367 |
| `hitos_ventas` | Comunicados de Take-Two en la SEC y prensa que los cita | 2013 y 2026 | 8 |
| `evidencia_ausentismo` | Encuestas publicadas (BambooHR, GameSquare, IGN, Opinium) | 2013 y 2026 | 9 |
| `precios_juegos` | Precio de la edición estándar al lanzamiento (Game Informer para GTA VI; tienda de PlayStation citada por prensa para GTA V) | 2013 y 2026 | 2 |
| `interes_eventos` | Google Trends: "GTA 6", "World Cup" y "Avengers Endgame" en una sola consulta global mensual; "call in sick"/"sick day" en EE. UU. alrededor de Endgame y del Mundial | ene 2017 – dic 2026 | 778 |
| `precios_dis_sp500` | Yahoo Finance (Disney y S&P 500, cierre ajustado diario) | mar 2017 – nov 2019 | 694 |
| `eventos_cifras` | Taquilla de Avengers: Endgame (Box Office Mojo / Disney) y asistencia al Mundial 2026 (FIFA citado por prensa) | 2019 y 2026 | 3 |

Cada fila de `hitos_ventas` y `evidencia_ausentismo` trae su `fuente_url`. El diccionario de datos completo (27 campos) está en `docs/E2_ficha_alcance.md`.

## 3 · Estructura
```
proyecto-gta/
├── README.md                ← este archivo
├── requirements.txt
├── datos/
│   ├── originales/          ← tal como se descargaron. NUNCA se modifican
│   └── limpios/             ← base limpia, filas en revisión y bitácora (salen del cuaderno 01)
├── sql/                     ← carga a SQLite y 2 consultas comentadas (E3)
├── notebooks/
│   ├── 00_visualizador_colab.ipynb       ← ejecuta todo en Colab y muestra resultados
│   ├── 01_limpieza.ipynb                 ← E4
│   ├── 02_indicadores_y_graficos.ipynb   ← E5 y archivos del tablero
│   ├── 03_reconciliacion.ipynb           ← E7
│   └── 04_eventos_ajenos.ipynb           ← GTA VI vs Mundial 2026 y Avengers: Endgame
├── tablero/
│   ├── ind*.csv, serie_*.csv             ← datos que lee el tablero
│   ├── eventos_*.csv                     ← datos de las pestañas Mundial y Endgame
│   ├── graficos/                         ← 8 gráficos PNG
│   ├── powerbi/                          ← 10 tablas para Power BI o Google Sheets (E6) y su LEEME
│   └── dashboard/                        ← tablero web (E6)
├── scripts/descargar_datos.py            ← vuelve a descargar las fuentes (a otra carpeta)
├── scripts/descargar_eventos.py          ← igual, para los datos del Mundial y de Endgame
├── scripts/exportar_powerbi.py           ← arma tablero/powerbi/ desde los CSV del tablero
└── docs/                    ← fichas E1, E2, E4, E5, E7, E8 y E10
```

| Entregable | Dónde |
|---|---|
| E1 Oportunidades | `docs/E1_oportunidades.md` |
| E2 Delimitación | `docs/E2_ficha_alcance.md`, `docs/E2_inflacion.md` |
| E3 Consultas SQL | `sql/` (`E3_consultas.md` explica las dos consultas) |
| E4 Limpieza | `datos/`, `notebooks/01_limpieza.ipynb`, `docs/E4_bitacora.md` |
| E5 Indicadores | `docs/E5_indicadores.md`, `notebooks/02_indicadores_y_graficos.ipynb` |
| E6 Tablero | `tablero/` (mejora elegida: tablero web con tarjetas, filtros y tooltips, más dos pestañas de comparación con eventos ajenos). Tablas listas para Power BI o Google Sheets en `tablero/powerbi/` |
| E7 Reconciliación | `docs/E7_reconciliacion.md`, `docs/E7_tabla_reconciliacion.csv`, `notebooks/03_reconciliacion.ipynb` |
| E8 Interpretación | `docs/E8_interpretacion.md` |
| E9 Portafolio | este README y la versión `v1.0` |
| E10 Defensa | `docs/E10_defensa.md` |

## 4 · Cómo reproducirlo
**En Google Colab (recomendado, un solo cuaderno)**
Abre `notebooks/00_visualizador_colab.ipynb` desde Drive → *Entorno de ejecución → Ejecutar todo*. Ejecuta 01 → 02 → 03 → 04 sobre la carpeta `Entregable GTAVI` de tu Drive y muestra controles, indicadores, gráficos y reconciliación.

**En Google Colab (paso a paso)**
1. Sube la carpeta del proyecto a tu Drive (o sube `proyecto-gta.zip` a `/content`).
2. Abre `notebooks/01_limpieza.ipynb` → *Entorno de ejecución → Ejecutar todo*. Si pide permiso para montar Drive, acéptalo.
3. Repite con `02_indicadores_y_graficos.ipynb`, `03_reconciliacion.ipynb` y `04_eventos_ajenos.ipynb`, en ese orden.

**En tu computador**
```bash
pip install -r requirements.txt
python sql/cargar_base.py          # crea sql/gta.db desde datos/originales
jupyter nbconvert --to notebook --execute --inplace notebooks/01_limpieza.ipynb
jupyter nbconvert --to notebook --execute --inplace notebooks/02_indicadores_y_graficos.ipynb
jupyter nbconvert --to notebook --execute --inplace notebooks/03_reconciliacion.ipynb
jupyter nbconvert --to notebook --execute --inplace notebooks/04_eventos_ajenos.ipynb
```
Los cuadernos leen los CSV guardados, así que **no necesitan internet**. `scripts/descargar_datos.py` solo hace falta para actualizar los datos y escribe en `datos/descarga_nueva/`, nunca en `datos/originales/`.

## 5 · Cifra de control ✅
**Ingresos del día 1 de GTA V en dólares de hoy = 1.148,1 M USD**
(800 M USD de sep 2013 × CPI nov 2026 336,040 ÷ CPI sep 2013 234,149 = × 1,4352)

Cada cuaderno termina con una celda de controles que debe decir **TODO CORRECTO ✅**. La cifra sale igual por SQL, por pandas y en el tablero (E7).

## 6 · Decisiones
| Decisión | Por qué |
|---|---|
| Todo el dinero en **USD de noviembre de 2026** (CPI-U) | Para comparar 2013 y 2026 de forma justa |
| El "mes de lanzamiento" de GTA VI se cierra el **17 dic 2026** | Es la fecha de corte del proyecto (28 días) |
| Ventanas: 2 años, 1 año y 6 meses antes, el mes del lanzamiento y 6 meses después | Pedido del usuario. Se comparan los mismos tramos en los dos juegos |
| Retorno **en exceso** frente al S&P 500 | Para separar a Take-Two del movimiento general del mercado |
| Ausentismo solo en **EE. UU.**; interés de búsqueda **global** | El idioma de los términos y la fuente de las encuestas son de EE. UU. |
| No se borran filas: las dudosas van a `en_revision.csv` con su motivo (157 filas) | Regla del curso; así se puede auditar todo |
| La proyección a 6 meses es un **escenario** (conservador y base) con la curva de GTA V | No hay datos para predecir; se muestra como rango |
| Se usa "call in sick" como señal principal y se compara con el año anterior | "Sick day" se mezcla más con la gripe estacional |
| No se usó Power BI | El tablero web cumple el papel del tercer camino en E7. Queda abierto (ver E10) |

Todas las decisiones de limpieza (14) están en `docs/E4_bitacora.md`.

## 7 · Hallazgos y límites
| # | Hallazgo | Tipo | Límite principal |
|---|---|---|---|
| 1 | En el **mes del lanzamiento**, TTWO quedó **por debajo del mercado** en los dos casos (−0,78 y −0,58 pp) | Describe | Son solo 2 casos; los 6 meses después de GTA VI aún no existen |
| 2 | En dólares de hoy, GTA VI vendió **3,3 ×** lo de GTA V el día 1 (3.790 frente a 1.148 M USD) | Describe (día 1) e hipótesis (6 meses) | Falta verificar los 3.790 M en el 8-K de Take-Two |
| 3 | La semana de GTA VI, las búsquedas de "call in sick" en EE. UU. tuvieron su **máximo del periodo** (+31,9 % frente a las 8 semanas previas); con GTA V no hubo esa señal | Describe; que lo causara el juego es hipótesis | Una búsqueda no es una falta; noviembre es temporada de gripe |

**Recomendaciones** (detalle en `docs/E8_interpretacion.md`):
1. **RR. HH.:** abrir una ventana anticipada de permisos o cambios de turno para la semana de un megalanzamiento y medir las ausencias reales.
2. **Finanzas:** no esperar que el mes del lanzamiento impulse la acción; planear con el escenario conservador hasta tener cifras oficiales. No es una recomendación de compra o venta.

**Comparación con eventos ajenos** (pestañas del tablero y cuaderno 04; mismo método):
| Frente a | Atención en Google (mes del evento, misma consulta) | "call in sick" EE. UU., semana del evento | Empresa vs S&P 500, mes del evento | Escala |
|---|---|---|---|---|
| **Mundial 2026** | Mundial 100 · GTA VI 22 | Mundial −4,0 % · GTA VI +31,9 % | No aplica (la FIFA no cotiza) | 6,81 M de espectadores en 39 días |
| **Avengers: Endgame** | Endgame 5 · GTA VI 22 | Endgame −3,2 % · GTA VI +31,9 % | Disney −1,2 pp · TTWO −0,6 pp | Estreno 1.608 M y total 3.679 M USD de hoy, frente a 3.790 M de GTA VI en un día |

Lectura: más atención no significa más ausencias (el Mundial se buscó más, pero solo GTA VI movió el "call in sick"), y en los tres estrenos medidos con acción la empresa quedó por debajo del mercado en el mes del estreno. Límites: "World Cup" solo cuenta búsquedas en inglés; la serie de Endgame es otra consulta (se compara en índice); un juego cuesta unas 6 veces más que una entrada de cine.

**Lo que este proyecto no permite decir:** que el juego *causó* ausentismo o caídas en bolsa, ni cuántas horas de trabajo se perdieron.

## 8 · Aportes y uso de IA
- **Autor/a:** definió la pregunta, el usuario, las ventanas, la regla de inflación, el alcance geográfico y la fecha de corte. Revisó y aprobó cada entregable.
- **IA (Claude, de Anthropic):** se usó como asistente para:
  - buscar fuentes;
  - escribir el código de descarga, limpieza, SQL, indicadores y reconciliación;
  - redactar borradores de las fichas;
  - construir el tablero web.

  Todo el código se ejecutó y verificó con las celdas de control.
- **Errores detectados y corregidos durante el proceso:**
  - la semana 0 estaba mal asignada;
  - las ventanas mensuales del indicador 5 incluían meses parciales;
  - un conteo de la bitácora estaba mal;
  - un título de gráfico afirmaba más de lo que mostraban los datos;
  - una prueba de la reconciliación comparaba fechas como texto.

  Están documentados en las bitácoras de E4 y E7.

## 9 · Versiones
| Versión | Fecha | Cambios |
|---|---|---|
| v0.1 | 17 dic 2026 | E1–E3: oportunidades, ficha de alcance, descarga de datos y consultas SQL |
| v0.2 | 17 dic 2026 | E4–E5: limpieza, indicadores y gráficos; corrección de la semana 0 |
| v0.3 | 17 dic 2026 | E6–E7: tablero web y reconciliación por tres caminos |
| **v1.0** | 17 dic 2026 | E8–E10: interpretación, README, plan de mejora. **Versión candidata para la defensa** |
| v1.1 | 17 dic 2026 | Tablero con estética de los sitios de juego, conclusiones simples y pestañas de comparación con el Mundial 2026 y Avengers: Endgame (cuaderno 04) |
