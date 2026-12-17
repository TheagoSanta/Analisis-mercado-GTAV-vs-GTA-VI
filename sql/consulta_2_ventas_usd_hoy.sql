-- =====================================================================
-- E3 · Consulta 2 · Hitos de ventas en dólares de noviembre de 2026
-- Indicador 2 (E2): ingresos en USD de hoy = valor nominal × CPI(nov 2026) ÷ CPI(mes del hito)
-- Pregunta: ¿cuánto dinero movió cada lanzamiento, comparado de forma justa?
-- Población: hitos con métrica de ingresos (las unidades no se ajustan)
-- Tablas: hitos_ventas (una fila = una cifra publicada)
--         cpi          (una fila = un mes del índice de precios de EE. UU.)
-- =====================================================================

WITH cpi_hoy AS (                         -- índice de referencia: noviembre 2026
    SELECT cpi AS cpi_ref FROM cpi WHERE mes = '2026-11'
)
SELECT h.id_hito,
       h.juego,
       h.fecha,
       h.dias_desde_lanzamiento,
       h.metrica,
       h.tipo_fuente,
       ROUND(h.valor_nominal / 1e6, 1)                         AS valor_nominal_musd,
       c.cpi                                                  AS cpi_mes_hito,
       ROUND(r.cpi_ref / c.cpi, 4)                            AS factor_inflacion,
       ROUND(h.valor_nominal * r.cpi_ref / c.cpi / 1e6, 1)    AS valor_musd_nov2026
FROM hitos_ventas h
JOIN cpi c       ON c.mes = substr(h.fecha, 1, 7)   -- une el hito con el CPI de su mes
CROSS JOIN cpi_hoy r
WHERE h.metrica LIKE 'ingresos%'                    -- excluye hitos en unidades
ORDER BY h.juego, h.dias_desde_lanzamiento;

-- Control de aceptación (E2): V01 debe dar 800 × 1,4352 ≈ 1.148 M USD.
