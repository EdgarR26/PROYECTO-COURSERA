import pandas as pd
import plotly.express as px
import streamlit as st


st.set_page_config(
    page_title="Dashboard de Inflación Mundial",
    page_icon="📈",
    layout="wide"
)

st.title("📈 Dashboard de Inflación Mundial")
st.markdown("Análisis histórico de inflación desde 1960 hasta 2024")

archivo = "API_FP.CPI.TOTL.ZG_DS2_en_csv_v2_250039.csv"


df = pd.read_csv(archivo, skiprows=4)


df = df.drop(columns=["Indicator Name", "Indicator Code"], errors="ignore")


df_long = df.melt(
    id_vars=["Country Name", "Country Code"],
    var_name="Year",
    value_name="Inflation"
)


df_long["Year"] = pd.to_numeric(df_long["Year"], errors="coerce")
df_long["Inflation"] = pd.to_numeric(df_long["Inflation"], errors="coerce")


df_long = df_long.dropna(subset=["Inflation"])

st.sidebar.header("🔍 Filtros")

# Lista de los paises

paises = sorted(df_long["Country Name"].unique())

pais_seleccionado = st.sidebar.selectbox(
    "Selecciona un país",
    paises,
    index=paises.index("United States") if "United States" in paises else 0
)

# Años

anio_min = int(df_long["Year"].min())
anio_max = int(df_long["Year"].max())

rango_anios = st.sidebar.slider(
    "Selecciona el rango de años",
    anio_min,
    anio_max,
    (2000, anio_max)
)

df_filtrado = df_long[
    (df_long["Country Name"] == pais_seleccionado) &
    (df_long["Year"] >= rango_anios[0]) &
    (df_long["Year"] <= rango_anios[1])
]


inflacion_promedio = round(df_filtrado["Inflation"].mean(), 2)
inflacion_max = round(df_filtrado["Inflation"].max(), 2)
inflacion_min = round(df_filtrado["Inflation"].min(), 2)
ultimo_valor = round(df_filtrado.sort_values("Year")["Inflation"].iloc[-1], 2)

col1, col2, col3, col4 = st.columns(4)

col1.metric("Inflación Promedio", f"{inflacion_promedio}%")
col2.metric("Inflación Máxima", f"{inflacion_max}%")
col3.metric("Inflación Mínima", f"{inflacion_min}%")
col4.metric("Último Registro", f"{ultimo_valor}%")


st.subheader("📊 Evolución Histórica de la Inflación")

fig1 = px.line(
    df_filtrado,
    x="Year",
    y="Inflation",
    title=f"Inflación en {pais_seleccionado}",
    markers=True
)

st.plotly_chart(fig1, use_container_width=True)


st.subheader("🌎 Top 10 Países con Mayor Inflación")

ultimo_anio = int(df_long["Year"].max())

#ULTIMO AÑO
df_top = df_long[df_long["Year"] == ultimo_anio]

# TOP 10 PAISES
df_top = df_top.sort_values(by="Inflation", ascending=False).head(10)

fig2 = px.bar(
    df_top,
    x="Country Name",
    y="Inflation",
    title=f"Top 10 Países con Mayor Inflación ({ultimo_anio})"
)

st.plotly_chart(fig2, use_container_width=True)

st.subheader("🗺️ Mapa Mundial de Inflación")

fig3 = px.choropleth(
    df_long[df_long["Year"] == ultimo_anio],
    locations="Country Code",
    color="Inflation",
    hover_name="Country Name",
    title=f"Inflación Mundial en {ultimo_anio}",
    color_continuous_scale="Reds"
)

st.plotly_chart(fig3, use_container_width=True)


st.subheader("📋 Datos Filtrados")

st.dataframe(df_filtrado)

st.subheader("📝 Conclusiones")

st.markdown(
    f"""
- El país seleccionado fue: **{pais_seleccionado}**.
- La inflación promedio en el período analizado fue de **{inflacion_promedio}%**.
- La inflación máxima registrada fue de **{inflacion_max}%**.
- Los datos permiten identificar tendencias económicas importantes.
- Las visualizaciones facilitan la comprensión del comportamiento histórico de los precios.
"""
)

st.markdown("---")
st.markdown("Proyecto Inflación Mundial")
st.markdown("**Creado por:** EDGAR RAMIREZ GUZMAN")


