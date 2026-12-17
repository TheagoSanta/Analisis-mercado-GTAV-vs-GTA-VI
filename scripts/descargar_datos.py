"""Descarga de nuevo las fuentes públicas del proyecto (precios, CPI y Google Trends).

Uso (desde la raíz del proyecto):   python scripts/descargar_datos.py

IMPORTANTE: escribe en datos/descarga_nueva/, NO en datos/originales/.
Los originales del proyecto se descargaron el 16-17 dic 2026 y no se tocan.
Google Trends reescala cada consulta, así que una descarga nueva puede variar
algunos puntos respecto a la original: compárala antes de reemplazar nada.
"""
import io, time, pathlib, urllib.request
import pandas as pd
import yfinance as yf
from pytrends.request import TrendReq   # sin retries/backoff: falla con urllib3 2.x

OUT = pathlib.Path(__file__).resolve().parent.parent / "datos" / "descarga_nueva"
OUT.mkdir(parents=True, exist_ok=True)

# 1 · Precios diarios de TTWO y S&P 500 (Yahoo Finance)
frames = []
for t in ["TTWO", "^GSPC"]:
    for ini, fin in [("2011-09-01", "2014-04-30"), ("2024-11-01", "2026-12-18")]:
        d = yf.download(t, start=ini, end=fin, auto_adjust=False, progress=False, multi_level_index=False)
        d = d.reset_index()[["Date", "Close", "Adj Close", "Volume"]]
        d.columns = ["fecha", "cierre", "cierre_ajustado", "volumen"]
        d.insert(1, "ticker", t)
        frames.append(d)
pd.concat(frames).to_csv(OUT / "precios_acciones.csv", index=False)

# 2 · CPI-U sin ajuste estacional (FRED, serie CPIAUCNS)
raw = urllib.request.urlopen("https://fred.stlouisfed.org/graph/fredgraph.csv?id=CPIAUCNS").read().decode()
pd.read_csv(io.StringIO(raw)).to_csv(OUT / "cpi_fred_CPIAUCNS.csv", index=False)

# 3 · Google Trends (los términos de cada consulta se piden juntos para que la escala sea comparable)
py, filas = TrendReq(hl="en-US", tz=0), []
def bajar(kw, periodo, geo, etiqueta):
    py.build_payload(kw, timeframe=periodo, geo=geo)
    d = py.interest_over_time()
    d = d.drop(columns=[c for c in ["isPartial"] if c in d]).reset_index()
    d = d.melt(id_vars="date", var_name="termino", value_name="interes")
    d["region"], d["consulta"] = geo or "GLOBAL", etiqueta
    filas.append(d); time.sleep(3)
bajar(["GTA 5", "GTA 6"], "2011-09-01 2026-12-17", "", "juegos_global_mensual")
bajar(["GTA 5", "GTA 6"], "2011-09-01 2014-04-30", "", "juegos_global_gtav")
bajar(["GTA 5", "GTA 6"], "2024-11-01 2026-12-17", "", "juegos_global_gtavi")
bajar(["sick day", "call in sick"], "2011-09-01 2014-04-30", "US", "ausentismo_us_gtav")
bajar(["sick day", "call in sick"], "2024-11-01 2026-12-17", "US", "ausentismo_us_gtavi")
pd.concat(filas).rename(columns={"date": "semana"}).to_csv(OUT / "interes_busqueda.csv", index=False)
print("Listo en", OUT)
# hitos_ventas.csv, evidencia_ausentismo.csv y ventanas.csv se armaron a mano desde las fuentes
# citadas en cada fila (columna fuente_url); no se descargan.
