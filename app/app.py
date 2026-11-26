import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="FinanzasIA Analyzer", layout="wide")

st.title("📈 FinanzasIA Analyzer")
st.write("Base inicial de la aplicación web en Streamlit.")

df = pd.DataFrame({
    "Métrica": ["Ingresos", "Costos", "Beneficio"],
    "Valor": [120, 75, 45]
})

fig = px.bar(df, x="Métrica", y="Valor", title="Resumen financiero de prueba")
st.plotly_chart(fig, use_container_width=True)
