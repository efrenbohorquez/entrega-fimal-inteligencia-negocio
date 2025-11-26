import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np
from pathlib import Path
import sys

# Agregar utils al path
sys.path.append(str(Path(__file__).parent.parent))
from utils.monte_carlo import MonteCarloSimulator, format_currency

st.set_page_config(page_title="Simulación Monte Carlo - TelcoB2B", page_icon="🎲", layout="wide")

# CSS personalizado
def load_css():
    css = """
    <style>
    .simulation-header {
        background: linear-gradient(135deg, #8b5cf6 0%, #6366f1 100%);
        color: white;
        padding: 2.5rem;
        border-radius: 15px;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: 0 10px 25px rgba(139, 92, 246, 0.3);
    }
    
    .scenario-badge {
        padding: 0.5rem 1rem;
        border-radius: 20px;
        font-weight: 600;
        display: inline-block;
        margin: 0.5rem;
    }
    
    .badge-pessimistic {
        background: #fee2e2;
        color: #991b1b;
    }
    
    .badge-base {
        background: #dbeafe;
        color: #1e40af;
    }
    
    .badge-optimistic {
        background: #d1fae5;
        color: #065f46;
    }
    
    .extreme-event-card {
        background: white;
        padding: 1.5rem;
        border-radius: 12px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.1);
        margin: 1rem 0;
        border-left: 5px solid #ef4444;
    }
    
    .variable-card {
        background: linear-gradient(135deg, #ffffff 0%, #faf5ff 100%);
        padding: 1.5rem;
        border-radius: 12px;
        border: 2px solid #e9d5ff;
        margin: 1rem 0;
        transition: all 0.3s ease;
    }
    
    .variable-card:hover {
        transform: translateY(-3px);
        box-shadow: 0 6px 20px rgba(139, 92, 246, 0.2);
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

def plot_distribution_histogram(results, title="Distribución de Revenue"):
    """Histograma de distribución con estadísticas"""
    fig = go.Figure()
    
    fig.add_trace(go.Histogram(
        x=results / 1e9,
        nbinsx=50,
        name='Frecuencia',
        marker_color='#8b5cf6',
        opacity=0.7
    ))
    
    # Líneas de percentiles
    mean_val = np.mean(results) / 1e9
    p10 = np.percentile(results, 10) / 1e9
    p90 = np.percentile(results, 90) / 1e9
    
    fig.add_vline(x=mean_val, line_dash="dash", line_color="#1e40af", 
                  annotation_text=f"Media: ${mean_val:.1f}B", 
                  annotation_position="top")
    
    fig.add_vline(x=p10, line_dash="dot", line_color="#ef4444", 
                  annotation_text=f"P10: ${p10:.1f}B")
    
    fig.add_vline(x=p90, line_dash="dot", line_color="#10b981", 
                  annotation_text=f"P90: ${p90:.1f}B")
    
    fig.update_layout(
        title=title,
        xaxis_title="Revenue (Billones COP)",
        yaxis_title="Frecuencia",
        height=500,
        font=dict(family="Inter, sans-serif"),
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        showlegend=False
    )
    
    return fig

def plot_cumulative_distribution(results):
    """Función de distribución acumulada (CDF)"""
    sorted_results = np.sort(results) / 1e9
    cumulative = np.arange(1, len(sorted_results) + 1) / len(sorted_results)
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=sorted_results,
        y=cumulative * 100,
        mode='lines',
        name='CDF',
        line=dict(color='#8b5cf6', width=3),
        fill='tozeroy',
        fillcolor='rgba(139, 92, 246, 0.2)'
    ))
    
    # Marcar percentiles clave
    percentiles = [10, 25, 50, 75, 90]
    for p in percentiles:
        val = np.percentile(sorted_results, p)
        fig.add_trace(go.Scatter(
            x=[val],
            y=[p],
            mode='markers',
            marker=dict(size=12, color='#1e40af'),
            name=f'P{p}',
            hovertemplate=f'<b>P{p}</b>: ${val:.1f}B<extra></extra>'
        ))
    
    fig.update_layout(
        title="Función de Distribución Acumulada (CDF)",
        xaxis_title="Revenue (Billones COP)",
        yaxis_title="Probabilidad Acumulada (%)",
        height=450,
        font=dict(family="Inter, sans-serif"),
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        showlegend=True
    )
    
    return fig

def plot_extreme_events(extreme_analysis, results):
    """Visualización de eventos extremos en las colas de la distribución"""
    fig = go.Figure()
    
    # Histograma
    fig.add_trace(go.Histogram(
        x=results / 1e9,
        nbinsx=60,
        marker_color='#94a3b8',
        name='Distribución',
        opacity=0.6
    ))
    
    # Marcar zonas extremas
    extreme_low = extreme_analysis['extreme_low_threshold'] / 1e9
    extreme_high = extreme_analysis['extreme_high_threshold'] / 1e9
    catastrophic = extreme_analysis['catastrophic_threshold'] / 1e9
    exceptional = extreme_analysis['exceptional_threshold'] / 1e9
    
    # Zona catastrófica
    fig.add_vrect(
        x0=np.min(results) / 1e9, x1=catastrophic,
        fillcolor="red", opacity=0.2,
        layer="below", line_width=0,
        annotation_text="Catastrófico (3σ)", annotation_position="top left"
    )
    
    # Zona extrema baja
    fig.add_vrect(
        x0=catastrophic, x1=extreme_low,
        fillcolor="orange", opacity=0.2,
        layer="below", line_width=0,
        annotation_text="Extremo Bajo (2σ)", annotation_position="top left"
    )
    
    # Zona extrema alta
    fig.add_vrect(
        x0=extreme_high, x1=exceptional,
        fillcolor="lightgreen", opacity=0.2,
        layer="below", line_width=0,
        annotation_text="Extremo Alto (2σ)", annotation_position="top right"
    )
    
    # Zona excepcional
    fig.add_vrect(
        x0=exceptional, x1=np.max(results) / 1e9,
        fillcolor="green", opacity=0.2,
        layer="below", line_width=0,
        annotation_text="Excepcional (3σ)", annotation_position="top right"
    )
    
    fig.update_layout(
        title="Análisis de Eventos Extremos (Tail Events)",
        xaxis_title="Revenue (Billones COP)",
        yaxis_title="Frecuencia",
        height=500,
        font=dict(family="Inter, sans-serif"),
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        showlegend=False
    )
    
    return fig

def plot_sensitivity(sensitivity_df, variable_name):
    """Gráfico de análisis de sensibilidad"""
    fig = make_subplots(
        rows=1, cols=2,
        subplot_titles=('Impacto en Revenue Medio', 'Rango de Variabilidad (P10-P90)')
    )
    
    # Revenue medio
    fig.add_trace(
        go.Scatter(
            x=sensitivity_df['Variacion_Pct'],
            y=sensitivity_df['Revenue_Mean'] / 1e9,
            mode='lines+markers',
            name='Revenue Medio',
            line=dict(color='#8b5cf6', width=3),
            marker=dict(size=10)
        ),
        row=1, col=1
    )
    
    # Rango P10-P90
    fig.add_trace(
        go.Scatter(
            x=sensitivity_df['Variacion_Pct'],
            y=sensitivity_df['Revenue_P90'] / 1e9,
            mode='lines',
            name='P90',
            line=dict(color='#10b981', dash='dash'),
            fill=None
        ),
        row=1, col=2
    )
    
    fig.add_trace(
        go.Scatter(
            x=sensitivity_df['Variacion_Pct'],
            y=sensitivity_df['Revenue_P10'] / 1e9,
            mode='lines',
            name='P10',
            line=dict(color='#ef4444', dash='dash'),
            fill='tonexty',
            fillcolor='rgba(139, 92, 246, 0.2)'
        ),
        row=1, col=2
    )
    
    fig.update_xaxes(title_text=f"Variación en {variable_name} (%)", row=1, col=1)
    fig.update_xaxes(title_text=f"Variación en {variable_name} (%)", row=1, col=2)
    fig.update_yaxes(title_text="Revenue (Billones COP)", row=1, col=1)
    fig.update_yaxes(title_text="Revenue (Billones COP)", row=1, col=2)
    
    fig.update_layout(
        height=450,
        font=dict(family="Inter, sans-serif"),
        showlegend=True
    )
    
    return fig

def main():
    load_css()
    
    st.markdown("""
    <div class="simulation-header">
        <h1>🎲 Simulación Monte Carlo</h1>
        <p style="font-size: 1.3rem; margin-top: 1rem;">
            Análisis Estocástico de Escenarios y Evaluación de Riesgos
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Cargar datos
    df = load_data()
    if df.empty:
        st.error("⚠️ No se pudieron cargar los datos.")
        return
    
    st.markdown("""
    ### 📖 ¿Por qué Simulación Monte Carlo?
    
    En el mundo real, el futuro es incierto. Un forecast tradicional de "número único" (ej: "Venderemos $30B") suele ser incorrecto porque no considera la variabilidad.
    
    **Este módulo responde preguntas críticas de negocio:**
    - 🎲 **¿Qué tan seguro es nuestro forecast?** (Rango de confianza)
    - ⚠️ **¿Cuál es el peor escenario posible?** (Para preparar planes de contingencia)
    - 🚀 **¿Cuál es el potencial máximo realista?** (Para establecer metas agresivas)
    
    Al simular 10,000+ futuros posibles, transformamos la incertidumbre en riesgos calculados y gestionables.
    """)
    
    st.markdown("---")
    
    # ============================================
    # CONFIGURACIÓN DE SIMULACIÓN
    # ============================================
    st.markdown("## ⚙️ Configuración de la Simulación")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        num_simulations = st.selectbox(
            "Número de Simulaciones",
            [1000, 5000, 10000, 25000, 50000],
            index=2
        )
    
    with col2:
        use_ml = st.radio(
            "Tipo de Predicción",
            ["Machine Learning (ANN)", "Manual"],
            index=0
        )
        use_ml_bool = (use_ml == "Machine Learning (ANN)")
    
    with col3:
        uncertainty = st.slider(
            "Factor de Incertidumbre",
            min_value=0.05,
            max_value=0.30,
            value=0.15,
            step=0.05,
            format="%.2f",
            help="Desviación estándar como % de la probabilidad base"
        )
    
    # ============================================
    # EJECUTAR SIMULACIÓN
    # ============================================
    if st.button("🚀 Ejecutar Simulación Monte Carlo", use_container_width=True, type="primary"):
        with st.spinner(f'🎲 Ejecutando {num_simulations:,} simulaciones...'):
            simulator = MonteCarloSimulator(df, num_simulations)
            results = simulator.simulate_revenue(use_ml_bool, uncertainty)
            
            # Guardar en session state
            st.session_state['mc_simulator'] = simulator
            st.session_state['mc_results'] = results
            st.session_state['mc_params'] = {
                'num_sims': num_simulations,
                'use_ml': use_ml_bool,
                'uncertainty': uncertainty
            }
            
            st.success(f"✅ {num_simulations:,} simulaciones completadas!")
    
    # ============================================
    # MOSTRAR RESULTADOS
    # ============================================
    if 'mc_simulator' in st.session_state:
        simulator = st.session_state['mc_simulator']
        results = st.session_state['mc_results']
        params = st.session_state['mc_params']
        
        st.markdown("---")
        st.markdown("## 📊 Resultados de la Simulación")
        
        # Estadísticas principales
        stats = simulator.get_statistics()
        risk_metrics = simulator.risk_metrics()
        
        col1, col2, col3, col4, col5 = st.columns(5)
        
        with col1:
            st.metric(
                label="💰 Revenue Esperado (Media)",
                value=format_currency(stats['mean']),
                delta=f"σ = {format_currency(stats['std'])}"
            )
        
        with col2:
            st.metric(
                label="📊 Revenue Mediano",
                value=format_currency(stats['median']),
                delta="Caso más probable"
            )
        
        with col3:
            ci_lower, ci_upper = simulator.get_confidence_interval(0.95)
            st.metric(
                label="🎯 IC 95%",
                value=format_currency(ci_upper),
                delta=f"±{format_currency((ci_upper - ci_lower)/2)}"
            )
        
        with col4:
            st.metric(
                label="⚠️ VaR 95%",
                value=format_currency(stats['var_95']),
                delta="Peor caso (5%)"
            )
        
        with col5:
            cv = risk_metrics['coefficient_of_variation']
            risk_level = "Bajo" if cv < 10 else "Medio" if cv < 20 else "Alto"
            st.metric(
                label="📈 Coef. Variación",
                value=f"{cv:.1f}%",
                delta=f"Riesgo {risk_level}"
            )
        
        # ============================================
        # VISUALIZACIONES PRINCIPALES
        # ============================================
        st.markdown("### 📈 Distribución de Probabilidad")
        
        col1, col2 = st.columns(2)
        
        with col1:
            fig_hist = plot_distribution_histogram(results)
            st.plotly_chart(fig_hist, use_container_width=True)
        
        with col2:
            fig_cdf = plot_cumulative_distribution(results)
            st.plotly_chart(fig_cdf, use_container_width=True)
        
        # ============================================
        # ANÁLISIS DE ESCENARIOS
        # ============================================
        st.markdown("---")
        st.markdown("### 🎯 Análisis de Escenarios")
        
        scenarios = simulator.scenario_analysis()
        
        # Cards de escenarios
        cols = st.columns(5)
        for idx, (_, scenario) in enumerate(scenarios.iterrows()):
            with cols[idx]:
                badge_class = (
                    "badge-pessimistic" if "Pesimista" in scenario['Escenario'] or "Conservador" in scenario['Escenario']
                    else "badge-optimistic" if "Optimista" in scenario['Escenario'] or "Excelente" in scenario['Escenario']
                    else "badge-base"
                )
                
                st.markdown(f"""
                <div class="scenario-badge {badge_class}">
                    {scenario['Escenario']}
                </div>
                <div style="margin-top: 0.5rem;">
                    <strong style="font-size: 1.5rem; color: #1e3a8a;">
                        {format_currency(scenario['Revenue_Esperado'])}
                    </strong>
                </div>
                <div style="color: #64748b; font-size: 0.9rem;">
                    {scenario['Dif_vs_Base_Pct']:+.1f}% vs Base
                </div>
                """, unsafe_allow_html=True)
        
        # Tabla detallada
        with st.expander("📋 Ver Tabla Detallada de Escenarios", expanded=False):
            scenarios_display = scenarios.copy()
            scenarios_display['Revenue_Esperado'] = scenarios_display['Revenue_Esperado'].apply(format_currency)
            scenarios_display['Dif_vs_Base'] = scenarios_display['Dif_vs_Base'].apply(format_currency)
            scenarios_display['Dif_vs_Base_Pct'] = scenarios_display['Dif_vs_Base_Pct'].apply(lambda x: f"{x:+.1f}%")
            st.dataframe(scenarios_display[['Escenario', 'Revenue_Esperado', 'Dif_vs_Base', 'Dif_vs_Base_Pct', 'Descripción']], 
                        use_container_width=True, hide_index=True)
        
        # ============================================
        # EVENTOS EXTREMOS
        # ============================================
        st.markdown("---")
        st.markdown("### ⚡ Análisis de Eventos Extremos")
        
        extreme_analysis = simulator.extreme_events_analysis()
        
        fig_extreme = plot_extreme_events(extreme_analysis, results)
        st.plotly_chart(fig_extreme, use_container_width=True)
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown(f"""
            <div class="extreme-event-card" style="border-left-color: #dc2626;">
                <h4>🔴 Evento Catastrófico</h4>
                <div style="font-size: 1.8rem; font-weight: 700; color: #dc2626; margin: 0.5rem 0;">
                    {extreme_analysis['prob_catastrophic']*100:.2f}%
                </div>
                <p>Probabilidad de revenue < {format_currency(extreme_analysis['catastrophic_threshold'])}</p>
                <p style="font-size: 0.85rem; color: #64748b;">3 desviaciones estándar por debajo de la media</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"""
            <div class="extreme-event-card" style="border-left-color: #f59e0b;">
                <h4>🟡 Evento Extremo Negativo</h4>
                <div style="font-size: 1.8rem; font-weight: 700; color: #f59e0b; margin: 0.5rem 0;">
                    {extreme_analysis['prob_extreme_low']*100:.2f}%
                </div>
                <p>Probabilidad de revenue < {format_currency(extreme_analysis['extreme_low_threshold'])}</p>
                <p style="font-size: 0.85rem; color: #64748b;">2 desviaciones estándar por debajo de la media</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            st.markdown(f"""
            <div class="extreme-event-card" style="border-left-color: #10b981;">
                <h4>🟢 Evento Excepcional</h4>
                <div style="font-size: 1.8rem; font-weight: 700; color: #10b981; margin: 0.5rem 0;">
                    {extreme_analysis['prob_exceptional']*100:.2f}%
                </div>
                <p>Probabilidad de revenue > {format_currency(extreme_analysis['exceptional_threshold'])}</p>
                <p style="font-size: 0.85rem; color: #64748b;">3 desviaciones estándar por encima de la media</p>
            </div>
            """, unsafe_allow_html=True)
        
        # ============================================
        # ANÁLISIS DE SENSIBILIDAD
        # ============================================
        st.markdown("---")
        st.markdown("### 🔍 Análisis de Sensibilidad")
        
        st.markdown("""
        Evalúa cómo cambios en variables clave afectan el revenue esperado.
        """)
        
        col1, col2 = st.columns([1, 3])
        
        with col1:
            variable = st.selectbox(
                "Variable a Analizar",
                ["Monto_Original", "Prob_ANN", "Probabilidad_Manual"]
            )
            
            variation_range = st.slider(
                "Rango de Variación (%)",
                min_value=-50,
                max_value=50,
                value=(-20, 20),
                step=5
            )
        
        if st.button("Ejecutar Análisis de Sensibilidad", use_container_width=True):
            with st.spinner(f'Analizando sensibilidad de {variable}...'):
                # Crear rango de factores
                min_factor = 1 + (variation_range[0] / 100)
                max_factor = 1 + (variation_range[1] / 100)
                factors = np.linspace(min_factor, max_factor, 9)
                
                # Ejecutar análisis
                sensitivity_df = simulator.sensitivity_analysis(variable, factors.tolist())
                
                st.session_state['sensitivity_df'] = sensitivity_df
                st.session_state['sensitivity_variable'] = variable
        
        if 'sensitivity_df' in st.session_state:
            sensitivity_df = st.session_state['sensitivity_df']
            sensitivity_variable = st.session_state['sensitivity_variable']
            
            with col2:
                fig_sensitivity = plot_sensitivity(sensitivity_df, sensitivity_variable)
                st.plotly_chart(fig_sensitivity, use_container_width=True)
            
            # Tabla de sensibilidad
            with st.expander("📊 Ver Tabla de Análisis de Sensibilidad", expanded=False):
                sens_display = sensitivity_df.copy()
                sens_display['Revenue_Mean'] = sens_display['Revenue_Mean'].apply(format_currency)
                sens_display['Revenue_Std'] = sens_display['Revenue_Std'].apply(format_currency)
                sens_display['Revenue_P10'] = sens_display['Revenue_P10'].apply(format_currency)
                sens_display['Revenue_P90'] = sens_display['Revenue_P90'].apply(format_currency)
                st.dataframe(sens_display, use_container_width=True, hide_index=True)
        
        # ============================================
        # MÉTRICAS DE RIESGO AVANZADAS
        # ============================================
        st.markdown("---")
        st.markdown("### 📊 Métricas de Riesgo Avanzadas")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.info(f"""
            **📉 Value at Risk (VaR):**
            - VaR 95%: **{format_currency(stats['var_95'])}**
            - VaR 99%: **{format_currency(stats['var_99'])}**
            
            *En el peor 5% de los casos, el revenue no superará {format_currency(stats['var_95'])}*
            
            **💀 Expected Shortfall (CVaR 95%):**
            - **{format_currency(risk_metrics['expected_shortfall_95'])}**
            
            *Pérdida esperada promedio en el peor 5% de escenarios*
            """)
        
        with col2:
            sharpe = risk_metrics['sharpe_ratio']
            sharpe_quality = "Excelente" if sharpe > 2 else "Bueno" if sharpe > 1 else "Moderado" if sharpe > 0.5 else "Bajo"
            
            st.success(f"""
            **📊 Sharpe Ratio:**
            - **{sharpe:.2f}** ({sharpe_quality})
            
            *Ratio de retorno ajustado por riesgo*
            
            **⚠️ Probabilidades de Eventos Negativos:**
            - Revenue < Media: **{risk_metrics['probability_below_median']*100:.1f}%**
            - Caída > 10%: **{risk_metrics['probability_loss_10pct']*100:.1f}%**
            
            **📈 Volatilidad:**
            - Coef. Variación: **{cv:.1f}%**
            """)
    
    else:
        st.info("👆 Configure los parámetros y haga clic en 'Ejecutar Simulación Monte Carlo' para comenzar.")
    
    # ============================================
    # INFORMACIÓN Y RECOMENDACIONES
    # ============================================
    st.markdown("---")
    st.markdown("### 💡 Interpretación y Recomendaciones")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        **📖 Cómo interpretar los resultados:**
        
        - **Media vs Mediana**: Si difieren significativamente, la distribución es asimétrica
        - **VaR 95%**: El "peor caso razonable" que ocurre 1 de cada 20 veces
        - **Coef. Variación < 10%**: Riesgo bajo y predecible
        - **Eventos Extremos < 2%**: Dentro de lo esperado estadísticamente
        """)
    
    with col2:
        st.markdown("""
        **✅ Mejores Prácticas:**
        
        - Ejecutar simulaciones con 10,000+ iteraciones para mayor precisión
        - Ajustar el factor de incertidumbre basándose en datos históricos
        - Usar análisis de sensibilidad para identificar variables críticas
        - Considerar múltiples escenarios en la planificación estratégica
        """)

if __name__ == "__main__":
    main()
