"""Descarga los datos de la comparación con eventos ajenos (Mundial 2026 y Avengers: Endgame).

Escribe en datos/descarga_nueva/ para no tocar los originales del proyecto.
- interes_eventos.csv: Google Trends (una consulta mensual compartida y dos semanales de "call in sick" en EE. UU.)
- precios_dis_sp500.csv: cierres ajustados de Disney (DIS) y del S&P 500 alrededor del estreno de Endgame
"""
import pathlib, time
import pandas as pd
import yfinance as yf
from pytrends.request import TrendReq

SALIDA = pathlib.Path(__file__).resolve().parents[1] / "datos" / "descarga_nueva"
SALIDA.mkdir(parents=True, exist_ok=True)
py = TrendReq(hl="en-US", tz=0)
filas = []

def bajar(terminos, periodo, geo, etiqueta):
    for intento in range(4):
        try:
            py.build_payload(terminos, timeframe=periodo, geo=geo)
            d = py.interest_over_time()
            break
        except Exception as e:
            print("reintento", etiqueta, e); time.sleep(15 * (intento + 1))
    else:
        raise RuntimeError(f"No se pudo descargar {etiqueta}")
    d = d.drop(columns=[c for c in ["isPartial"] if c in d]).reset_index()
    d = d.melt(id_vars="date", var_name="termino", value_name="interes")
    d["region"] = geo or "GLOBAL"; d["consulta"] = etiqueta
    filas.append(d); print(etiqueta, len(d)); time.sleep(5)

bajar(["GTA 6", "World Cup", "Avengers Endgame"], "2017-01-01 2026-12-17", "", "eventos_global_mensual")
bajar(["sick day", "call in sick"], "2018-03-01 2019-12-31", "US", "ausentismo_us_endgame")
bajar(["sick day", "call in sick"], "2024-11-01 2026-12-17", "US", "ausentismo_us_2026")
pd.concat(filas).rename(columns={"date": "fecha"}).to_csv(SALIDA / "interes_eventos.csv", index=False)

p = yf.download(["DIS", "^GSPC"], start="2017-03-01", end="2019-11-30", auto_adjust=True, progress=False)["Close"]
p.reset_index().to_csv(SALIDA / "precios_dis_sp500.csv", index=False)
print("Listo:", SALIDA)
