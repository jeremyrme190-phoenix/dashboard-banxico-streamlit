# EP.03.01 — Evidencia de Producto: tablero en Streamlit con la API del SIE de Banxico

**Asignatura:** Herramientas de Visualización · IDIA22X · Parcial III
**Docente:** Jairo Pacindo Piña
**Consigna:** Usando la API de tu evaluación, realiza la integración o transformación a un dashboard usando Streamlit.

## Qué API se integró

La API del **SIE (Sistema de Información Económica) del Banco de México**:

- Endpoint base: `https://www.banxico.org.mx/SieAPIRest/service/v1/series`
- Llamada del tablero: `GET /{claves}/datos/{inicio}/{fin}` con el header `Bmx-Token`
- Una sola petición trae todas las series pedidas, separadas por comas.
- Serie por defecto: `SF43718` (tipo de cambio FIX), del 01/01/2021 al 31/12/2025.
- La respuesta JSON se convierte a DataFrame, los valores `"N/E"` (días inhábiles) se cuentan y se convierten a `NaN`.

El token **no va en el código**. Se lee de `.streamlit/secrets.toml` (`banxico_token`) o de la variable de entorno `BANXICO_TOKEN`.

## Qué muestra el tablero (`app.py`)

1. **La serie y su tendencia** (o comparación en base 100 si se piden varias series): valor diario y media móvil configurable (1–90 días, por defecto 30).
2. **Cambio de un mes a otro**: variación % mensual, con el valor de cierre de cada mes.
3. **Qué tan movido estuvo cada año**: boxplot de la variación diaria (%) por año.
4. **Volatilidad móvil de 30 días** (gráfica añadida con criterio propio, en lugar del heatmap mes × año que se quitó porque repetía el nivel que ya muestra la tendencia): desviación estándar móvil de 30 días de la variación diaria, con su promedio del periodo y el máximo anotado.

Además muestra indicadores (días con dato, días N/E, último valor y su cambio en el periodo, mínimo–máximo) y permite ver y descargar los datos en CSV.

## Cómo correrlo

```bash
pip install -r requirements.txt
streamlit run app.py
```

### Con datos reales del SIE

1. Pide el token gratis en https://www.banxico.org.mx/SieAPIRest/service/v1/token
2. Crea `.streamlit/secrets.toml` junto a `app.py` (hay un ejemplo en `.streamlit/secrets.toml.example`, sin token real) con:
   ```toml
   banxico_token = "tu-token-aqui"
   ```
3. Corre `streamlit run app.py` y abre http://localhost:8501

### Sin token, con datos de muestra

```bash
BANXICO_USAR_MUESTRA=1 streamlit run app.py
```

Usa `datos_muestra.csv` (1,304 días hábiles sintéticos 2021–2025, SF43718, semilla 42) y avisa en pantalla que son datos sintéticos, no el SIE en vivo. `generar_muestra.py` regenera ese archivo.

## Prueba automática

```bash
python prueba_app.py
```

Resultado verificado el 2026-11-27 en modo muestra: **7/7 checks, sin excepciones**. Están presentes los 4 subheaders del tablero y ausente el heatmap quitado. Métricas de la muestra: 1,304 días, último valor 22.2884, mínimo–máximo 19.18–24.18. Volatilidad media 0.57 %, máximo 1.34 % el 09/05/2022.

## Archivos

| Archivo | Para qué |
|---|---|
| `app.py` | El tablero en Streamlit (integración con la API del SIE). |
| `datos_muestra.csv` | Datos sintéticos para probar sin token. |
| `generar_muestra.py` | Regenera `datos_muestra.csv` con la misma semilla. |
| `prueba_app.py` | Prueba automática con Streamlit `AppTest`. |
| `requirements.txt` | `streamlit`, `pandas`, `matplotlib`, `seaborn`, `requests`. |
| `.streamlit/secrets.toml.example` | Ejemplo de secretos, sin token real. Nunca se sube el archivo real. |
