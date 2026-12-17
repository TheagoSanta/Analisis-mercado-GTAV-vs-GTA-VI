# Tablas para Power BI o Google Sheets (E6)

Estas 10 tablas contienen toda la información del tablero web: GTA V vs GTA VI, GTA VI vs Mundial 2026 y GTA VI vs Avengers: Endgame.
Salen de `scripts/exportar_powerbi.py`, que lee los mismos CSV que el tablero y termina con controles **TODO CORRECTO ✅**. Si cambian los datos, vuelve a ejecutar el script.

**Formato:** UTF-8, punto decimal y fechas `AAAA-MM-DD`. Todo el dinero está en **USD de noviembre de 2026**, salvo los precios "de su época".

## Las tablas
| Archivo | Una fila es… | Para qué visual |
|---|---|---|
| `dim_evento.csv` | un evento (GTAV, GTAVI, MUNDIAL26, ENDGAME), con su fecha, empresa y color | segmentador y colores |
| `dim_ventana.csv` | un periodo (2 años antes … 6 meses después), con su orden | eje de los gráficos de bolsa |
| `hechos_kpi.csv` | una cifra clave (36), con unidad, fuente y estado (verificado o pendiente) | tarjetas y ficha de cada juego |
| `hechos_retornos.csv` | empresa × periodo: retorno de la empresa, del S&P 500, diferencia en pp y "si invierto 100 USD" | barras de exceso |
| `hechos_ingresos.csv` | juego × punto (día 1, mes 1, 6 meses); los escenarios de GTA VI están marcados | barras de ingresos |
| `hechos_precio_ttwo.csv` | un día de bolsa: índice de TTWO (100 = primer día de "2 años antes") | línea de trayectoria |
| `hechos_busqueda_mensual.csv` | evento × mes: interés en Google (0–100) | líneas de interés |
| `hechos_call_in_sick_semanal.csv` | evento × semana: búsquedas de "call in sick" en EE. UU. e índice 100 = 8 semanas previas | líneas de "call in sick" |
| `hechos_encuestas.csv` | una encuesta o anécdota, con muestra y fuente | tabla de encuestas |
| `conclusiones.csv` | una conclusión por comparación y tema | cuadros de texto |

## Cargar en Power BI Desktop
1. *Obtener datos → Texto/CSV* y abre las 10 tablas. Si los decimales salen mal (por ejemplo, 1148.1 leído como 11481), usa *Transformar datos → Cambiar tipo → Usar configuración regional → Inglés (Estados Unidos)*.
2. En *Modelo*, crea estas relaciones (de uno a varios, dirección simple):
   - `dim_evento[id_evento]` → `id_evento` de cada tabla `hechos_*`
   - `dim_ventana[ventana]` → `hechos_retornos[ventana]`
3. Ordena `dim_ventana[nombre_ventana]` por `dim_ventana[orden]` y `hechos_ingresos[punto]` por `orden_punto`.
4. Una medida útil para las tarjetas:
   ```DAX
   Valor KPI = SELECTEDVALUE(hechos_kpi[valor])
   ```
   Filtra la tarjeta por `hechos_kpi[indicador]`.

**Ojo con las búsquedas:** `hechos_busqueda_mensual` tiene **dos consultas distintas** de Google Trends (columna `consulta`). Filtra siempre por una sola: sus escalas 0–100 no se pueden mezclar. En `hechos_call_in_sick_semanal`, compara eventos con `indice_base100`, no con `interes_0_100`.

## Páginas sugeridas (igual que el tablero web)
1. **GTA V vs GTA VI:** segmentador de `dim_evento` (GTAV, GTAVI); tarjetas de `hechos_kpi`; barras de `hechos_retornos[exceso_pp]` por `nombre_ventana`; línea de `hechos_precio_ttwo`; barras de `hechos_ingresos`; líneas de búsqueda (consulta "GTA 5 vs GTA 6") y de "call in sick"; tabla de `hechos_encuestas`; `conclusiones` filtradas por "GTA V vs GTA VI".
2. **GTA VI vs Mundial 2026:** tarjetas de GTAVI y MUNDIAL26; línea de búsqueda (consulta con World Cup); línea de `indice_base100`; conclusiones.
3. **GTA VI vs Avengers: Endgame:** tarjetas de GTAVI y ENDGAME; barras de `exceso_pp` de GTAVI y ENDGAME; líneas de búsqueda y de "call in sick"; conclusiones.

## Cargar en Google Sheets
*Archivo → Importar → Subir*, una hoja por CSV (*Insertar hojas nuevas*). Para gráficos, selecciona las columnas y usa *Insertar → Gráfico*; para separar eventos, usa una tabla dinámica con `id_evento` en columnas.

## Límites que deben verse en el informe
- La cifra de 3.790 M de GTA VI está pendiente de verificar en el 8-K de Take-Two (columna `estado`).
- "call in sick" es una búsqueda, no una ausencia real.
- "World Cup" solo cuenta búsquedas en inglés.
- Los ingresos de GTA VI a 6 meses son escenarios, no predicciones.
