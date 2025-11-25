import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np
from pathlib import Path
import sys

# Agregar directorio utils al path para importar el módulo de Monte Carlo
sys.path.append(str(Path(__file__).parent.parent))
from utils.monte_carlo import MonteCarloSimulator, format_currency

st.set_page_config(page_title="Recomendaciones - TelcoB2B", page_icon="🎯", layout="wide")

# CSS personalizado
def load_css():
    css = """
    <style>
    .monte-carlo-section {
        background: linear-gradient(135deg, #f0f9ff 0%, #e0f2fe 100%);
        padding: 2rem;
        border-radius: 15px;
        margin: 2rem 0;
        border-left: 5px solid #0284c7;
    }
    
    .risk-card {
        background: white;
        padding: 1.5rem;
        border-radius: 12px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.1);
        margin-bottom: 1rem;
        border-left: 4px solid #10b981;
    }
    
    .risk-high {
        border-left-color: #ef4444 !important;
    }
    
    .risk-medium {
        border-left-color: #f59e0b !important;
    }
    
    .risk-low {
        border-left-color: #10b981 !important;
    }
    
    .scenario-card {
        background: linear-gradient(135deg, #ffffff 0%, #f8fafc 100%);
        padding: 1.5rem;
        border-radius: 10px;
        border: 2px solid #e2e8f0;
        margin: 0.5rem 0;
        transition: all 0.3s ease;
    }
    
    .scenario-card:hover {
        transform: translateY(-3px);
        box-shadow: 0 6px 20px rgba(0,0,0,0.15);
    }
    
    .metric-highlight {
        font-size: 2rem;
        font-weight: 700;
        color: #1e3a8a;
        margin: 0.5rem 0;
    }
    
    .simulation-badge {
        background: #10b981;
        color: white;
        padding: 0.5rem 1rem;
        border-radius: 20px;
        font-weight: 600;
        display: inline-block;
        margin: 0.5rem 0;
    }
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)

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

def run_monte_carlo_simulation(df, num_simulations=10000):
    """Ejecutar simulación Monte Carlo"""
    with st.spinner(f'🎲 Ejecutando {num_simulations:,} simulaciones Monte Carlo...'):
        # Simulación con ML
        simulator_ml = MonteCarloSimulator(df, num_simulations)
        simulator_ml.simulate_revenue(use_ml_predictions=True)
        
        # Simulación con Manual
        simulator_manual = MonteCarloSimulator(df, num_simulations)
        simulator_manual.simulate_revenue(use_ml_predictions=False)
        
        return simulator_ml, simulator_manual

def plot_distribution(simulator_ml, simulator_manual):
    """Graficar distribución de resultados"""
    fig = go.Figure()
    
    # Distribución ML
    fig.add_trace(go.Histogram(
        x=simulator_ml.simulation_results / 1e9,
        name='Predicciones ML',
        nbinsx=50,
        opacity=0.7,
        marker_color='#3b82f6',
        histnorm='probability'
    ))
    
    # Distribución Manual
    fig.add_trace(go.Histogram(
        x=simulator_manual.simulation_results / 1e9,
        name='Estimaciones Manuales',
        nbinsx=50,
        opacity=0.7,
        marker_color='#94a3b8',
        histnorm='probability'
    ))
    
    # Líneas verticales para medias
    ml_mean = np.mean(simulator_ml.simulation_results) / 1e9
    manual_mean = np.mean(simulator_manual.simulation_results) / 1e9
    
    fig.add_vline(x=ml_mean, line_dash="dash", line_color="#1e3a8a", 
                  annotation_text=f"Media ML: ${ml_mean:.1f}B", 
                  annotation_position="top")
    
    fig.add_vline(x=manual_mean, line_dash="dash", line_color="#64748b", 
                  annotation_text=f"Media Manual: ${manual_mean:.1f}B", 
                  annotation_position="bottom")
    
    fig.update_layout(
        title="Distribución de Revenue Esperado - Monte Carlo (10,000 Simulaciones)",
        xaxis_title="Revenue Esperado (Billones COP)",
        yaxis_title="Probabilidad",
        barmode='overlay',
        height=500,
        showlegend=True,
        font=dict(family="Inter, sans-serif"),
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)'
    )
    
    return fig

def plot_confidence_intervals(simulator_ml):
    """Graficar intervalos de confianza"""
    percentiles = [5, 10, 25, 50, 75, 90, 95]
    values = [np.percentile(simulator_ml.simulation_results, p) / 1e9 for p in percentiles]
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=percentiles,
        y=values,
        mode='lines+markers',
        name='Revenue Esperado',
        line=dict(color='#3b82f6', width=3),
        marker=dict(size=10, color='#1e3a8a')
    ))
    
    # Área de confianza 90%
    fig.add_hrect(
        y0=values[1], y1=values[-2],
        fillcolor="#3b82f6", opacity=0.1,
        layer="below", line_width=0,
        annotation_text="Intervalo 90% Confianza",
        annotation_position="top right"
    )
    
    fig.update_layout(
        title="Análisis de Percentiles - Revenue Esperado",
        xaxis_title="Percentil",
        yaxis_title="Revenue (Billones COP)",
        height=400,
        font=dict(family="Inter, sans-serif"),
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)'
    )
    
    return fig

def plot_scenario_comparison(scenarios_ml, scenarios_manual):
    """Comparar escenarios ML vs Manual"""
    fig = go.Figure()
    
    fig.add_trace(go.Bar(
        name='Machine Learning',
        x=scenarios_ml['Escenario'],
        y=scenarios_ml['Revenue_Esperado'] / 1e9,
        marker_color='#3b82f6',
        text=[f"${val/1e9:.1f}B" for val in scenarios_ml['Revenue_Esperado']],
        textposition='outside'
    ))
    
    fig.add_trace(go.Bar(
        name='Manual',
        x=scenarios_manual['Escenario'],
        y=scenarios_manual['Revenue_Esperado'] / 1e9,
        marker_color='#94a3b8',
        text=[f"${val/1e9:.1f}B" for val in scenarios_manual['Revenue_Esperado']],
        textposition='outside'
    ))
    
    fig.update_layout(
        title="Análisis de Escenarios: ML vs Manual",
        xaxis_title="Escenario",
        yaxis_title="Revenue Esperado (Billones COP)",
        barmode='group',
        height=450,
        font=dict(family="Inter, sans-serif"),
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)'
    )
    
    return fig

def plot_risk_metrics(simulator_ml):
    """Visualizar métricas de riesgo"""
    stats = simulator_ml.get_statistics()
    
    # Crear gráfico de caja y bigotes
    fig = go.Figure()
    
    fig.add_trace(go.Box(
        y=simulator_ml.simulation_results / 1e9,
        name='Revenue Distribution',
        marker_color='#3b82f6',
        boxmean='sd'
    ))
    
    fig.update_layout(
        title="Distribución de Riesgo - Revenue Esperado",
        yaxis_title="Revenue (Billones COP)",
        height=400,
        showlegend=False,
        font=dict(family="Inter, sans-serif"),
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)'
    )
    
    return fig

def main():
    load_css()
    
    st.title("🎯 Recomendaciones Estratégicas y Análisis de Riesgo")
    st.markdown("---")
    
    # Cargar datos
    df = load_data()
    if df.empty:
        st.warning("⚠️ Datos no encontrados. Asegúrese de que el archivo pipeline_data.csv exista.")
        return
    
    # ============================================
    # SECCIÓN MONTE CARLO
    # ============================================
    st.markdown("""
    <div class="monte-carlo-section">
        <h2>🎲 Análisis Monte Carlo de Riesgo</h2>
        <p style="font-size: 1.1rem; margin-top: 1rem;">
            Simulación estocástica de 10,000 escenarios para evaluar la distribución de 
            revenue esperado y cuantificar el riesgo asociado a las predicciones.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Parámetros de simulación
    col1, col2, col3 = st.columns(3)
    with col1:
        num_simulations = st.selectbox(
            "Número de Simulaciones",
            [1000, 5000, 10000, 50000],
            index=2
        )
    with col2:
        confidence_level = st.slider(
            "Nivel de Confianza",
            min_value=0.90,
            max_value=0.99,
            value=0.95,
            step=0.01,
            format="%.2f"
        )
    with col3:
        st.markdown(f"""
        <div class="simulation-badge">
            ✓ {num_simulations:,} Simulaciones
        </div>
        """, unsafe_allow_html=True)
    
    # Ejecutar simulación
    if st.button("🚀 Ejecutar Simulación Monte Carlo", use_container_width=True, type="primary"):
        simulator_ml, simulator_manual = run_monte_carlo_simulation(df, num_simulations)
        
        # Guardar en session state
        st.session_state['simulator_ml'] = simulator_ml
        st.session_state['simulator_manual'] = simulator_manual
        st.success("✅ Simulación completada exitosamente!")
    
    # Mostrar resultados si existen
    if 'simulator_ml' in st.session_state:
        simulator_ml = st.session_state['simulator_ml']
        simulator_manual = st.session_state['simulator_manual']
        
        st.markdown("---")
        st.markdown("## 📊 Resultados de la Simulación")
        
        # KPIs principales
        stats_ml = simulator_ml.get_statistics()
        stats_manual = simulator_manual.get_statistics()
        risk_metrics = simulator_ml.risk_metrics()
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            improvement = ((stats_ml['mean'] - stats_manual['mean']) / stats_manual['mean'] * 100)
            st.metric(
                label="💰 Revenue Esperado (ML)",
                value=format_currency(stats_ml['mean']),
                delta=f"+{improvement:.1f}% vs Manual"
            )
        
        with col2:
            ci_lower, ci_upper = simulator_ml.get_confidence_interval(confidence_level)
            st.metric(
                label=f"📊 Intervalo {int(confidence_level*100)}% Confianza",
                value=format_currency(stats_ml['median']),
                delta=f"±{format_currency(ci_upper - ci_lower)}"
            )
        
        with col3:
            st.metric(
                label="⚠️ VaR 95% (Worst Case)",
                value=format_currency(stats_ml['var_95']),
                delta=f"{((stats_ml['var_95'] - stats_ml['mean']) / stats_ml['mean'] * 100):.1f}%"
            )
        
        with col4:
            cv = risk_metrics['coefficient_of_variation']
            risk_level = "Bajo" if cv < 10 else "Medio" if cv < 20 else "Alto"
            st.metric(
                label="📈 Coef. Variación",
                value=f"{cv:.1f}%",
                delta=f"Riesgo {risk_level}"
            )
        
        # Gráfico de distribución
        st.markdown("### 📈 Distribución de Probabilidad del Revenue")
        fig_dist = plot_distribution(simulator_ml, simulator_manual)
        st.plotly_chart(fig_dist, use_container_width=True)
        
        # Análisis de escenarios
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("### 🎯 Análisis de Percentiles")
            fig_percentiles = plot_confidence_intervals(simulator_ml)
            st.plotly_chart(fig_percentiles, use_container_width=True)
        
        with col2:
            st.markdown("### 📊 Distribución de Riesgo")
            fig_risk = plot_risk_metrics(simulator_ml)
            st.plotly_chart(fig_risk, use_container_width=True)
        
        # Comparación de escenarios
        st.markdown("### 🔍 Escenarios de Revenue")
        
        scenarios_ml = simulator_ml.scenario_analysis()
        scenarios_manual = simulator_manual.scenario_analysis()
        
        fig_scenarios = plot_scenario_comparison(scenarios_ml, scenarios_manual)
        st.plotly_chart(fig_scenarios, use_container_width=True)
        
        # Tabla de escenarios detallada
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("#### 🤖 Escenarios con Machine Learning")
            scenarios_ml_display = scenarios_ml.copy()
            scenarios_ml_display['Revenue_Esperado'] = scenarios_ml_display['Revenue_Esperado'].apply(
                lambda x: format_currency(x)
            )
            scenarios_ml_display['Dif_vs_Base'] = scenarios_ml_display['Dif_vs_Base'].apply(
                lambda x: format_currency(x)
            )
            scenarios_ml_display['Dif_vs_Base_Pct'] = scenarios_ml_display['Dif_vs_Base_Pct'].apply(
                lambda x: f"{x:+.1f}%"
            )
            st.dataframe(scenarios_ml_display, use_container_width=True, hide_index=True)
        
        with col2:
            st.markdown("#### 📝 Escenarios con Estimación Manual")
            scenarios_manual_display = scenarios_manual.copy()
            scenarios_manual_display['Revenue_Esperado'] = scenarios_manual_display['Revenue_Esperado'].apply(
                lambda x: format_currency(x)
            )
            scenarios_manual_display['Dif_vs_Base'] = scenarios_manual_display['Dif_vs_Base'].apply(
                lambda x: format_currency(x)
            )
            scenarios_manual_display['Dif_vs_Base_Pct'] = scenarios_manual_display['Dif_vs_Base_Pct'].apply(
                lambda x: f"{x:+.1f}%"
            )
            st.dataframe(scenarios_manual_display, use_container_width=True, hide_index=True)
        
        # Métricas avanzadas de riesgo
        st.markdown("### ⚡ Métricas Avanzadas de Riesgo")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown(f"""
            <div class="risk-card risk-low">
                <h4>📊 Desviación Estándar</h4>
                <div class="metric-highlight">{format_currency(stats_ml['std'])}</div>
                <p>Volatilidad del revenue esperado</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"""
            <div class="risk-card risk-medium">
                <h4>🎯 Expected Shortfall (CVaR 95%)</h4>
                <div class="metric-highlight">{format_currency(risk_metrics['expected_shortfall_95'])}</div>
                <p>Pérdida esperada en el peor 5% de los casos</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            prob_loss = risk_metrics['probability_loss_10pct'] * 100
            risk_class = "risk-low" if prob_loss < 10 else "risk-medium" if prob_loss < 30 else "risk-high"
            st.markdown(f"""
            <div class="risk-card {risk_class}">
                <h4>⚠️ Probabilidad Caída >10%</h4>
                <div class="metric-highlight">{prob_loss:.1f}%</div>
                <p>Riesgo de caída significativa del revenue</p>
            </div>
            """, unsafe_allow_html=True)
        
        # Análisis de probabilidad de umbrales
        st.markdown("### 🎯 Probabilidad de Alcanzar Objetivos")
        
        thresholds = [
            ("Conservador", stats_ml['mean'] * 0.9),
            ("Base", stats_ml['mean']),
            ("Optimista", stats_ml['mean'] * 1.1),
            ("Stretch", stats_ml['mean'] * 1.2)
        ]
        
        threshold_data = []
        for name, threshold in thresholds:
            prob = simulator_ml.get_probability_threshold(threshold) * 100
            threshold_data.append({
                'Objetivo': name,
                'Revenue_Objetivo': threshold,
                'Probabilidad': prob
            })
        
        threshold_df = pd.DataFrame(threshold_data)
        
        fig_threshold = go.Figure()
        
        colors = ['#10b981', '#3b82f6', '#f59e0b', '#ef4444']
        
        fig_threshold.add_trace(go.Bar(
            x=threshold_df['Objetivo'],
            y=threshold_df['Probabilidad'],
            marker_color=colors,
            text=[f"{p:.1f}%" for p in threshold_df['Probabilidad']],
            textposition='outside'
        ))
        
        fig_threshold.update_layout(
            title="Probabilidad de Alcanzar Diferentes Objetivos de Revenue",
            xaxis_title="Objetivo",
            yaxis_title="Probabilidad (%)",
            height=400,
            font=dict(family="Inter, sans-serif"),
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)'
        )
        
        st.plotly_chart(fig_threshold, use_container_width=True)
        
        # Insights clave
        st.markdown("### 💡 Insights Clave de la Simulación")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.info(f"""
            **📊 Distribución del Revenue:**
            - Revenue esperado (promedio): **{format_currency(stats_ml['mean'])}**
            - Revenue mediano: **{format_currency(stats_ml['median'])}**
            - Rango (P10-P90): **{format_currency(stats_ml['q25'])}** a **{format_currency(stats_ml['q75'])}**
            - Mejora vs Manual: **+{improvement:.1f}%**
            """)
        
        with col2:
            st.warning(f"""
            **⚠️ Análisis de Riesgo:**
            - Coeficiente de variación: **{cv:.1f}% ({risk_level})**
            - VaR 95%: **{format_currency(stats_ml['var_95'])}**
            - Probabilidad de caída >10%: **{prob_loss:.1f}%**
            - Sharpe Ratio: **{risk_metrics['sharpe_ratio']:.2f}**
            """)
    
    else:
        st.info("👆 Haga clic en 'Ejecutar Simulación Monte Carlo' para comenzar el análisis de riesgo.")
    
    # ============================================
    # RECOMENDACIONES ESTRATÉGICAS
    # ============================================
    st.markdown("---")
    st.markdown("### 🚀 Roadmap de Implementación")
    
    st.info("Estas recomendaciones están basadas en los insights generados por los modelos predictivos y el análisis Monte Carlo.")

    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### Corto Plazo (0-3 Meses)")
        st.markdown("""
        - ✅ **Adopción de Herramienta**: Desplegar este dashboard a todos los gerentes regionales.
        - ✅ **Capacitación**: Entrenar al equipo de ventas en la interpretación de la 'Probabilidad de Cierre'.
        - ✅ **Foco en High-Value**: Priorizar las oportunidades con >80% probabilidad y monto >$500M.
        - 🎲 **Gestión de Riesgo**: Implementar análisis Monte Carlo mensual para ajustar estrategias.
        """)
        
    with col2:
        st.markdown("#### Mediano Plazo (3-12 Meses)")
        st.markdown("""
        - 🔄 **Feedback Loop**: Integrar retroalimentación de ventas para re-entrenar modelos.
        - 🤖 **Automatización**: Automatizar la asignación de leads basada en el modelo de optimización.
        - 📊 **Nuevas Fuentes**: Incorporar datos de interacción en redes sociales y emails.
        - 📈 **Risk-Adjusted Goals**: Establecer objetivos ajustados por riesgo basados en simulaciones.
        """)

    st.markdown("### 💡 Acciones Específicas por Segmento")
    
    with st.expander("Ver Acciones por Cluster", expanded=False):
        st.markdown("""
        | Cluster | Perfil | Estrategia Recomendada |
        |---------|--------|------------------------|
        | **0** | Alto Valor, Baja Probabilidad | **Nurturing**: Asignar a especialistas senior, ofrecer demos personalizados. |
        | **1** | Bajo Valor, Alta Probabilidad | **Automatización**: Cerrar rápido con ofertas estandarizadas. |
        | **2** | Alto Valor, Alta Probabilidad | **Prioridad Total**: Seguimiento diario, descuentos estratégicos si es necesario. |
        | **3** | Churn Risk | **Retención**: Analizar motivos de riesgo, ofrecer planes de fidelización. |
        """)

if __name__ == "__main__":
    main()
