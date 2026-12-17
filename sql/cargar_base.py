"""Carga los CSV de datos/originales/ en una base SQLite (gta.db) sin modificarlos.
Uso:  python sql/cargar_base.py   (desde la raíz del proyecto)"""
import sqlite3, pandas as pd, pathlib
raiz = pathlib.Path(__file__).resolve().parent.parent
orig = raiz / "datos" / "originales"
con = sqlite3.connect(raiz / "sql" / "gta.db")
tablas = {
    "precios_acciones": "precios_acciones.csv",
    "interes_busqueda": "interes_busqueda.csv",
    "hitos_ventas": "hitos_ventas.csv",
    "evidencia_ausentismo": "evidencia_ausentismo.csv",
    "ventanas": "ventanas.csv",
}
for t, f in tablas.items():
    pd.read_csv(orig / f).to_sql(t, con, if_exists="replace", index=False)
cpi = pd.read_csv(orig / "cpi_fred_CPIAUCNS.csv")
cpi.columns = ["mes", "cpi"]
cpi["mes"] = cpi["mes"].str[:7]          # AAAA-MM
cpi[cpi["mes"] >= "2011-01"].to_sql("cpi", con, if_exists="replace", index=False)
for t in list(tablas) + ["cpi"]:
    print(f"{t:22s} {con.execute(f'SELECT COUNT(*) FROM {t}').fetchone()[0]:>6} filas")
con.close()
