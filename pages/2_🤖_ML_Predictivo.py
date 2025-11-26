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
        st.markdown("### 🧠 Red Neuronal Artificial (ANN) - El 'Cerebro' del Sistema")
        
        col_exp1, col_exp2 = st.columns([1, 2])
        
        with col_exp1:
            st.info("""
            **¿Qué es?**
            Imagina un comité de expertos que evalúa cada oportunidad. La ANN hace esto matemáticamente, aprendiendo de miles de casos históricos.
            
            **¿Qué hace?**
            Calcula la **Probabilidad de Cierre** (0% a 100%).
            """)
            
        with col_exp2:
            st.markdown("""
            **Explicación Didáctica:**
            La red neuronal toma "pistas" (variables) como el tamaño del cliente, la región, y el historial, y las pasa por capas de "neuronas" que detectan patrones ocultos.
            
            *   **Input:** Datos del CRM.
            *   **Proceso:** Detecta relaciones no lineales (ej: "Clientes grandes en la región Norte cierran más lento pero compran más").
            *   **Output:** Un puntaje de probabilidad preciso.
            
            **Valor para el Negocio:**
            Permite a los gerentes **dejar de adivinar** y enfocar recursos en las oportunidades con mayor probabilidad real, no solo las que "se sienten bien".
            """)
        
        fig = px.histogram(df, x="Prob_ANN", nbins=20, title="Distribución de Probabilidades (ANN)",
                           labels={"Prob_ANN": "Probabilidad de Cierre"}, color_discrete_sequence=['#3b82f6'])
        st.plotly_chart(fig, use_container_width=True)
        
    with tab2:
        st.markdown("### 🚀 XGBoost Regression - El 'Calculador' de Valor")
        
        col_exp1, col_exp2 = st.columns([1, 2])
        
        with col_exp1:
            st.info("""
            **¿Qué es?**
            Un algoritmo que crea cientos de árboles de decisión, donde cada uno corrige los errores del anterior.
            
            **¿Qué hace?**
            Predice el **Monto Real** esperado.
            """)
            
        with col_exp2:
            st.markdown("""
            **Explicación Didáctica:**
            A menudo, los comerciales son optimistas y registran montos inflados. XGBoost analiza el historial para decir: *"Históricamente, oportunidades como esta se cierran por $80M, no por los $100M que dice el comercial"*.
            
            *   **Corrección de Sesgo:** Ajusta las expectativas a la realidad del mercado.
            *   **Precisión:** Reduce el error de pronóstico financiero.
            
            **Valor para el Negocio:**
            Genera un **Forecast Financiero Realista**. Finanzas puede confiar en estos números para proyecciones de flujo de caja.
            """)
        
        fig = px.scatter(df, x="Monto_Original", y="Monto_XGBoost", 
                         title="Monto Original vs Predicción XGBoost",
                         labels={"Monto_Original": "Monto Original", "Monto_XGBoost": "Predicción XGBoost"})
        fig.add_shape(type="line", line=dict(dash="dash", color="gray"),
                      x0=df["Monto_Original"].min(), y0=df["Monto_Original"].min(),
                      x1=df["Monto_Original"].max(), y1=df["Monto_Original"].max())
        st.plotly_chart(fig, use_container_width=True)
        
    with tab3:
        st.markdown("### 🎯 K-Means Clustering - El 'Organizador' de Clientes")
        
        col_exp1, col_exp2 = st.columns([1, 2])
        
        with col_exp1:
            st.info("""
            **¿Qué es?**
            Un algoritmo que agrupa datos similares en "clusters" o familias.
            
            **¿Qué hace?**
            **Segmenta** el mercado automáticamente.
            """)
            
        with col_exp2:
            st.markdown("""
            **Explicación Didáctica:**
            Imagina que tienes miles de canicas de colores mezcladas. K-Means las separa automáticamente en grupos por color y tamaño sin que tú le digas cómo. Aquí, separa clientes por comportamiento.
            
            **Segmentos Identificados:**
            1.  **💎 Alto Valor / Alta Probabilidad:** "Joyas de la Corona" (Atención VIP).
            2.  **🚧 Alto Valor / Baja Probabilidad:** "Apuestas Arriesgadas" (Requieren estrategia de nurturing).
            3.  **🛒 Bajo Valor / Alta Probabilidad:** "Ventas Transaccionales" (Automatizar).
            4.  **📉 Bajo Valor / Baja Probabilidad:** "Descarte" (No invertir tiempo).
            
            **Valor para el Negocio:**
            Permite **Personalización Masiva**. Marketing y Ventas pueden ejecutar 4 estrategias diferenciadas en lugar de una genérica.
            """)
        
        if 'Cluster_KMeans' in df.columns:
            fig = px.scatter_3d(df, x='Monto_Original', y='Prob_ANN', z='Probabilidad_Manual', # Changed Z to existing column just in case Duracion_Dias is missing
                                color='Cluster_KMeans', title="Segmentación de Oportunidades 3D")
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("Columna 'Cluster_KMeans' no encontrada en los datos.")

if __name__ == "__main__":
    main()
