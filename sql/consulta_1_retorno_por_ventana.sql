-- =====================================================================
-- E3 · Consulta 1 · Retorno de TTWO frente al S&P 500 en cada ventana
-- Indicador 1 (E2): retorno en exceso = retorno TTWO − retorno S&P 500
-- Pregunta: ¿la acción de Take-Two ganó más o menos que el mercado
--           antes, durante y después de cada lanzamiento?
-- Población: días de bolsa con precio de cierre ajustado (TTWO y ^GSPC)
-- Tablas: precios_acciones (una fila = un ticker en un día)
--         ventanas         (una fila = un periodo de análisis de un juego)
-- =====================================================================

-- Paso 1: asignar cada día de bolsa a su juego y ventana (JOIN por rango de fechas)
WITH dias_en_ventana AS (
    SELECT v.juego, v.ventana, v.orden,
           p.ticker, p.fecha, p.cierre_ajustado
    FROM precios_acciones p
    JOIN ventanas v
      ON date(p.fecha) BETWEEN v.fecha_inicio AND v.fecha_fin
),
-- Paso 2: marcar el primer y el último día de bolsa de cada ventana
extremos AS (
    SELECT *,
           ROW_NUMBER() OVER (PARTITION BY juego, ventana, ticker ORDER BY fecha ASC)  AS n_asc,
           ROW_NUMBER() OVER (PARTITION BY juego, ventana, ticker ORDER BY fecha DESC) AS n_desc,
           COUNT(*)     OVER (PARTITION BY juego, ventana, ticker)                     AS dias_bolsa
    FROM dias_en_ventana
),
-- Paso 3: retorno de cada ticker = cierre final ÷ cierre inicial − 1
retornos AS (
    SELECT juego, ventana, orden, ticker, dias_bolsa,
           MAX(CASE WHEN n_asc  = 1 THEN cierre_ajustado END) AS cierre_inicio,
           MAX(CASE WHEN n_desc = 1 THEN cierre_ajustado END) AS cierre_fin
    FROM extremos
    GROUP BY juego, ventana, orden, ticker, dias_bolsa
)
-- Paso 4: poner TTWO y S&P lado a lado y calcular el exceso (en puntos porcentuales)
SELECT t.juego,
       t.ventana,
       t.dias_bolsa,
       ROUND(t.cierre_inicio, 2)                                   AS ttwo_inicio_usd,
       ROUND(t.cierre_fin, 2)                                      AS ttwo_fin_usd,
       ROUND((t.cierre_fin / t.cierre_inicio - 1) * 100, 2)        AS retorno_ttwo_pct,
       ROUND((s.cierre_fin / s.cierre_inicio - 1) * 100, 2)        AS retorno_sp500_pct,
       ROUND(((t.cierre_fin / t.cierre_inicio) -
              (s.cierre_fin / s.cierre_inicio)) * 100, 2)          AS exceso_pp
FROM retornos t
JOIN retornos s
  ON s.juego = t.juego AND s.ventana = t.ventana AND s.ticker = '^GSPC'
WHERE t.ticker = 'TTWO'
ORDER BY t.juego, t.orden;

-- Nota: los precios son USD nominales. Un retorno (%) no necesita ajuste
-- por inflación para compararse dentro de la misma ventana.
