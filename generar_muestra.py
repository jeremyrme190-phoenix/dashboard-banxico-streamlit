import numpy as np, pandas as pd
rng = np.random.default_rng(42)
fechas = pd.bdate_range("2021-01-01", "2025-12-31")
n = len(fechas)
# retorno diario con volatilidad base y picos (p. ej. 2022 y 2024)
vol = np.full(n, 0.005)
vol[(fechas >= "2022-03-01") & (fechas <= "2022-06-30")] = 0.012
vol[(fechas >= "2024-06-01") & (fechas <= "2024-08-31")] = 0.010
ret = rng.normal(0.00015, vol)
valor = 20.0 * np.exp(np.cumsum(ret))
df = pd.DataFrame({
    "Fecha": fechas.strftime("%d/%m/%Y"),
    "Valor": np.round(valor, 4),
    "Clave": "SF43718",
    "Serie": "Tipo de cambio FIX (muestra sintética)",
})
out = str(__import__("pathlib").Path(__file__).resolve().parent / "datos_muestra.csv")
df.to_csv(out, index=False)
print(out, len(df), "filas")
print(df.head(3).to_string())
print(df.tail(3).to_string())
print("min/max valor:", df["Valor"].min(), df["Valor"].max())
