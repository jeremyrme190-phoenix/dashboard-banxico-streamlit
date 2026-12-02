import os
os.environ["BANXICO_USAR_MUESTRA"] = "1"
os.environ["MPLBACKEND"] = "Agg"
from streamlit.testing.v1 import AppTest
path = str(__import__("pathlib").Path(__file__).resolve().parent / "app.py")
at = AppTest.from_file(path, default_timeout=120)
at.run()
subs = [s.value for s in at.subheader]
print("subheaders:", subs)
print("exception list len:", len(at.exception))
print("exception:", list(at.exception)[:3])
checks = {
 "volatilidad_presente": "Volatilidad móvil de 30 días" in subs,
 "heatmap_ausente": "Promedio por mes y año" not in subs,
 "tendencia_presente": "La serie y su tendencia" in subs,
 "cambio_mensual_presente": "Cambio de un mes a otro" in subs,
 "boxplot_presente": "Qué tan movido estuvo cada año" in subs,
 "sin_excepcion": len(at.exception) == 0,
 "cuatro_subheaders": len(subs) == 4,
}
print("CHECKS:", checks)
assert all(checks.values()), checks
print("TODAS LAS PRUEBAS PASARON")
