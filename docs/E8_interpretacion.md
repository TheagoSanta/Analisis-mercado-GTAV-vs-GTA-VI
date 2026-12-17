# E8 · Interpretación · 3 hallazgos y 2 recomendaciones
**Proyecto:** GTA V (2013) frente a GTA VI (2026) · **Fecha:** 17 dic 2026
**Para quién:** una empresa que **no** es Rockstar ni Take-Two y quiere decidir qué hacer ante un megalanzamiento de entretenimiento (área de RR. HH./Operaciones y área de Inversión/Finanzas, ver E1).

> **Cómo leer este documento.** Cada cifra viene de un indicador de E5 y fue reconciliada en E7 (se cita la columna `n` de `E7_tabla_reconciliacion.csv`). Cada hallazgo dice qué **tipo de afirmación** es:
> - **Describe:** lo que muestran los datos, sin explicar por qué.
> - **Hipótesis:** una explicación posible que los datos no prueban.
> - **Causal:** "A provocó B". **No hacemos ninguna afirmación causal.** Con dos lanzamientos no hay forma de separar el efecto del juego de todo lo demás que pasaba en el mercado.

---

## Hallazgo 1 · El mes del lanzamiento no es cuando la acción gana: en los dos casos TTWO quedó por debajo del mercado
| | GTA V (2013) | GTA VI (2026) |
|---|---|---|
| Exceso TTWO − S&P 500 en el mes de lanzamiento | **−0,78 pp** (23 días de bolsa) | **−0,58 pp** (19 días de bolsa) |
| Retorno de TTWO el día del lanzamiento | −2,02 % | −3,67 % |
| Volumen la semana del lanzamiento | 3,28 × lo normal | 2,35 × lo normal |
| Exceso 1 año antes | **+33,82 pp** | **−10,75 pp** |
| Exceso 6 meses después | +20,91 pp | aún no existe |

- **Cifras verificadas:** E7 filas 10, 14, 16, 20, 24 y 32–33 de la tabla completa (SQL = pandas = tablero). El retorno del día del lanzamiento sale del mismo cálculo del indicador 6, pero no tiene fila propia en E7.
- **Población:** días de bolsa de TTWO y del S&P 500, en las ventanas definidas en E1.
- **Tipo de afirmación:** **describe.** La lectura "el mercado ya había descontado el lanzamiento" es una **hipótesis**: encaja con los datos, pero no se prueba con ellos.
- **Límites:**
  - Son solo **dos casos**.
  - El mes de GTA VI tiene 19 días (falta el 17 dic, ver E7 fila 45).
  - Todavía no se puede saber qué hará TTWO en los 6 meses siguientes a GTA VI.
  - Antes de cada lanzamiento la acción se movió en direcciones opuestas (+33,8 pp frente a −10,8 pp un año antes), así que **no hay un patrón previo que se repita**.
  - El retorno de TTWO depende de toda la empresa, no solo de un juego.

## Hallazgo 2 · En dólares de hoy, GTA VI vendió 3,3 veces más que GTA V en su primer día
| | GTA V (2013) | GTA VI (2026) |
|---|---|---|
| Ingresos del día 1 (M USD de nov 2026) | **1.148,1** | **3.790,0** |
| Relación GTA VI ÷ GTA V | | **3,30 ×** (en dólares de cada año sería 4,74 ×) |
| Ingresos a 6 meses (M USD de nov 2026) | 2.816 (real/estimado) | **5.343 – 9.294** (escenarios) |

- **Cifras verificadas:** E7 filas 26 y 29 (los tres caminos) y 37–41 (comunicados de la SEC, CPI de FRED y factor de inflación 1,4352).
- **Población:** cifras de ventas publicadas por Take-Two. Se excluye la estimación de Sensor Tower porque no es comparable.
- **Tipo de afirmación:**
  - El **día 1 describe.**
  - Los **6 meses son una hipótesis**: un escenario construido con la curva de ventas de GTA V, no una predicción.
- **Límites:**
  - **La cifra de 3.790 M de GTA VI todavía no está verificada en el documento oficial** (8-K de Take-Two). Viene de prensa que cita a la empresa (E7 fila 42). Si cambia, la relación de 3,3 × cambia.
  - Pasar a dólares de hoy corrige la inflación, pero no el tamaño del mercado. Hoy hay más consolas, ventas digitales y jugadores que en 2013.
  - El rango del escenario a 6 meses es amplio. Se debe usar como **rango**, no como un número.

## Hallazgo 3 · La semana de GTA VI, las búsquedas de "call in sick" en EE. UU. tuvieron su máximo del periodo; con GTA V no se vio esa señal
| | GTA V (semana del 15 sep 2013) | GTA VI (semana del 15 nov 2026) |
|---|---|---|
| Interés "call in sick" (0–100) | 25 | **30** (máximo de los 2 años) |
| Frente a las 8 semanas previas | +1,5 % | **+31,9 %** |
| Frente a la misma semana del año anterior | −19,4 % | **+76,5 %** |
| Semana siguiente | — | baja a 19 |

- **Cifras verificadas:** E7 filas 30 y 31 (SQL = pandas = tablero).
- **Población:** búsquedas de Google en EE. UU. (Google Trends), semanas completas. Las encuestas de 2026 son coherentes con la señal: 18 % de los trabajadores de tiempo completo en EE. UU. planeaba tomar libre el 19 nov (BambooHR, n = 1.530) y 10 % de los gamers empleados planeaba faltar (GameSquare, n = 1.000).
- **Tipo de afirmación:**
  - El pico de búsquedas **describe.**
  - Que se deba al lanzamiento es una **hipótesis**: la semana, el pico y la caída inmediata coinciden, pero no se prueba.
- **Límites:**
  - **Una búsqueda no es una falta al trabajo.** No tenemos registros reales de ausencias.
  - Noviembre es temporada de gripe. Por eso se comparó con el año anterior, aunque eso no elimina todo el efecto.
  - Las encuestas miden **intención**, no conducta.
  - Google Trends es un índice relativo (0–100), no un número de personas.
  - Las cifras de 2013 (IGN, 46 %) vienen de una encuesta de lectores de un sitio de videojuegos y no representan a los trabajadores. Por eso no se usan.

---

## Recomendación 1 · Para RR. HH. y Operaciones
**Qué hacer:** ante el próximo megalanzamiento con fecha confirmada, abrir una **ventana de solicitud anticipada de días libres o cambios de turno** para esa semana, en vez de reaccionar con sanciones el mismo día.

| | |
|---|---|
| **Destinatario** | Dirección de RR. HH. y jefes de turno de áreas con personal joven o de turnos (atención al cliente, operaciones, tecnología) |
| **Razón** | Hallazgo 3: la intención de faltar se concentró en **una sola semana** (+31,9 %) y cayó a la siguiente. Es un pico corto y fácil de anticipar, no un problema permanente |
| **Condición** | Aplicar solo si el lanzamiento es masivo (interés global comparable al de GTA VI) **y** el área tiene operación crítica ese día. Si no se cumplen ambas, el costo de la medida no se justifica |
| **Seguimiento** | Comparar las ausencias **reales** de la empresa en la semana del lanzamiento con la misma semana del año anterior. Si la diferencia es menor al 5 %, no repetir la medida en el siguiente lanzamiento |
| **Límite** | El proyecto no midió ausencias reales; la medida es barata y reversible precisamente por eso. No es una evaluación de productividad ni de personas |

## Recomendación 2 · Para Inversión y Finanzas
**Qué hacer:** **no comprar TTWO esperando que el mes del lanzamiento la impulse** por encima del mercado. Si se planean ingresos asociados al juego (alianzas, publicidad, comercio), usar el **escenario conservador** (5.343 M USD a 6 meses) hasta que haya cifras oficiales.

| | |
|---|---|
| **Destinatario** | Comité de inversión y área de planeación financiera |
| **Razón** | Hallazgo 1: en ambos lanzamientos el mes quedó por debajo del mercado (−0,78 y −0,58 pp) y el día del lanzamiento la acción cayó. Hallazgo 2: el escenario base depende de una cifra aún no verificada |
| **Condición** | Revisar la recomendación si (a) el 8-K de Take-Two confirma o corrige los 3.790 M, o (b) en mayo de 2027 TTWO supera al S&P 500 en la ventana "6 meses después" de GTA VI, como pasó con GTA V (+20,9 pp) |
| **Seguimiento** | Ejecutar de nuevo los cuadernos 01 → 03 con datos hasta el **17 may 2027** y comparar el exceso de esa ventana con +20,9 pp. Responsable: analista del proyecto |
| **Límite** | Dos casos no forman una regla de inversión. Esto **no es una recomendación de compra o venta**: solo dice que el lanzamiento, por sí solo, no fue un buen momento de entrada en ninguno de los dos casos |

---

## Lo que este análisis **no** permite decir
- Que GTA VI "causó" ausentismo o una caída de la acción.
- Cuántas horas de trabajo se perdieron, o cuánto le costó a la economía. No hay datos de ausencias reales ni de productividad.
- Qué pasará con otros lanzamientos. Los resultados valen para estos dos casos.
