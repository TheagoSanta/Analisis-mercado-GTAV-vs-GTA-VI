"""Exporta el tablero a tablas planas para Power BI o Google Sheets (E6).

Lee solo los CSV que ya usa el tablero (tablero/*.csv y datos/limpios/) y escribe en tablero/powerbi/:
  dim_evento, dim_ventana, hechos_kpi, hechos_retornos, hechos_ingresos, hechos_precio_ttwo,
  hechos_busqueda_mensual, hechos_call_in_sick_semanal, hechos_encuestas, conclusiones.
Formato: UTF-8 con BOM, punto decimal, fechas AAAA-MM-DD. Al final comprueba las cifras clave.
"""
import pathlib
import pandas as pd

RAIZ = pathlib.Path(__file__).resolve().parents[1]
TAB, LIM, OUT = RAIZ / "tablero", RAIZ / "datos" / "limpios", RAIZ / "tablero" / "powerbi"
OUT.mkdir(exist_ok=True)
leer = lambda n: pd.read_csv(TAB / n)
guardar = lambda df, n: df.to_csv(OUT / f"{n}.csv", index=False, encoding="utf-8-sig")
ID = {"GTA V": "GTAV", "GTA VI": "GTAVI", "Mundial 2026": "MUNDIAL26", "Avengers: Endgame": "ENDGAME"}

# ── Dimensiones ─────────────────────────────────────────────
dim_evento = pd.DataFrame([
    ("GTAV", "GTA V", "Videojuego", "2013-09-17", "Take-Two Interactive", "TTWO", True, "#7ed957"),
    ("GTAVI", "GTA VI", "Videojuego", "2026-11-19", "Take-Two Interactive", "TTWO", True, "#ff3d8b"),
    ("MUNDIAL26", "Mundial 2026", "Torneo deportivo", "2026-06-11", "FIFA (no cotiza en bolsa)", "", False, "#38c8f0"),
    ("ENDGAME", "Avengers: Endgame", "Película", "2019-04-26", "The Walt Disney Company", "DIS", True, "#ffb02e"),
], columns=["id_evento", "evento", "tipo", "fecha_evento", "empresa", "ticker", "cotiza_en_bolsa", "color_hex"])
guardar(dim_evento, "dim_evento")

NOMBRE_V = {"2_anios_antes": "2 años antes", "1_anio_antes": "1 año antes", "6_meses_antes": "6 meses antes",
            "mes_lanzamiento": "Mes del lanzamiento", "6_meses_despues": "6 meses después"}
dim_ventana = pd.DataFrame([(k, i + 1, n) for i, (k, n) in enumerate(NOMBRE_V.items())], columns=["ventana", "orden", "nombre_ventana"])
guardar(dim_ventana, "dim_ventana")

# ── Retornos en bolsa (TTWO con GTA V y GTA VI; Disney con Endgame) ──
ven = pd.read_csv(LIM / "ventanas.csv")
r = leer("ind1_retorno_por_ventana.csv").merge(ven, on=["juego", "ventana"], how="left")
r = pd.DataFrame({"id_evento": r.juego.map(ID), "empresa": "Take-Two Interactive", "ticker": "TTWO", "ventana": r.ventana,
                  "fecha_inicio": r.fecha_inicio, "fecha_fin": r.fecha_fin, "retorno_empresa_pct": r.retorno_ttwo_pct,
                  "retorno_sp500_pct": r.retorno_sp500_pct, "exceso_pp": r.exceso_pp, "dias_bolsa": r.dias_bolsa})
VE = {"2_anios_antes": ("2017-04-26", "2018-04-25"), "1_anio_antes": ("2018-04-26", "2018-10-25"), "6_meses_antes": ("2018-10-26", "2019-04-25"),
      "mes_lanzamiento": ("2019-04-26", "2019-05-26"), "6_meses_despues": ("2019-05-27", "2019-10-26")}
d = leer("eventos_retornos.csv"); d = d[d.evento == "Avengers: Endgame"]
d = pd.DataFrame({"id_evento": "ENDGAME", "empresa": "The Walt Disney Company", "ticker": "DIS", "ventana": d.ventana,
                  "fecha_inicio": d.ventana.map(lambda k: VE[k][0]), "fecha_fin": d.ventana.map(lambda k: VE[k][1]),
                  "retorno_empresa_pct": d.retorno_empresa_pct, "retorno_sp500_pct": d.retorno_sp500_pct, "exceso_pp": d.exceso_pp, "dias_bolsa": d.dias_bolsa})
ret = pd.concat([r, d], ignore_index=True).merge(dim_ventana, on="ventana")
ret["usd_final_si_invierto_100_empresa"] = (100 + ret.retorno_empresa_pct).round(2)
ret["usd_final_si_invierto_100_sp500"] = (100 + ret.retorno_sp500_pct).round(2)
ret["dias_bolsa"] = ret.dias_bolsa.astype(int)
ret = ret.sort_values(["id_evento", "orden"])[["id_evento", "empresa", "ticker", "ventana", "orden", "nombre_ventana", "fecha_inicio", "fecha_fin",
    "retorno_empresa_pct", "retorno_sp500_pct", "exceso_pp", "dias_bolsa", "usd_final_si_invierto_100_empresa", "usd_final_si_invierto_100_sp500"]]
guardar(ret, "hechos_retornos")

# ── Ingresos: día 1, mes 1 y 6 meses (USD de nov 2026) ──
p = leer("ind3_proyeccion_6_meses.csv").melt(id_vars=["juego", "tipo"], var_name="punto", value_name="valor_musd_nov2026")
p["orden_punto"] = p.punto.map({"dia1_musd": 1, "mes1_musd": 2, "seis_meses_musd": 3})
p["punto"] = p.punto.map({"dia1_musd": "Día 1", "mes1_musd": "Mes 1", "seis_meses_musd": "6 meses"})
p["es_escenario"] = p.tipo.str.startswith("Escenario") & (p.punto != "Día 1")
ing = pd.DataFrame({"id_evento": p.juego.map(ID), "serie": p.tipo, "punto": p.punto, "orden_punto": p.orden_punto,
                    "valor_musd_nov2026": p.valor_musd_nov2026, "es_escenario": p.es_escenario}).sort_values(["id_evento", "serie", "orden_punto"])
guardar(ing, "hechos_ingresos")

# ── Precio de TTWO (índice 100 = primer día de "2 años antes") ──
t = leer("serie_ttwo_indice.csv")
guardar(pd.DataFrame({"id_evento": t.juego.map(ID), "fecha": t.fecha, "dias_desde_lanzamiento": t.dias_desde_lanzamiento, "indice_base100": t.indice_base100}), "hechos_precio_ttwo")

# ── Búsquedas mensuales (dos consultas distintas: no mezclar escalas) ──
a = leer("serie_interes_mensual.csv")
a = pd.DataFrame({"consulta": "GTA 5 vs GTA 6 (global)", "id_evento": a.juego.map(ID), "termino": a.termino, "mes": a.mes,
                  "meses_desde_evento": a.meses_desde_lanzamiento, "interes_0_100": a.interes})
b = leer("eventos_interes.csv")
b = pd.DataFrame({"consulta": "GTA 6 vs World Cup vs Avengers Endgame (global)", "id_evento": b.evento.map(ID), "termino": b.termino, "mes": b.mes,
                  "meses_desde_evento": b.meses_desde, "interes_0_100": b.interes})
guardar(pd.concat([a, b], ignore_index=True), "hechos_busqueda_mensual")

# ── "call in sick" semanal en EE. UU. (índice 100 = promedio de las 8 semanas previas) ──
c = leer("serie_call_in_sick.csv")
filas = []
for j, g in c.groupby("juego"):
    g = g.sort_values("semanas_desde_lanzamiento"); base = g[g.semanas_desde_lanzamiento < 0].tail(8).interes.mean()
    filas.append(pd.DataFrame({"id_evento": ID[j], "consulta": "call in sick EE. UU. " + ("2011-2014" if j == "GTA V" else "2024-2026"),
        "semana": g.semana, "semanas_desde_evento": g.semanas_desde_lanzamiento, "interes_0_100": g.interes,
        "indice_base100": (g.interes / base * 100).round(1)}))
e = leer("eventos_cis.csv"); e = e[e.evento != "GTA VI"]
filas.append(pd.DataFrame({"id_evento": e.evento.map(ID), "consulta": e.evento.map({"Mundial 2026": "call in sick EE. UU. 2024-2026", "Avengers: Endgame": "call in sick EE. UU. 2018-2019"}),
    "semana": e.semana, "semanas_desde_evento": e.semanas_desde, "interes_0_100": e.interes, "indice_base100": e.indice_base100}))
cis = pd.concat(filas, ignore_index=True)
cis["var_vs_8_previas_pct"] = (cis.indice_base100 - 100).round(1)
guardar(cis, "hechos_call_in_sick_semanal")

# ── Encuestas ──
ev = pd.read_csv(LIM / "evidencia_limpia.csv")
guardar(pd.DataFrame({"id_evento": ev.juego.map(ID), "id_evidencia": ev.id_evidencia, "pais": ev.pais, "momento": ev.momento, "descripcion": ev.descripcion,
    "porcentaje": ev.porcentaje, "tamano_muestra": ev.tamano_muestra, "tipo_evidencia": ev.tipo_evidencia, "en_alcance": ev.en_alcance,
    "fuente_url": ev.fuente_url, "nota": ev.nota}), "hechos_encuestas")

# ── Cifras clave (una fila por tarjeta) ──
i2 = leer("ind2_ingresos_usd_hoy.csv").set_index("id_hito"); i3 = leer("ind3_proyeccion_6_meses.csv")
i4 = leer("ind4_senal_ausentismo.csv"); i4 = i4[i4.termino == "call in sick"].set_index("juego")
i5 = leer("ind5_interes_por_ventana.csv").set_index(["juego", "ventana"]).interes_promedio
i6 = leer("ind6_volumen_anormal.csv").set_index("juego")
pj = leer("precios_juegos.csv").set_index("juego"); er = leer("eventos_resumen.csv").set_index(["evento", "metrica"]).valor
rx = ret.set_index(["id_evento", "ventana"]).exceso_pp
hit = pd.read_csv(LIM / "hitos_limpio.csv").set_index("id_hito")
ei = leer("eventos_interes.csv").set_index(["evento", "meses_desde"]).interes
ec = leer("eventos_cis.csv").set_index(["evento", "semanas_desde"]).var_vs_8_previas_pct
K = [
 ("GTAV", "Ventas", "Ingresos del día 1", i2.loc["V01", "valor_musd_nov2026"], "M USD nov 2026", "Take-Two (SEC)", "Verificado"),
 ("GTAV", "Ventas", "Ingresos de los 3 primeros días", i2.loc["V02", "valor_musd_nov2026"], "M USD nov 2026", "Take-Two (SEC)", "Verificado"),
 ("GTAV", "Ventas", "Copias a los 42 días", hit.loc["V03", "valor_nominal"] / 1e6, "millones", "Take-Two (SEC)", "Fecha exacta pendiente"),
 ("GTAV", "Ventas", "Copias a los 240 días", hit.loc["V05", "valor_nominal"] / 1e6, "millones", "Take-Two (SEC)", "Fecha exacta pendiente"),
 ("GTAV", "Ventas", "Ingresos a 6 meses", i3.set_index("juego").loc["GTA V", "seis_meses_musd"], "M USD nov 2026", "Copias reportadas × precio", "Real / estimado"),
 ("GTAV", "Precio", "Precio estándar (de su época)", pj.loc["GTA V", "precio_usd_nominal"], "USD", "Prensa (PlayStation Store)", "Verificado"),
 ("GTAV", "Precio", "Precio estándar en USD de hoy", pj.loc["GTA V", "precio_usd_nov2026"], "USD nov 2026", "Ajuste CPI × 1,4352", "Verificado"),
 ("GTAVI", "Ventas", "Ingresos del día 1", i2.loc["VI01", "valor_musd_nov2026"], "M USD nov 2026", "Take-Two citado por prensa", "Pendiente de verificar en 8-K"),
 ("GTAVI", "Ventas", "Copias vendidas en preventa", hit.loc["VI02", "valor_nominal"] / 1e6, "millones", "Take-Two citado por prensa", "Pendiente de verificar"),
 ("GTAVI", "Ventas", "Ingresos a 6 meses · escenario conservador", i3.set_index("tipo").loc["Escenario conservador", "seis_meses_musd"], "M USD nov 2026", "Escenario con la curva de GTA V", "Escenario, no predicción"),
 ("GTAVI", "Ventas", "Ingresos a 6 meses · escenario base", i3.set_index("tipo").loc["Escenario base", "seis_meses_musd"], "M USD nov 2026", "Escenario con la curva de GTA V", "Escenario, no predicción"),
 ("GTAVI", "Precio", "Precio estándar", pj.loc["GTA VI", "precio_usd_nominal"], "USD", "Game Informer", "Verificado"),
 ("GTAVI", "Precio", "Precio Ultimate Edition", 99.99, "USD", "Game Informer", "Verificado"),
]
for j, idj in [("GTA V", "GTAV"), ("GTA VI", "GTAVI")]:
    K += [(idj, "Bolsa", "TTWO menos S&P 500 · mes del lanzamiento", rx[(idj, "mes_lanzamiento")], "pp", "Yahoo Finance", "Verificado"),
          (idj, "Bolsa", "Volumen de TTWO la semana del lanzamiento", i6.loc[j, "veces"], "veces lo normal", "Yahoo Finance", "Verificado"),
          (idj, "Bolsa", "Retorno de TTWO el día del lanzamiento", i6.loc[j, "retorno_dia_lanzamiento_pct"], "%", "Yahoo Finance", "Verificado"),
          (idj, "Atención", "Interés en Google en su mes (consulta GTA 5 vs GTA 6)", i5[(j, "mes_lanzamiento")], "0-100", "Google Trends", "Verificado"),
          (idj, "Trabajo", '"call in sick" EE. UU. · semana del lanzamiento vs 8 previas', i4.loc[j, "var_vs_8_previas_pct"], "%", "Google Trends", "Búsqueda, no ausencia real"),
          (idj, "Trabajo", '"call in sick" EE. UU. · vs misma semana del año anterior', i4.loc[j, "var_vs_anio_anterior_pct"], "%", "Google Trends", "Búsqueda, no ausencia real")]
K += [
 ("GTAVI", "Atención", "Interés en Google en su mes (consulta con Mundial y Endgame)", ei[("GTA VI", 0)], "0-100", "Google Trends", "Verificado"),
 ("MUNDIAL26", "Atención", "Interés en Google en su mes (consulta con GTA 6 y Endgame)", ei[("Mundial 2026", 0)], "0-100", "Google Trends", "Solo búsquedas en inglés"),
 ("MUNDIAL26", "Trabajo", '"call in sick" EE. UU. · semana inaugural vs 8 previas', ec[("Mundial 2026", 0)], "%", "Google Trends", "Búsqueda, no ausencia real"),
 ("MUNDIAL26", "Escala", "Espectadores en estadios (104 partidos, 39 días)", er[("Mundial 2026", "asistencia_m")], "millones", "FIFA citado por prensa", "Cifra de prensa"),
 ("MUNDIAL26", "Bolsa", "Empresa vs S&P 500", None, "", "", "No aplica: la FIFA no cotiza"),
 ("ENDGAME", "Ventas", "Taquilla del fin de semana de estreno (3 días)", er[("Avengers: Endgame", "taquilla_estreno_musd")], "M USD nov 2026", "Box Office Mojo / Disney; CPI × 1,315", "Verificado"),
 ("ENDGAME", "Ventas", "Taquilla total en cines", er[("Avengers: Endgame", "taquilla_total_musd")], "M USD nov 2026", "Box Office Mojo; CPI × 1,315", "Verificado"),
 ("ENDGAME", "Bolsa", "Disney menos S&P 500 · mes del estreno", rx[("ENDGAME", "mes_lanzamiento")], "pp", "Yahoo Finance", "Verificado"),
 ("ENDGAME", "Bolsa", "Disney menos S&P 500 · 6 meses después", rx[("ENDGAME", "6_meses_despues")], "pp", "Yahoo Finance", "Verificado"),
 ("ENDGAME", "Atención", "Interés en Google en su mes (consulta con GTA 6 y Mundial)", ei[("Avengers: Endgame", 0)], "0-100", "Google Trends", "Verificado"),
 ("ENDGAME", "Trabajo", '"call in sick" EE. UU. · semana del estreno vs 8 previas', ec[("Avengers: Endgame", 0)], "%", "Google Trends (otra consulta)", "Búsqueda, no ausencia real"),
]
kpi = pd.DataFrame(K, columns=["id_evento", "categoria", "indicador", "valor", "unidad", "fuente", "estado"])
kpi["valor"] = kpi.valor.astype(float).round(2)
guardar(kpi, "hechos_kpi")

# ── Conclusiones (mismo texto que el tablero) ──
C = [
 ("GTA V vs GTA VI", "Ventas", "GTA VI vendió 3,3 veces más", "En dólares de hoy, 3.790 M frente a 1.148 M el primer día. Sin ajustar la inflación parecerían 4,7 veces."),
 ("GTA V vs GTA VI", "Bolsa", "El lanzamiento no es cuando la acción gana", "En los dos meses de lanzamiento, Take-Two quedó por debajo del mercado (−0,8 y −0,6 pp)."),
 ("GTA V vs GTA VI", "La gente", "La expectativa creció mucho", 'GTA V no dejó rastro en las búsquedas de "call in sick"; GTA VI marcó su máximo en dos años (+31,9 % frente a +1,5 %).'),
 ("GTA V vs GTA VI", "En una frase", "", "Vender más no hizo subir la acción en el mes del lanzamiento, pero sí movió a la gente: el efecto social de GTA VI fue mucho más visible."),
 ("GTA V vs GTA VI", "Recomendación RR. HH.", "", "Ante el próximo megalanzamiento, abrir con tiempo días libres o cambios de turno para esa semana."),
 ("GTA V vs GTA VI", "Recomendación finanzas", "", "No comprar la acción esperando el mes del lanzamiento; planear con el escenario conservador."),
 ("GTA VI vs Mundial 2026", "Atención", "El Mundial se buscó 4,5 veces más", "En su mes de mayor interés, el Mundial llegó a 100 y GTA VI a 22, en la misma consulta."),
 ("GTA VI vs Mundial 2026", "Trabajo", 'Solo GTA VI movió el "call in sick"', "La semana inaugural del Mundial, las búsquedas quedaron 4,0 % por debajo de lo normal; la de GTA VI, 31,9 % por encima."),
 ("GTA VI vs Mundial 2026", "Por qué podría ser", "Un juego se estrena una vez; un torneo dura 39 días", "Hipótesis: el Mundial reparte la atención en muchos partidos; un videojuego concentra el deseo de jugar en uno o dos días. Los datos no lo prueban."),
 ("GTA VI vs Mundial 2026", "En una frase", "", "Más atención no significa más ausencias: el Mundial ganó en búsquedas, pero solo GTA VI dejó señal de gente pensando en faltar al trabajo."),
 ("GTA VI vs Avengers: Endgame", "Dinero", "Un día de GTA VI vale más que todo Endgame en cines", "En dólares de hoy, GTA VI hizo 3.790 M el primer día; Endgame, 1.608 M en su estreno y 3.679 M en toda su temporada. Un juego cuesta unas 6 veces más que una entrada."),
 ("GTA VI vs Avengers: Endgame", "Bolsa", "El estreno tampoco movió a Disney", "En el mes del estreno, Disney quedó 1,2 pp por debajo del mercado, y 6 meses después, 8,5 pp por debajo."),
 ("GTA VI vs Avengers: Endgame", "Atención y trabajo", "GTA VI se buscó unas 4 veces más", 'GTA VI llegó a 22 y Endgame a 5. Endgame no movió el "call in sick" (−3,2 %); GTA VI sí (+31,9 %).'),
 ("GTA VI vs Avengers: Endgame", "En una frase", "", "Los dos rompieron récords de ventas y en ninguno la acción ganó el mes del estreno; solo GTA VI dejó señal de gente pensando en faltar al trabajo."),
]
guardar(pd.DataFrame(C, columns=["comparacion", "tema", "titular", "texto"]), "conclusiones")

# ── Controles ──
k = kpi.set_index(["id_evento", "indicador"]).valor
def ctl(n, v, e, tol=0.051):
    ok = abs(v - e) <= tol; print(("✅ " if ok else "❌ ") + f"{n}: {v} (esperado {e})"); return ok
oks = [ctl("GTA V ingresos día 1", k[("GTAV", "Ingresos del día 1")], 1148.1),
       ctl("GTA V exceso mes", k[("GTAV", "TTWO menos S&P 500 · mes del lanzamiento")], -0.78),
       ctl("GTA VI exceso mes", k[("GTAVI", "TTWO menos S&P 500 · mes del lanzamiento")], -0.58),
       ctl("GTA V exceso 2 años antes", rx[("GTAV", "2_anios_antes")], -42.41),
       ctl("GTA V con 100 USD, 2 años antes", ret.set_index(["id_evento", "ventana"]).loc[("GTAV", "2_anios_antes"), "usd_final_si_invierto_100_empresa"], 79.32, 0.005),
       ctl('GTA VI "call in sick" semana 0 (índice)', cis[(cis.id_evento == "GTAVI") & (cis.semanas_desde_evento == 0)].indice_base100.iloc[0], 131.9),
       ctl('GTA V "call in sick" semana 0 (índice)', cis[(cis.id_evento == "GTAV") & (cis.semanas_desde_evento == 0)].indice_base100.iloc[0], 101.5, 0.15),
       ctl("Endgame estreno", k[("ENDGAME", "Taquilla del fin de semana de estreno (3 días)")], 1608),
       ctl("Mundial call in sick", k[("MUNDIAL26", '"call in sick" EE. UU. · semana inaugural vs 8 previas')], -4.0)]
print("\nArchivos:", ", ".join(sorted(p.name for p in OUT.glob("*.csv"))))
print("Resultado:", "TODO CORRECTO ✅" if all(oks) else "REVISAR ❌")
