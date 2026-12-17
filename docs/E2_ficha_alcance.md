# E2 · Ficha de alcance y diccionario de datos

**Proyecto:** El efecto de un megalanzamiento: GTA V (2013) frente a GTA VI (2026)
**Fecha:** 17 dic 2026
**Versión:** 1.0. Puede cambiar si aparece una limitación; los cambios se anotan en la bitácora.

> Sigue el formato de la *Ficha de alcance* del Encuentro 2. Lo que todavía no está confirmado aparece como **PENDIENTE**. No se inventa ningún dato.

---

## Paso 1 de 6 · Interés y usuario

| Campo | Respuesta |
|---|---|
| **Contexto** | Industria del entretenimiento y mercado laboral. Análisis de dos lanzamientos de videojuegos de escala mundial: GTA V (17 sep 2013) y GTA VI (19 nov 2026). |
| **¿Quién usará el resultado?** | **Comité directivo de una empresa ajena a Rockstar o Take-Two**, en concreto la dirección de RR. HH./Operaciones y la dirección financiera o de inversión (ver E1). |
| **¿Real o simulado?** | ☑ **Real**. Datos públicos: bolsa, búsquedas, comunicados oficiales y estadísticas de precios. ☐ Simulado. |

## Paso 2 de 6 · Pregunta y decisión

| Campo | Respuesta |
|---|---|
| **Pregunta principal** | ¿Cómo cambiaron el mercado (acción, ingresos) y el comportamiento social (interés de búsqueda y señales de ausentismo) en los 2 años previos, el mes de lanzamiento y los 6 meses siguientes de GTA V y de GTA VI? |
| **Decisión** | **RR. HH.:** si anticipar turnos o permisos en la semana de un megalanzamiento. **Finanzas:** cuándo y cuánto exponerse a la acción, y qué ingreso esperar a 6 meses. |
| **Qué queda fuera** | Modelos predictivos. Impacto en Rockstar como empleador. Ventas por país. Efecto sobre consolas o hardware (posible ampliación). Salud o adicción de los jugadores. |

## Paso 3 de 6 · Fuentes y registros

| # | Fuente o tabla | Acceso | Periodo | Cada fila representa… | Clave(s) |
|---|---|---|---|---|---|
| 1 | `precios_acciones` · Yahoo Finance (`yfinance`) | Público | sep 2011 – mar 2014 y nov 2024 – 17 dic 2026 | El precio de cierre de un ticker (TTWO o S&P 500) en un día de bolsa | `fecha` + `ticker` |
| 2 | `interes_busqueda` · Google Trends (`pytrends`) | Público | Mismos periodos, semanal | El interés relativo (0–100) de un término de búsqueda en una semana y una región | `semana` + `termino` + `region` |
| 3 | `hitos_ventas` · comunicados de Take-Two y prensa | Público (recopilación manual) | 2013–2014 y 2026 | Un hito de ventas reportado (ingresos o unidades a una fecha) | `id_hito` |
| 4 | `cpi` · BLS, serie CUUR0000SA0 | Público | sep 2011 – nov 2026, mensual | El índice de precios al consumidor de EE. UU. en un mes | `mes` |
| 5 | `evidencia_ausentismo` · encuestas y notas de prensa | Público (recopilación manual) | 2013 y 2026 | Una cifra publicada sobre faltas o permisos por el lanzamiento | `id_evidencia` |

**Cómo se conectan las tablas:**

```
hitos_ventas.fecha  ──(mes)──>  cpi.mes                 → pasar a USD de nov 2026
precios_acciones.fecha  ──>  ventana (2a, 1a, 6m, lanzamiento, +6m)
interes_busqueda.semana ──>  ventana
evidencia_ausentismo.juego ──>  juego (GTA V / GTA VI)
```

La tabla auxiliar `ventanas` (juego, ventana, fecha_inicio, fecha_fin) asigna cada fecha a su periodo. Las ventanas están definidas en E1.

> **Ojo:** en `interes_busqueda` una fila es un *índice relativo*, no un número de personas. Google Trends no permite hablar de "cuánta gente" buscó algo.

### Diccionario de datos

**Tabla `precios_acciones`**

| Campo | Significado | Tipo | Unidad | Valores válidos | ¿Vacío? | ¿Clave? |
|---|---|---|---|---|---|---|
| fecha | Día de negociación | Fecha | AAAA-MM-DD | Días hábiles de bolsa de EE. UU. | No | Sí (con ticker) |
| ticker | Símbolo bursátil | Texto | — | `TTWO`, `^GSPC` | No | Sí (con fecha) |
| cierre_ajustado | Precio de cierre ajustado por splits y dividendos | Decimal | USD nominales | > 0 | No | No |
| volumen | Acciones negociadas en el día | Entero | acciones | ≥ 0 | No | No |

**Tabla `interes_busqueda`**

| Campo | Significado | Tipo | Unidad | Valores válidos | ¿Vacío? | ¿Clave? |
|---|---|---|---|---|---|---|
| semana | Primer día de la semana medida | Fecha | AAAA-MM-DD | Domingo de cada semana | No | Sí (con termino y region) |
| termino | Término buscado | Texto | — | `GTA 5`, `GTA 6`, `sick day`, `call in sick` | No | Sí |
| region | Zona geográfica | Texto | — | `US`, `GLOBAL` | No | Sí |
| interes | Interés relativo al máximo del periodo consultado | Entero | índice 0–100 | 0 a 100 | Sí ("<1" se guarda como 0 y se anota) | No |

**Tabla `hitos_ventas`**

| Campo | Significado | Tipo | Unidad | Valores válidos | ¿Vacío? | ¿Clave? |
|---|---|---|---|---|---|---|
| id_hito | Identificador del hito | Texto | — | `V01`, `VI01`… | No | Sí |
| juego | Lanzamiento al que pertenece | Texto | — | `GTA V`, `GTA VI` | No | No |
| fecha | Fecha a la que se refiere la cifra | Fecha | AAAA-MM-DD | ≥ fecha de lanzamiento − 90 días | No | No |
| dias_desde_lanzamiento | Días entre el lanzamiento y la fecha del hito | Entero | días | Puede ser negativo (preventa) | No | No |
| metrica | Qué se mide | Texto | — | `ingresos_retail`, `unidades` | No | No |
| valor_nominal | Cifra tal como se publicó | Decimal | USD nominales o unidades | > 0 | No | No |
| valor_usd_nov2026 | Cifra en dólares de noviembre de 2026 | Decimal | USD nov 2026 | > 0 | Sí (solo si la métrica es unidades) | No |
| tipo_fuente | Confiabilidad de la cifra | Texto | — | `oficial`, `estimacion_empresa`, `secundaria` | No | No |
| fuente_url | Enlace a la publicación | Texto | URL | URL válida | No | No |

**Tabla `cpi`**

| Campo | Significado | Tipo | Unidad | Valores válidos | ¿Vacío? | ¿Clave? |
|---|---|---|---|---|---|---|
| mes | Mes de referencia | Fecha | AAAA-MM | sep 2011 – nov 2026 | No | Sí |
| cpi | Índice de precios al consumidor (CPI-U, sin ajuste estacional) | Decimal | índice 1982-84 = 100 | > 0 | No | No |

**Tabla `evidencia_ausentismo`**

| Campo | Significado | Tipo | Unidad | Valores válidos | ¿Vacío? | ¿Clave? |
|---|---|---|---|---|---|---|
| id_evidencia | Identificador | Texto | — | `A01`… | No | Sí |
| juego | Lanzamiento | Texto | — | `GTA V`, `GTA VI` | No | No |
| pais | País de la muestra | Texto | ISO-2 | `US`, `GB`… | Sí | No |
| descripcion | Qué afirma la fuente | Texto | — | Libre | No | No |
| porcentaje | Proporción reportada | Decimal | % | 0–100 | Sí | No |
| tamano_muestra | Personas encuestadas | Entero | personas | > 0 | Sí (se anota si la fuente no lo dice) | No |
| tipo_evidencia | Fuerza de la evidencia | Texto | — | `encuesta`, `anecdota`, `estadistica_oficial` | No | No |
| fuente_url | Enlace | Texto | URL | URL válida | No | No |

## Paso 4 de 6 · Indicadores y cortes

| # | Indicador | Pregunta que responde | Población | Periodo | Unidad | Fórmula |
|---|---|---|---|---|---|---|
| 1 | **Retorno en exceso de TTWO** | ¿La acción ganó más o menos que el mercado en cada ventana? | Días de bolsa de TTWO y del S&P 500 | Cada ventana de cada juego | puntos porcentuales | (TTWO fin ÷ TTWO inicio − 1) − (S&P fin ÷ S&P inicio − 1) |
| 2 | **Ingresos del primer mes en USD de hoy** | ¿Cuánto dinero movió cada lanzamiento, comparado de forma justa? | Hitos de ventas con métrica `ingresos_retail` | Mes de lanzamiento (GTA VI con corte al 17 dic) | USD nov 2026 | valor_nominal × CPI(nov 2026) ÷ CPI(mes del hito) |
| 3 | **Ingresos proyectados a 6 meses (escenario)** | ¿Qué ingreso es razonable esperar? | GTA V: hitos reales. GTA VI: escenario | Mes de lanzamiento hasta +6 meses | USD nov 2026 | Ingreso mes 1 × (unidades GTA V a 6 meses ÷ unidades GTA V en el mes 1) |
| 4 | **Pico de señal de ausentismo** | ¿Aumentan las búsquedas de "faltar al trabajo" la semana del lanzamiento? | Semanas de `interes_busqueda`, términos `sick day` y `call in sick`, región US | 8 semanas previas frente a la semana de lanzamiento | % de variación | (interés semana de lanzamiento ÷ promedio de las 8 semanas previas) − 1 |
| 5\* | Crecimiento del interés previo | ¿Cómo creció la expectativa antes de cada lanzamiento? | Semanas de `interes_busqueda`, término del juego, región GLOBAL | 2a → 1a → 6m → lanzamiento | índice 0–100 | Promedio del interés en cada ventana (ambos juegos consultados juntos para que la escala sea comparable) |
| 6\* | Volumen anormal de TTWO | ¿Hubo más actividad en bolsa de lo normal? | Días de bolsa de TTWO | Semana de lanzamiento frente a los 3 meses previos | veces (×) | Volumen promedio de la semana ÷ volumen promedio de los 3 meses previos |

Los indicadores 1 a 4 son esenciales; 5 y 6 son opcionales y suman a la narrativa.

| Corte | ¿Qué decisión podría cambiar al verlo? |
|---|---|
| **Por juego** (GTA V frente a GTA VI) | Saber si el efecto crece de un lanzamiento a otro, lo que indica qué esperar del próximo megalanzamiento. |
| **Por ventana** (2a · 1a · 6m · lanzamiento · +6m) | Saber cuándo actuar: con cuánta anticipación ajustar turnos o posiciones en bolsa. |

## Paso 5 de 6 · Producto y aceptación

| Campo | Respuesta |
|---|---|
| **Visualización 1** | Línea del precio de TTWO normalizado (base 100 al inicio de la ventana de 2 años), GTA V y GTA VI superpuestos, alineados por "días hasta el lanzamiento". Responde: ¿cómo se movió el mercado? |
| **Visualización 2** | Barras de ingresos del mes 1 y de la proyección a 6 meses en USD de hoy, GTA V frente a GTA VI. Responde: ¿cuánto dinero movió cada uno? |
| **Visualización 3** | Línea semanal de búsquedas "sick day" en EE. UU. con el lanzamiento marcado. Responde: ¿hay señal de ausentismo? |
| **Filtro útil** | Por juego y por ventana. |
| **Narrativa** | Qué tan grande es un megalanzamiento, cuándo se siente el efecto y qué debería anticipar la dirección de una empresa. |
| **Lo acepto si…** | (a) El retorno de TTWO en el mes de lanzamiento de GTA V coincide, dentro de ±0,1 pp, con el cálculo manual desde los dos precios de cierre. (b) Los ingresos de GTA V del primer día, ajustados, dan 800 M × 1,4352 ≈ **1.148 M USD**. |

## Paso 6 de 6 · Riesgos y alternativas

| # | Riesgo o anomalía | ¿Cómo afecta mi análisis? | ¿Qué haré? |
|---|---|---|---|
| 1 | **GTA VI lleva menos de un mes** (28 días al corte) | La comparación del mes 1 es desigual frente a los 30 días de GTA V | Lo declaro y comparo también ventanas de igual duración (días 0–28 en ambos) |
| 2 | **No existe estadística oficial de ausentismo por videojuegos** | El indicador 4 es una señal indirecta, no una medición | Lo presento como "señal", con su límite, junto a las encuestas publicadas |
| 3 | **Las cifras de GTA VI son estimaciones de la empresa** (3.790 M USD el primer día, por fuente secundaria) | Pueden corregirse más adelante | Marco `tipo_fuente` y verifico contra el comunicado de Take-Two cuando sea posible |
| 4 | **Google Trends normaliza por consulta** (0–100) | Dos consultas separadas no son comparables entre sí | Consulto GTA 5 y GTA 6 juntos en la misma petición |
| 5 | **`pytrends` es una librería no oficial** y Google puede bloquearla | El notebook podría fallar en Colab | Plan B (abajo) |
| 6 | **La acción de TTWO no depende solo de GTA** (otros juegos, mercado general) | El retorno no es atribuible 100 % al lanzamiento | Uso retorno *en exceso* sobre el S&P 500 y lo digo en las conclusiones |

**Plan B:** si `yfinance` o `pytrends` fallan, el notebook lee los CSV guardados en `datos/originales/`. Esos CSV se descargan una vez desde trends.google.com o finance.yahoo.com y se suben a la carpeta. El análisis no depende de que la descarga en vivo funcione el día de la defensa.

## Mi alcance

| | |
|---|---|
| **Mínimo** | Indicadores 1–4 por juego y por ventana, con los dos cortes. Notebook en Colab con los gráficos y reconciliación de cada indicador. |
| **Ampliación** | Indicadores 5 y 6. Dashboard web decorado. Tablero en Power BI (se decide al final). |
| **Fuera** | Predicción con modelos, ventas por país, efecto en hardware y salud de los jugadores. |
| **Pendiente** | (1) Confirmar las cifras de unidades de GTA V a ~1 y ~6 meses en comunicados de Take-Two. (2) Verificar los 3.790 M USD de GTA VI en fuente oficial. (3) Confirmar el alcance geográfico: propuesta de EE. UU. para ausentismo y global para interés. (4) Encuestas de ausentismo de 2013 y 2026 con su tamaño de muestra. |

## Mi primer control de calidad

Revisaré que en `precios_acciones` no se repita ninguna combinación `fecha` + `ticker` y que no haya huecos de más de 4 días seguidos sin datos (los fines de semana largos son normales; más días indican un error de descarga). En `hitos_ventas` revisaré que toda cifra tenga `fuente_url`.

---

### ¿Mi ficha está lista?

- [x] Tengo usuario, pregunta, periodo, qué representa una fila y mis fuentes.
- [x] Describí al menos tres campos en el diccionario (5 tablas, 27 campos).
- [x] Definí cuatro indicadores con población, periodo y unidad.
- [x] Elegí dos cortes y anoté tres riesgos con un plan B.
- [x] Separé mínimo, ampliación, fuera y pendiente.
- [x] Lo que no sé quedó como PENDIENTE; no inventé nada.
