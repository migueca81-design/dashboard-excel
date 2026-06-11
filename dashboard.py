import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Mi Dashboard",
    layout="wide"
)

st.title("📊 Dashboard Excel")

archivo = st.file_uploader(
    "Seleccione un archivo Excel",
    type=["xlsx"]
)

if archivo:

    df = pd.read_excel(archivo)

    st.subheader("Vista previa")

    st.dataframe(df)

    columna = st.selectbox(
        "Seleccione una columna",
        df.columns
    )

    datos = df[columna].value_counts().reset_index()
    datos.columns = [columna, "Cantidad"]

    fig = px.bar(
        datos,
        x=columna,
        y="Cantidad"
    )

    st.plotly_chart(fig)

else:
    st.info("Cargue un archivo Excel")