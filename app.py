from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

# Configura el título que aparece en la pestaña del navegador.
st.set_page_config(page_title="Anuncios de vehículos", layout="wide")

# Muestra el encabezado y una breve descripción de la aplicación.
st.header("Explorador de anuncios de vehículos")
st.write("Usa los botones para visualizar el kilometraje y los precios.")

# Busca el archivo CSV junto a app.py y carga los datos.
ruta_csv = Path(__file__).parent / "vehicles_us.csv"
car_data = pd.read_csv(ruta_csv)

# Al pulsar el botón, crea y muestra el histograma de kilometraje.
if st.button("Construir histograma de kilometraje"):
    st.write("Distribución del kilometraje de los vehículos")
    fig = px.histogram(
        car_data,
        x="odometer",
        nbins=50,
        title="Distribución del kilometraje",
        labels={
            "odometer": "Kilometraje (millas)",
            "count": "Número de anuncios"
        }
    )
    st.plotly_chart(fig, use_container_width=True)

# Al pulsar el botón, crea y muestra el gráfico de dispersión.
if st.button("Construir gráfico de dispersión"):
    st.write("Relación entre kilometraje y precio")
    fig = px.scatter(
        car_data,
        x="odometer",
        y="price",
        opacity=0.35,
        title="Kilometraje y precio de los vehículos",
        labels={
            "odometer": "Kilometraje (millas)",
            "price": "Precio (USD)"
        }
    )
    st.plotly_chart(fig, use_container_width=True)