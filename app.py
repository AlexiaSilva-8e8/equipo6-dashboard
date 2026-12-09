import pandas as pd, streamlit as st
import plotly.graph_objects as go

st.title("Pronóstico de ventas semanales – Walmart (Equipo 6)")
hist = pd.read_csv("Walmart_limpio.csv", parse_dates=["Date"])
pron = pd.read_csv("pronostico_13_semanas.csv", parse_dates=["ds"])

# Unifica el formato de Store (acepta 45 o Store_45)
for d in (hist, pron):
    d["Store"] = d["Store"].astype(str).str.replace("Store_", "", regex=False).astype(int)

tienda = st.selectbox("Tienda", sorted(hist["Store"].unique()),
                      format_func=lambda s: f"Store_{s}")
semanas = st.radio("Horizonte", [4, 13], horizontal=True)

h = hist[hist["Store"] == tienda]
h = h[h["Date"] >= h["Date"].max() - pd.Timedelta(weeks=52)]
f = pron[(pron["Store"] == tienda) & (pron["semana"] <= semanas)]

fig = go.Figure()
fig.add_scatter(x=h["Date"], y=h["Weekly_Sales"], name="Histórico")
fig.add_scatter(x=f["ds"], y=f["yhat"], name="Pronóstico")
fig.add_scatter(x=f["ds"], y=f["yhat_upper"], line=dict(width=0), showlegend=False)
fig.add_scatter(x=f["ds"], y=f["yhat_lower"], fill="tonexty", line=dict(width=0), name="Intervalo")
st.plotly_chart(fig, use_container_width=True)

st.dataframe(f)
st.download_button("Descargar CSV", f.to_csv(index=False), f"pronostico_{tienda}.csv")
