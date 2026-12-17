# E10 · Defensa · Demostración y plan de mejora
**Proyecto:** GTA V (2013) frente a GTA VI (2026) · **Fecha de la defensa:** 17 dic 2026

## 1 · Guion de la demostración (≈ 10 minutos)
> **Antes de empezar:** abre en pestañas el visualizador de Colab, el tablero web, el repositorio de GitHub y `docs/E8_interpretacion.md`. En Colab, pulsa **Ejecutar todo** al empezar a hablar: tarda 1–2 minutos y para el paso 3 ya habrá terminado.

| # | Tiempo | Qué mostrar | Qué decir (idea central) |
|---|---|---|---|
| 1 | 1 min | README en GitHub, sección 1 | "La pregunta es qué pasa con el mercado y con la gente cuando sale un juego del tamaño de GTA. El usuario es una empresa **ajena** a Take-Two: RR. HH. decide turnos y Finanzas decide exposición. No es un modelo predictivo." |
| 2 | 1 min | Estructura del repositorio y `datos/originales/` | "Cinco fuentes públicas: bolsa, Google Trends, CPI, comunicados en la SEC y encuestas. Los originales **nunca se tocan**; lo dudoso no se borra, va a `en_revision.csv` con su motivo (157 filas)." |
| 3 | 2 min | Colab: `00_visualizador_colab` ya ejecutado | "Un solo botón ejecuta limpieza, indicadores y reconciliación. Cada cuaderno termina con **TODO CORRECTO ✅**. La cifra de control: el día 1 de GTA V son **1.148,1 M USD de hoy** (800 M × 1,4352)." |
| 4 | 2 min | Tablero web: tarjetas y gráficos | "En dólares de hoy, GTA VI vendió **3,3 veces** lo de GTA V el día 1. En el mes del lanzamiento TTWO **no le ganó al mercado** en ninguno de los dos casos. Y la semana de GTA VI, 'call in sick' en EE. UU. tuvo su **máximo de dos años**." |
| 5 | 1,5 min | Colab, sección 6 (reconciliación) | "Cada cifra se calculó por tres caminos: SQL sobre originales, pandas sobre la base limpia y el tablero. **44 de 46 coinciden exactamente**; las otras dos están explicadas: un redondeo de pantalla y un día de bolsa (17 dic) que todavía no existía al descargar." |
| 6 | 1,5 min | `E8_interpretacion.md` | "Dos recomendaciones: RR. HH., abrir una ventana anticipada de permisos y medir ausencias reales; Finanzas, no esperar que el mes del lanzamiento impulse la acción y planear con el escenario conservador." |
| 7 | 1 min | Sección 3 de este documento | "Límites: son dos casos, una búsqueda no es una falta y la cifra de GTA VI falta verificarla en el 8-K. El plan de mejora dice cómo cerrar cada uno." |

**Plan B si Colab o internet fallan:**
- Los cuadernos 01, 02 y 03 ya están guardados **con sus resultados** en `notebooks/`, en Drive y en GitHub (se ven sin ejecutar nada).
- Los gráficos están en `tablero/graficos/`.

## 2 · Preguntas probables y respuesta corta
| Pregunta | Respuesta |
|---|---|
| ¿Por qué dólares de noviembre de 2026? | Para comparar 2013 y 2026 de forma justa. CPI-U de FRED/BLS: factor 1,4352. Sin ajuste, la relación sería 4,7× en vez de 3,3×. |
| ¿El juego causó el pico de "call in sick"? | No lo afirmamos. Coincide la semana, el pico y la caída inmediata, pero noviembre es temporada de gripe. Por eso comparamos con el año anterior (+76,5 %) y lo llamamos hipótesis. |
| ¿Por qué no se ve el impacto en la acción? | Una hipótesis es que el mercado ya lo había descontado. Con GTA V, la acción subió +33,8 pp en el año previo; con GTA VI bajó. No hay un patrón previo que se repita y son solo dos casos. |
| ¿Cómo sabes que las cifras están bien? | Por la reconciliación (E7): tres caminos independientes, una prueba de rutina a mano (0,88 %) y tres pruebas de límite. |
| ¿Qué tan confiable es la proyección a 6 meses? | Es un **escenario**, no una predicción: aplica la curva de GTA V a GTA VI. Por eso se muestra como rango (5.343 – 9.294 M USD). |
| ¿Qué hizo la IA y qué hiciste tú? | Sección 8 del README. Yo definí la pregunta, el usuario, las ventanas, la regla de inflación y el alcance, y revisé cada entrega. La IA ayudó con la búsqueda de fuentes, el código y los borradores. Todo se verificó con las celdas de control. |
| ¿Por qué el mes de GTA VI tiene menos días? | Se cierra el 17 dic 2026 por convención (28 días) y el último cierre disponible fue el 16 dic: 19 días de bolsa frente a 23 de GTA V. Está declarado como límite. |

## 3 · Plan de mejora
| # | Mejora | Por qué | Prioridad | Esfuerzo | Cuándo | Cómo sabremos que está hecho |
|---|---|---|---|---|---|---|
| 1 | Verificar **VI01 (3.790 M USD)** en el 8-K de Take-Two | Hoy viene de prensa que cita a la empresa; sostiene el hallazgo 2 | Alta | 30 min | Esta semana | `fuente_url` apunta a sec.gov y la nota ya no dice PENDIENTE |
| 2 | Verificar fechas exactas de V03 y V05 | Afectan la curva usada en la proyección | Alta | 30 min | Esta semana | Notas sin PENDIENTE; cuadernos 01–03 en ✅ |
| 3 | Añadir el cierre del 17 dic 2026 | Completa el mes de GTA VI (20 días) | Media | 10 min | 18 dic 2026 | Fila 45 de E7 pasa a "Sí" |
| 4 | Ventana "6 meses después" de GTA VI | Hoy no existe; es la condición de revisión de la recomendación 2 | Alta | 1 h | 18 may 2027 | Ind. 1 con 10 ventanas; comparación con +20,9 pp de GTA V |
| 5 | Datos reales de ausencias | Una búsqueda no es una falta; es el límite principal del hallazgo 3 | Alta | 1 día | Ene 2027 | Fuente oficial de ausencias por enfermedad en EE. UU. (por verificar) o registros internos de la empresa usuaria |
| 6 | Más lanzamientos comparables (otros megalanzamientos) | Dos casos no forman un patrón | Media | 2–3 días | 2027 | Ind. 1 y 4 calculados para al menos 4 lanzamientos |
| 7 | Control de estacionalidad más robusto | Separar mejor el efecto gripe | Media | 4 h | 2027 | Comparar con el promedio de la misma semana en 3 años previos |
| 8 | Sensibilidad del precio supuesto de GTA V ($59,99) | Afecta la base de la proyección | Baja | 1 h | 2027 | Tabla con ±10 % en el precio y su efecto en los escenarios |
| 9 | Tablero en el formato pedido por el curso (Power BI o Google Sheets) | E6 pide .pbix o Google Sheets; hoy el tablero es web | **Por decidir** | 1–2 h | Antes de entregar | Archivo en `tablero/` con las mismas cifras de E7 |

## 4 · Decisión pendiente: ¿Power BI?
Al inicio se acordó decidir al final si se usa Power BI. Hoy el tablero es web (E6) y cumple el papel de tercer camino en la reconciliación, pero el enunciado de E6 pide **.pbix o Google Sheets**. Opciones:
- **Google Sheets:** se puede construir desde los CSV de `tablero/` con las mismas cifras reconciliadas.
- **Power BI:** requiere Power BI Desktop (Windows) en el computador del autor: se entregan los CSV, las medidas DAX y una guía de montaje.
- **Ninguno:** se justifica el tablero web como la "mejora elegida" y se acepta el riesgo de que no cuente como formato válido.
