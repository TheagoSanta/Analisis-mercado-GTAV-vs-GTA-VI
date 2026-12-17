# E4 · Bitácora de limpieza

**Cuaderno:** `notebooks/01_limpieza.ipynb` (se ejecuta en Google Colab con *Ejecutar todo*)
**Entrada:** `datos/originales/`, que nunca se modifica
**Salida:** `datos/limpios/`: 6 tablas limpias, `en_revision.csv` y `bitacora_limpieza.csv`
**Fecha:** 17 dic 2026

## Reglas aplicadas

1. **Los originales no se tocan.** El cuaderno solo los lee. El control 2 lo verifica.
2. **Ninguna fila se borra.** Las filas con problemas se marcan y se copian a `en_revision.csv` con su motivo. Las tablas limpias tienen exactamente las mismas filas que las originales.
3. **Un dato ausente no es cero.** Los vacíos se quedan vacíos.
4. **Dinero en USD de noviembre de 2026**, con el CPI de cada mes.

## Registro de decisiones

| # | Tabla | Qué encontré | Decisión | Por qué | Filas |
|---:|---|---|---|---|---:|
| 1 | cpi | La serie empieza en 1913 | Conservar desde ene 2011 | El proyecto empieza en 2011 | 1.176 fuera del periodo |
| 2 | precios_acciones | 0 duplicados fecha+ticker, 0 precios ≤ 0 | Sin cambios | Control de calidad de E2 superado | 0 |
| 3 | precios_acciones | Hueco de 5 días entre el 26 y el 31 oct 2012 | **Se conserva, no se rellena** | La bolsa de Nueva York cerró el 29 y 30 oct 2012 por el **huracán Sandy**. Es un evento real, no un error de descarga | 2 (1 por ticker) |
| 4 | precios_acciones | Se descargaron días de margen antes y después de las ventanas | Marcar `ventana = fuera_de_ventana` | Sirven como contexto, pero no entran a los indicadores | 106 |
| 5 | precios_acciones | GTA VI solo tiene 19 días de bolsa tras el lanzamiento (GTA V tuvo 23 en su mes) | Agregar `dias_desde_lanzamiento` | Comparar **días equivalentes** en E5 | 2.398 |
| 5b | precios_acciones | Precios en USD nominales | Agregar `cierre_ajustado_usd_nov2026` | Ver el precio en dinero de hoy (los retornos en % no lo necesitan) | 2.398 |
| 6 | interes_busqueda | La columna `isPartial` de Google Trends se perdió al descargar | Reconstruir `es_parcial` con una regla: el periodo termina después del 17 dic 2026 | La última semana y el último mes están incompletos y su valor puede cambiar | 6 → revisión |
| 7 | interes_busqueda | "GTA 6" en 2011–2014 vale 0 en 138 de 140 semanas | Marcar `en_alcance = False` | GTA VI no existía; no mide interés real | 140 → revisión |
| 8 | hitos_ventas | Las cifras de 2013 están en dólares de 2013 | Agregar `valor_usd_nov2026` (solo a los ingresos) | Comparación justa. Las unidades no se ajustan | 4 |
| 9 | hitos_ventas | VI03 (Sensor Tower) mide solo PlayStation y Xbox en preventa | Marcar `comparable = False` | Es otra población; no se compara con las cifras de Take-Two | 1 → revisión |
| 10 | hitos_ventas | V03, V05 (fecha exacta) y VI01 (fuente primaria) tienen datos por confirmar | Conservar y enviar a revisión | No se inventa ni se borra | 3 → revisión |
| 11 | evidencia_ausentismo | A01, A02 y A09 no tienen país; A07 es de Reino Unido | Marcar `en_alcance = False` | Alcance confirmado: ausentismo solo en EE. UU. Quedan como contexto | 4 → revisión |
| 12 | evidencia_ausentismo | A02 es ambigua; A08 y A09 no tienen fuente primaria verificada | Enviar a revisión | No se usan como cifra firme | 3 → revisión |
| 13 | evidencia_ausentismo | Faltan porcentajes o tamaños de muestra | Se dejan vacíos | Un dato ausente no es cero | 4 |
| 14 | interes_busqueda | *(Detectado en E5)* `semanas_desde_lanzamiento` ponía como −1 la semana que contiene el lanzamiento cuando este cae a mitad de semana | Corregir la fórmula: semana 0 = la semana (domingo a sábado) que contiene el día del lanzamiento | El gráfico de "call in sick" mostraba el pico en la semana equivocada | 1.376 recalculadas |

**Total en revisión:** 157 marcas (algunas filas tienen dos motivos; por ejemplo, A09 está fuera de alcance y además sin verificar).

## Controles del cuaderno (sección 5)

| Control | Resultado |
|---|---|
| Ninguna fila se perdió en la limpieza | ✅ |
| Los originales siguen intactos (2.398 filas de precios en disco) | ✅ |
| Sin duplicados fecha+ticker | ✅ |
| CPI de sep 2013 = 234,149 y de nov 2026 = 336,040 | ✅ |
| **Cifra de control:** GTA V primer día = **1.148,1 M USD** de nov 2026 | ✅ |
| Retorno de TTWO en el mes de lanzamiento de GTA V = 0,88 %, igual que la consulta 1 de E3 | ✅ |

## Límites que deja la limpieza

- Google Trends mide **interés relativo (0–100)**, no personas. Además, el término "GTA 5" no incluye a quien buscó "GTA V".
- Las encuestas de ausentismo de GTA VI miden **intención declarada antes del lanzamiento**, no ausencias reales.
- Las cifras de GTA VI son estimaciones de la empresa, leídas por fuente secundaria.
