import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

# Configuración de la página
st.set_page_config(
    page_title="Executive Dashboard - TelcoB2B",
    page_icon="📊",
    layout="wide"
)

# Cargar CSS (Reutilizado de app.py para consistencia)
def load_css():
    css = """
    <style>
    .main { padding-top: 2rem; }
    .kpi-card {
        background: white; padding: 1.5rem; border-radius: 12px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.1); border-left: 4px solid #10b981;
    }
    .kpi-value { font-size: 2rem; font-weight: 700; color: #1e3a8a; }
    .kpi-label { font-size: 1rem; color: #64748b; }
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)

@st.cache_data
def load_data():
    try:
        # Ajustar ruta para cuando se ejecuta desde pages/
        data_path = Path("data/pipeline_data.csv")
        if not data_path.exists():
            data_path = Path("../data/pipeline_data.csv")
        df = pd.read_csv(data_path)
        return df
    except Exception as e:
        st.error(f"Error cargando datos: {e}")
        return pd.DataFrame()

def main():
    load_css()
    st.title("📊 Executive Dashboard")
    st.markdown("---")

    df = load_data()
    if df.empty:
        st.warning("No hay datos disponibles.")
        return

    # KPIs
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-label">Pipeline Total</div>
            <div class="kpi-value">${df['Monto_Original'].sum()/1e9:.1f}B</div>
        </div>
        """, unsafe_allow_html=True)
        
    with col2:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-label">Oportunidades</div>
            <div class="kpi-value">{len(df)}</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        avg_prob = df['Prob_ANN'].mean() * 100
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-label">Prob. Cierre Promedio</div>
            <div class="kpi-value">{avg_prob:.1f}%</div>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        roi = 1025 # Hardcoded from README/App
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-label">ROI Proyectado</div>
            <div class="kpi-value">{roi}x</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("### 📈 Distribución del Pipeline")
    
    col_chart1, col_chart2 = st.columns(2)
    
    with col_chart1:
        fig_reg = px.pie(df, names='Region', values='Monto_Original', title='Pipeline por Región')
        st.plotly_chart(fig_reg, use_container_width=True)
        
    with col_chart2:
        fig_cat = px.bar(df, x='Categoria', y='Monto_Original', color='Categoria', title='Pipeline por Categoría')
        st.plotly_chart(fig_cat, use_container_width=True)

if __name__ == "__main__":
    main()
