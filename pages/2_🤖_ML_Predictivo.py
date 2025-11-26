import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(page_title="ML Predictivo - TelcoB2B", page_icon="🤖", layout="wide")

@st.cache_data
def load_data():
    try:
        data_path = Path("data/pipeline_data.csv")
        if not data_path.exists():
            data_path = Path("../data/pipeline_data.csv")
        df = pd.read_csv(data_path)
        return df
    except:
        return pd.DataFrame()

def main():
    st.title("🤖 Modelos de Machine Learning")
    st.markdown("---")
    
    df = load_data()
    if df.empty:
        st.warning("Datos no encontrados.")
        return

    st.subheader("Comparación de Modelos")
    
    tab1, tab2, tab3 = st.tabs(["Probabilidad de Cierre (ANN)", "Predicción de Monto (XGBoost)", "Segmentación (K-Means)"])
    
    with tab1:
        st.markdown("### Red Neuronal Artificial (ANN)")
        st.markdown("""
        **Objetivo:** Identificar qué oportunidades tienen realmente probabilidad de cerrarse.
        
        La **Red Neuronal** actúa como un experto virtual que evalúa múltiples variables simultáneamente. A diferencia de un humano que puede sesgarse por optimismo, el modelo calcula una probabilidad matemática objetiva basada en el histórico de éxitos y fracasos.
        """)
        
        fig = px.histogram(df, x="Prob_ANN", nbins=20, title="Distribución de Probabilidades (ANN)",
                           labels={"Prob_ANN": "Probabilidad de Cierre"}, color_discrete_sequence=['#3b82f6'])
        st.plotly_chart(fig, use_container_width=True)
        
    with tab2:
        st.markdown("### XGBoost Regression")
        st.markdown("""
        **Objetivo:** Predecir el valor monetario real que ingresará a la compañía.
        
        A menudo, el monto inicial registrado en el CRM es una estimación optimista. **XGBoost** corrige esta cifra analizando cuánto terminan valiendo realmente contratos similares, permitiendo un forecast financiero mucho más preciso.
        """)
        
        fig = px.scatter(df, x="Monto_Original", y="Monto_XGBoost", 
                         title="Monto Original vs Predicción XGBoost",
                         labels={"Monto_Original": "Monto Original", "Monto_XGBoost": "Predicción XGBoost"})
        fig.add_shape(type="line", line=dict(dash="dash", color="gray"),
                      x0=df["Monto_Original"].min(), y0=df["Monto_Original"].min(),
                      x1=df["Monto_Original"].max(), y1=df["Monto_Original"].max())
        st.plotly_chart(fig, use_container_width=True)
        
    with tab3:
        st.markdown("### K-Means Clustering")
        st.markdown("""
        **Objetivo:** Agrupar clientes para aplicar estrategias de venta diferenciadas.
        
        En lugar de tratar a todos los clientes igual, **K-Means** descubre grupos naturales (segmentos) en los datos. Esto permite diseñar estrategias específicas: desde "Cierre Rápido" para ventas transaccionales hasta "Venta Consultiva" para grandes cuentas estratégicas.
        """)
        
        if 'Cluster_KMeans' in df.columns:
            fig = px.scatter_3d(df, x='Monto_Original', y='Prob_ANN', z='Probabilidad_Manual', # Changed Z to existing column just in case Duracion_Dias is missing
                                color='Cluster_KMeans', title="Segmentación de Oportunidades 3D")
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("Columna 'Cluster_KMeans' no encontrada en los datos.")

if __name__ == "__main__":
    main()
