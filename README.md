# Explorador de anuncios de vehículos

Aplicación web creada con Streamlit para explorar anuncios de venta de vehículos usados mediante gráficos interactivos.

## Funcionalidades

- Muestra un histograma del kilometraje de los vehículos.
- Muestra la relación entre el kilometraje y el precio de los anuncios.

## Archivos principales

- `app.py`: código de la aplicación.
- `vehicles_us.csv`: datos de los anuncios.
- `notebooks/EDA.ipynb`: exploración inicial de los datos.
- `requirements.txt`: dependencias del proyecto.

## Ejecutar localmente

Activa el entorno virtual, instala las dependencias y ejecuta:

```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

## Aplicación desplegada

[Ver el explorador de anuncios de vehículos](https://proyecto7-nekt.onrender.com)

## Tecnologías utilizadas

- Python 3: lenguaje de programación.
- pandas: lectura y manejo de los datos del archivo CSV.
- Streamlit: creación de la aplicación web interactiva.
- Plotly Express: generación de las gráficas.
- pathlib: gestión de la ruta del archivo de datos.