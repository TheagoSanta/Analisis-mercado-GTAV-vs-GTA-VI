# E5 · Ficha de indicadores y observaciones

**Cuaderno:** `notebooks/02_indicadores_y_graficos.ipynb` (lee `datos/limpios/`; tablas en `tablero/*.csv` y gráficos en `tablero/graficos/`)
**Usuario:** comité directivo de una empresa ajena a Rockstar/Take-Two (RR. HH. y Finanzas)
**Dinero:** USD de noviembre de 2026 · **Corte:** 17 dic 2026 (GTA VI lleva 28 días)

---

## Los 4 indicadores esenciales

### Indicador 1 · Retorno en exceso de TTWO por ventana

| Campo | Definición |
|---|---|
| Pregunta | ¿Cuándo se mueve la acción de Take-Two frente al mercado: antes, durante o después del lanzamiento? |
| Población | Días de bolsa de TTWO y del S&P 500 dentro de cada ventana (sin los márgenes `fuera_de_ventana`) |
| Periodo | 5 ventanas de GTA V y 4 de GTA VI (definidas en E1) |
| Unidad | Puntos porcentuales (pp) |
| Fórmula | (TTWO último cierre ÷ TTWO primer cierre − 1) − (S&P último ÷ S&P primero − 1) |
| Gráficos | `g1_exceso_por_ventana.png` y `g1b_trayectoria_ttwo.png` |

| Ventana | GTA V | GTA VI |
|---|---:|---:|
| 2 años antes | −42,4 | +16,7 |
| 1 año antes | **+33,8** | −10,8 |
| 6 meses antes | +2,7 | −8,6 |
| **Mes de lanzamiento** | **−0,8** | **−0,6** |
| 6 meses después | **+20,9** | aún no existe |

### Indicador 2 · Ingresos en USD de hoy

| Campo | Definición |
|---|---|
| Pregunta | ¿Cuánto dinero mueve un megalanzamiento, comparado de forma justa entre 2013 y 2026? |
| Población | Hitos de ingresos comparables (se excluye VI03, de Sensor Tower) |
| Periodo | Día 1 (y 3 días para GTA V) |
| Unidad | Millones de USD de noviembre de 2026 |
| Fórmula | Valor nominal × CPI(nov 2026) ÷ CPI(mes del hito) |

| Hito | Nominal | **USD de hoy** |
|---|---:|---:|
| GTA V · día 1 | 800 | **1.148** |
| GTA V · 3 días | 1.000 | 1.435 |
| GTA VI · día 1 | 3.790 | **3.790** |
| **GTA VI ÷ GTA V (día 1)** | 4,74× | **3,30×** |

### Indicador 3 · Mes 1 y proyección a 6 meses (escenario)

| Campo | Definición |
|---|---|
| Pregunta | ¿Qué ingreso es razonable esperar de GTA VI a 6 meses, si se comporta como GTA V? |
| Población | GTA V: reportes de unidades de Take-Two (sell-in) × 59,99 USD. GTA VI: día 1 × razones de GTA V |
| Periodo | Día 1 → mes 1 → 6 meses (día 180) |
| Unidad | Millones de USD de noviembre de 2026 |
| Fórmula | Razones de GTA V: mes 1 ÷ día 1 = **2,175** · 3 días ÷ día 1 = **1,250** · 6 meses ÷ mes 1 = **1,128** |
| Gráfico | `g3_ingresos_y_proyeccion.png` |

| | Día 1 | Mes 1 | 6 meses |
|---|---:|---:|---:|
| GTA V (real/estimado) | 1.148 | 2.497 | 2.816 |
| GTA VI · escenario conservador (día 1 × 1,250) | 3.790 | 4.738 | **5.343** |
| GTA VI · escenario base (día 1 × 2,175) | 3.790 | 8.242 | **9.294** |

> **Es un escenario, no una predicción.** Supone que GTA VI crece después del día 1 como lo hizo GTA V. El conservador asume que la preventa récord (32,5 M unidades) ya capturó casi toda la demanda inicial.

### Indicador 4 · Señal de ausentismo ("call in sick", EE. UU.)

| Campo | Definición |
|---|---|
| Pregunta | ¿Sube la intención de reportarse enfermo al trabajo la semana del lanzamiento? |
| Población | Semanas de Google Trends, EE. UU., término "call in sick", sin semanas parciales |
| Periodo | Semana que contiene el lanzamiento frente a (a) las 8 semanas previas y (b) la misma semana del año anterior |
| Unidad | % de variación del interés relativo |
| Fórmula | (interés semana 0 ÷ promedio de las 8 previas) − 1 · (interés semana 0 ÷ misma semana de hace 52 semanas) − 1 |
| Gráfico | `g4_call_in_sick.png` |

| | GTA V (sem. 15 sep 2013) | GTA VI (sem. 15 nov 2026) |
|---|---:|---:|
| Interés en la semana 0 | 25 | 30 |
| vs 8 semanas previas | +1,5 % | **+31,9 %** |
| vs misma semana año anterior | −19,4 % | **+76,5 %** |
| ¿Máximo de todo el periodo? | No | **Sí** (máximo en 2 años) |

## Indicadores opcionales

| # | Indicador | GTA V | GTA VI |
|---|---|---:|---:|
| 5 | Interés global en el mes de lanzamiento (0–100, misma escala) | 44 | **100** (2,3×) |
| 5 | Interés promedio 6 meses antes | 3,3 | 7,0 |
| 6 | Volumen de TTWO en la semana de lanzamiento (× promedio de 91 días) | **3,28×** | 2,35× |
| 6 | Retorno de TTWO el día del lanzamiento | −2,0 % | −3,7 % |

**Días equivalentes (0 a 27):** exceso de TTWO frente al S&P de **−2,1 pp con GTA V y −2,2 pp con GTA VI**. Comparando la misma duración, los dos lanzamientos se comportaron casi igual en bolsa.

---

## Las 2 observaciones

### Observación 1 · El mercado no premia el lanzamiento; lo descuenta antes
En ninguno de los dos casos TTWO superó al mercado en el mes del lanzamiento (−0,8 y −0,6 pp). El día de salida cayó en ambos (−2,0 % y −3,7 %), aunque el volumen se triplicó. Con GTA V, la ganancia fuerte ocurrió **12 a 6 meses antes** (+33,8 pp) y **en los 6 meses siguientes** (+20,9 pp), cuando se confirmaron las ventas.
**Matiz:** con GTA VI el patrón previo no se repitió: la acción quedó por debajo del mercado en el último año (−10,8 y −8,6 pp). Una explicación posible son los dos retrasos de la fecha (de 2025 a mayo de 2026 y luego a noviembre de 2026), pero es una **hipótesis**: los datos muestran el movimiento, no su causa.

### Observación 2 · La señal de ausentismo aparece con GTA VI y no con GTA V
"call in sick" en EE. UU. subió **+31,9 %** la semana del lanzamiento de GTA VI y marcó el máximo de 2 años. Frente a la misma semana de 2025 subió **+76,5 %**, así que no se explica solo por la temporada de gripe. Con GTA V no hubo señal (+1,5 %). Las encuestas previas son coherentes con esto: 18 % de trabajadores de EE. UU. planeaba tomar el día (BambooHR, n = 1.530) y 10 % de gamers empleados planeaba faltar (GameSquare, n = 1.000).
**Límite:** es interés de búsqueda relativo, no ausencias contadas. La semana siguiente la señal volvió a niveles normales (19): el efecto dura días, no semanas.

---

## Controles (cuaderno 02, sección 10)

| Control | Resultado |
|---|---|
| Ind. 1 · GTA V, mes de lanzamiento = −0,78 pp (igual a la consulta 1 de E3) | ✅ |
| Ind. 1 · GTA VI, 1 año antes = −10,75 pp (igual a la consulta 1 de E3) | ✅ |
| Ind. 2 · GTA V día 1 = 1.148,1 M (cifra de control de E4) | ✅ |
| Ind. 2 · GTA VI día 1 = 3.790,0 M (consulta 2 de E3) | ✅ |
| Ind. 3 · El escenario base es mayor que el conservador | ✅ |
| Ind. 4 · Ninguna semana parcial entra al cálculo | ✅ |

## Errores encontrados y corregidos durante E5

1. **Indicador 5:** los meses se asignaban a la ventana por su primer día, así que sep 2013 caía en "6 meses antes", y además entraba dic 2026, que es parcial. Ahora se asignan por "meses desde el lanzamiento" y se excluyen los parciales.
2. **Semana 0 mal calculada en E4:** cuando el lanzamiento cae a mitad de semana, la semana que lo contiene quedaba como −1. Se corrigió en `01_limpieza.ipynb` (ver bitácora E4, fila 14). La tabla del indicador 4 no estaba afectada; el gráfico sí.
3. **Título del gráfico 1:** decía "la acción sube antes del lanzamiento", pero eso solo se cumple con GTA V. Se cambió por una frase que los datos de ambos juegos respaldan.
