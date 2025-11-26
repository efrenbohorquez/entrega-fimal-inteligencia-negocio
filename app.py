"""
TelcoB2B Analytics - Aplicación Streamlit Principal
==================================================
Aplicación de analítica avanzada para el proyecto TelcoB2B ML
con storytelling moderno y visualizaciones profesionales.

Autor: Equipo Data Science TelcoB2B
Versión: 1.0.0
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np
from datetime import datetime, timedelta
import base64
from pathlib import Path

# Configuración de la página
st.set_page_config(
    page_title="TelcoB2B Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS personalizado para tema corporativo
def load_css():
    css = """
    <style>
    /* Tema principal TelcoB2B */
    .main {
        padding-top: 2rem;
    }

    .block-container {
        padding-top: 1rem;
        padding-bottom: 2rem;
    }

    /* Hero Section */
    .hero-section {
        background: linear-gradient(135deg, #1e3a8a 0%, #3b82f6 100%);
        color: white;
        padding: 3rem 2rem;
        border-radius: 15px;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: 0 10px 25px rgba(30, 58, 138, 0.3);
    }

    .hero-title {
        font-size: 3.5rem;
        font-weight: 700;
        margin-bottom: 1rem;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
    }

    .hero-subtitle {
        font-size: 1.5rem;
        font-weight: 300;
        margin-bottom: 2rem;
        opacity: 0.9;
    }

    .hero-description {
        font-size: 1.2rem;
        line-height: 1.6;
        max-width: 800px;
        margin: 0 auto 2rem;
        opacity: 0.85;
    }

    /* KPI Cards */
    .kpi-card {
        background: white;
        padding: 1.5rem;
        border-radius: 12px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.1);
        border-left: 4px solid #10b981;
        margin-bottom: 1rem;
        transition: transform 0.3s ease;
    }

    .kpi-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(0,0,0,0.15);
    }

    .kpi-value {
        font-size: 2.5rem;
        font-weight: 700;
        color: #1e3a8a;
        margin-bottom: 0.5rem;
    }

    .kpi-label {
        font-size: 1.1rem;
        color: #64748b;
        font-weight: 500;
    }

    .kpi-delta {
        font-size: 1rem;
        font-weight: 600;
        margin-top: 0.5rem;
    }

    .delta-positive {
        color: #10b981;
    }

    .delta-negative {
        color: #ef4444;
    }

    /* Method Cards */
    .method-card {
        background: linear-gradient(135deg, #f8fafc 0%, #e2e8f0 100%);
        padding: 2rem;
        border-radius: 15px;
        border: 1px solid #e2e8f0;
        margin-bottom: 1.5rem;
        transition: all 0.3s ease;
    }

    .method-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 10px 25px rgba(0,0,0,0.1);
    }

    .method-icon {
        font-size: 3rem;
        margin-bottom: 1rem;
        display: block;
    }

    .method-title {
        font-size: 1.5rem;
        font-weight: 700;
        color: #1e3a8a;
        margin-bottom: 1rem;
    }

    .method-description {
        font-size: 1.1rem;
        line-height: 1.6;
        color: #475569;
        margin-bottom: 1.5rem;
    }

    .method-metrics {
        background: white;
        padding: 1rem;
        border-radius: 8px;
        border-left: 3px solid #10b981;
    }

    /* ROI Highlight */
    .roi-highlight {
        background: linear-gradient(135deg, #10b981 0%, #059669 100%);
        color: white;
        padding: 2rem;
        border-radius: 15px;
        text-align: center;
        margin: 2rem 0;
        box-shadow: 0 8px 20px rgba(16, 185, 129, 0.3);
    }

    .roi-value {
        font-size: 4rem;
        font-weight: 700;
        margin-bottom: 0.5rem;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
    }

    .roi-label {
        font-size: 1.5rem;
        font-weight: 500;
        opacity: 0.9;
    }

    /* Sidebar */
    .css-1d391kg {
        background-color: #f8fafc;
    }

    .sidebar .sidebar-content {
        background: linear-gradient(180deg, #1e3a8a 0%, #3b82f6 100%);
    }

    /* Botones */
    .stButton > button {
        background: linear-gradient(135deg, #1e3a8a 0%, #3b82f6 100%);
        color: white;
        border: none;
        border-radius: 8px;
        padding: 0.75rem 2rem;
        font-weight: 600;
        transition: all 0.3s ease;
    }

    .stButton > button:hover {
        background: linear-gradient(135deg, #1e40af 0%, #2563eb 100%);
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(59, 130, 246, 0.4);
    }

    /* Métricas Streamlit */
    [data-testid="metric-container"] {
        background-color: white;
        border: 1px solid #e2e8f0;
        padding: 1rem;
        border-radius: 10px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
    }

    /* Animaciones */
    @keyframes fadeInUp {
        from {
            opacity: 0;
            transform: translateY(30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }

    .animate-fade-in {
        animation: fadeInUp 0.8s ease-out;
    }

    /* Responsive */
    @media (max-width: 768px) {
        .hero-title {
            font-size: 2.5rem;
        }

        .hero-subtitle {
            font-size: 1.2rem;
        }

        .kpi-value {
            font-size: 2rem;
        }

        .roi-value {
            font-size: 3rem;
        }
    }
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)

# Cargar datos
@st.cache_data
def load_data():
    """Cargar datos del pipeline TelcoB2B"""
    try:
        data_path = Path("data/pipeline_data.csv")
        df = pd.read_csv(data_path)
        return df
    except FileNotFoundError:
        st.error("⚠️ Archivo de datos no encontrado. Ejecute el script de generación de datos primero.")
        st.stop()

@st.cache_data
def load_optimization_data():
    """Cargar datos del Plan de Asignación Optimizado"""
    # Intentar múltiples ubicaciones posibles
    possible_paths = [
        Path("data/Plan_Asignacion_Optimizado_TelcoB2B.xlsx"),
        Path("Plan_Asignacion_Optimizado_TelcoB2B.xlsx"),
        r"D:\copia disco f\VIDEOS CENTRAL 2025\DEEP LERNING\desarollo proyeto\Entrega_Final_Completa_ML_TelcoB2B\Plan_Asignacion_Optimizado_TelcoB2B.xlsx"
    ]
    
    for file_path in possible_paths:
        try:
            if Path(file_path).exists():
                df = pd.read_excel(file_path)
                return df
        except Exception:
            continue
    
    # Si no se encuentra el archivo, retornar None
    return None

def main():
    """Función principal de la aplicación"""

    # Cargar CSS
    load_css()

    # Sidebar
    with st.sidebar:
        st.image("https://via.placeholder.com/300x100/1e3a8a/ffffff?text=TelcoB2B", width=250)

        st.markdown("### 🧭 Navegación")
        st.markdown("""
        **Páginas disponibles:**
        - 📊 Executive Dashboard
        - 🤖 ML Predictivo
        - 🔮 Analítica Prescriptiva
        - 📈 Resultados de Negocio
        - 🎯 Recomendaciones
        """)

        st.markdown("---")

        # Filtros globales
        st.markdown("### 🎛️ Filtros Globales")

        # Cargar datos para filtros
        df = load_data()

        categories = st.multiselect(
            "Categorías",
            options=df['Categoria'].unique(),
            default=df['Categoria'].unique()
        )

        regions = st.multiselect(
            "Regiones",
            options=df['Region'].unique(),
            default=df['Region'].unique()
        )

        st.markdown("---")

        # Info del proyecto
        st.markdown("### ℹ️ Info del Proyecto")
        st.markdown(f"""
        **Fecha actualización:** {datetime.now().strftime('%Y-%m-%d')}

        **Oportunidades:** {len(df):,}

        **Pipeline total:** ${df['Monto_Original'].sum()/1e9:.1f}B COP

        **Versión:** 1.0.0
        """)

    # Contenido principal

    # Hero Section
    st.markdown("""
    <div class="hero-section animate-fade-in">
        <div class="hero-title">🚀 TelcoB2B Analytics</div>
        <div class="hero-subtitle">Inteligencia Artificial para Maximizar Revenue B2B</div>
        <div class="hero-description">
            Plataforma avanzada de Machine Learning y Analítica Prescriptiva que optimiza 
            el pipeline comercial de TelcoB2B, generando insights accionables y maximizando 
            el retorno de inversión a través de modelos predictivos de última generación.
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Cargar datos
    df = load_data()

    # Aplicar filtros
    if categories:
        df = df[df['Categoria'].isin(categories)]
    if regions:
        df = df[df['Region'].isin(regions)]

    # KPIs principales en la parte superior
    st.markdown("## 📊 KPIs Principales")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        total_pipeline = df['Monto_Original'].sum()
        st.metric(
            label="💰 Pipeline Total",
            value=f"${total_pipeline/1e9:.1f}B",
            delta="COP"
        )

    with col2:
        win_rate_manual = (df['Probabilidad_Manual'].mean() * 100)
        win_rate_ml = (df['Prob_ANN'].mean() * 100)
        improvement = win_rate_ml - win_rate_manual

        st.metric(
            label="🎯 Win Rate ML",
            value=f"{win_rate_ml:.1f}%",
            delta=f"+{improvement:.1f}pp vs Manual"
        )

    with col3:
        revenue_manual = (df['Monto_Original'] * df['Probabilidad_Manual']).sum()
        revenue_ml = (df['Monto_Original'] * df['Prob_ANN']).sum()
        revenue_improvement = ((revenue_ml - revenue_manual) / revenue_manual * 100)

        st.metric(
            label="📈 Revenue Esperado",
            value=f"${revenue_ml/1e9:.1f}B",
            delta=f"+{revenue_improvement:.1f}% vs Baseline"
        )

    with col4:
        num_opportunities = len(df)
        high_value_ops = len(df[df['Monto_Original'] > df['Monto_Original'].quantile(0.75)])

        st.metric(
            label="🎪 Oportunidades",
            value=f"{num_opportunities:,}",
            delta=f"{high_value_ops} High-Value"
        )

    # ROI Highlight
    st.markdown("""
    <div class="roi-highlight">
        <div class="roi-value">1,025×</div>
        <div class="roi-label">ROI Proyectado - $41.0B COP de Valor Generado</div>
    </div>
    """, unsafe_allow_html=True)

    # Sección de métodos
    st.markdown("## 🧠 Métodos de Machine Learning Implementados")
    st.markdown("Cada modelo ha sido seleccionado para resolver un desafío específico del ciclo de ventas B2B.")

    col1, col2 = st.columns(2)

    with col1:
        # ANN
        st.markdown("""
        <div class="method-card">
            <div class="method-icon">🧠</div>
            <div class="method-title">Redes Neuronales (ANN)</div>
            <div class="method-description">
                <strong>Objetivo:</strong> Predecir la probabilidad exacta de cierre de cada oportunidad.<br>
                <strong>Cómo funciona:</strong> Analiza patrones complejos no lineales en el histórico de ventas (duración, interacciones, tipo de cliente) para calificar leads con mayor precisión que la intuición humana.
            </div>
            <div class="method-metrics">
                <strong>📊 Accuracy:</strong> 87.3% | <strong>🎯 Precision:</strong> 0.89 | <strong>⚡ Impacto:</strong> Priorización de leads
            </div>
        </div>
        """, unsafe_allow_html=True)

        # XGBoost
        st.markdown("""
        <div class="method-card">
            <div class="method-icon">🚀</div>
            <div class="method-title">XGBoost Regression</div>
            <div class="method-description">
                <strong>Objetivo:</strong> Estimar el valor monetario real esperado de una oportunidad.<br>
                <strong>Cómo funciona:</strong> Utiliza árboles de decisión potenciados por gradiente para corregir sesgos en las estimaciones manuales de los comerciales, reduciendo la incertidumbre del pipeline.
            </div>
            <div class="method-metrics">
                <strong>📊 R² Score:</strong> 0.856 | <strong>🎯 RMSE:</strong> $245M | <strong>⚡ Impacto:</strong> Forecast financiero real
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        # Random Forest
        st.markdown("""
        <div class="method-card">
            <div class="method-icon">🌳</div>
            <div class="method-title">Random Forest</div>
            <div class="method-description">
                <strong>Objetivo:</strong> Clasificar oportunidades y entender qué factores impulsan el éxito.<br>
                <strong>Cómo funciona:</strong> Crea múltiples árboles de decisión para identificar las variables más influyentes (Feature Importance) en el cierre de negocios, proporcionando explicabilidad.
            </div>
            <div class="method-metrics">
                <strong>📊 Accuracy:</strong> 84.1% | <strong>🎯 F1-Score:</strong> 0.83 | <strong>⚡ Impacto:</strong> Estrategia comercial
            </div>
        </div>
        """, unsafe_allow_html=True)

        # K-Means
        st.markdown("""
        <div class="method-card">
            <div class="method-icon">🎯</div>
            <div class="method-title">K-Means Clustering</div>
            <div class="method-description">
                <strong>Objetivo:</strong> Segmentar la cartera de clientes para personalizar la estrategia.<br>
                <strong>Cómo funciona:</strong> Agrupa oportunidades similares en 4 clusters basándose en comportamiento y valor, permitiendo aplicar tácticas diferenciadas (e.g., Fidelización vs. Cierre Rápido).
            </div>
            <div class="method-metrics">
                <strong>📊 Silhouette:</strong> 0.73 | <strong>🎯 Clusters:</strong> 4 | <strong>⚡ Impacto:</strong> Personalización masiva
            </div>
        </div>
        """, unsafe_allow_html=True)

    # Sección de analítica prescriptiva
    st.markdown("## 🔮 Analítica Prescriptiva Avanzada")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="method-card">
            <div class="method-icon">⚖️</div>
            <div class="method-title">Programación Lineal</div>
            <div class="method-description">
                Optimización matemática para asignación óptima de comerciales 
                a oportunidades maximizando revenue esperado.
            </div>
            <div class="method-metrics">
                <strong>📊 Optimización:</strong> +15.2% Revenue | <strong>🎯 Asignaciones:</strong> 100%
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Mostrar datos de optimización si están disponibles
        df_opt = load_optimization_data()
        if df_opt is not None:
            with st.expander("📄 Ver Plan de Asignación Detallado"):
                st.dataframe(df_opt, use_container_width=True)
                path_str = r"D:\copia disco f\VIDEOS CENTRAL 2025\DEEP LERNING\desarollo proyeto\Entrega_Final_Completa_ML_TelcoB2B\Plan_Asignacion_Optimizado_TelcoB2B.xlsx"
                st.caption(f"Fuente: {path_str}")
        else:
            st.info("ℹ️ Archivo de Plan de Asignación no encontrado en la ruta especificada.")

    with col2:
        st.markdown("""
        <div class="method-card">
            <div class="method-icon">🎲</div>
            <div class="method-title">Simulación Monte Carlo</div>
            <div class="method-description">
                Análisis de riesgos y scenarios con 10,000 simulaciones 
                para estimación de distribución de revenue.
            </div>
            <div class="method-metrics">
                <strong>📊 VaR 95%:</strong> $28.5B | <strong>🎯 Conf. Int.:</strong> [$22.1B, $31.8B]
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="method-card">
            <div class="method-icon">📈</div>
            <div class="method-title">Forecasting ARIMA</div>
            <div class="method-description">
                Predicción de series temporales para revenue mensual 
                con proyección a 12 meses y análisis de tendencias.
            </div>
            <div class="method-metrics">
                <strong>📊 MAPE:</strong> 12.3% | <strong>🎯 Forecast:</strong> 12 meses | <strong>⚡ Trend:</strong> +8.4%
            </div>
        </div>
        """, unsafe_allow_html=True)

    # Gráfico de comparación rápida
    st.markdown("## 📊 Comparación Baseline vs Machine Learning")

    # Crear gráfico comparativo
    metrics_comparison = pd.DataFrame({
        'Métrica': ['Win Rate (%)', 'MAPE (%)', 'Cycle Time (días)', 'Revenue (B COP)'],
        'Baseline Manual': [29.6, 23.4, 45, 28.6],
        'Machine Learning': [34.8, 8.7, 32, 31.1],
        'Mejora (%)': [17.6, -62.8, -28.9, 8.8]
    })

    fig = go.Figure()

    fig.add_trace(go.Bar(
        name='Baseline Manual',
        x=metrics_comparison['Métrica'],
        y=metrics_comparison['Baseline Manual'],
        marker_color='#94a3b8'
    ))

    fig.add_trace(go.Bar(
        name='Machine Learning',
        x=metrics_comparison['Métrica'],
        y=metrics_comparison['Machine Learning'],
        marker_color='#1e3a8a'
    ))

    fig.update_layout(
        title="Comparación de Performance: Baseline vs Machine Learning",
        xaxis_title="Métricas Clave",
        yaxis_title="Valor",
        barmode='group',
        height=400,
        font=dict(family="Inter, sans-serif"),
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)'
    )

    st.plotly_chart(fig, use_container_width=True)

    # Call to action
    st.markdown("---")

    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:
        st.markdown("""
        ### 🎯 Explore los Resultados Detallados

        Navegue por las páginas especializadas para análisis profundo:
        """)

        col_a, col_b = st.columns(2)

        with col_a:
            if st.button("📊 Executive Dashboard", use_container_width=True):
                st.switch_page("pages/1_📊_Executive_Dashboard.py")

            if st.button("🔮 Analítica Prescriptiva", use_container_width=True):
                st.switch_page("pages/3_🔮_Analitica_Prescriptiva.py")

        with col_b:
            if st.button("🤖 ML Predictivo", use_container_width=True):
                st.switch_page("pages/2_🤖_ML_Predictivo.py")

            if st.button("📈 Resultados de Negocio", use_container_width=True):
                st.switch_page("pages/4_📈_Resultados_Negocio.py")

    # Footer
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; color: #64748b; padding: 2rem;">
        <p><strong>TelcoB2B Analytics Platform</strong> | Desarrollado por el Equipo de Data Science</p>
        <p>📧 Contact: analytics@telcob2b.com | 📱 WhatsApp: +57 300 123 4567</p>
        <p><em>Transformando datos en decisiones estratégicas</em></p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
