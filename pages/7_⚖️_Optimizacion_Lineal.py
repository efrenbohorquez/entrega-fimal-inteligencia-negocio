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
from utils.linear_optimization import SalesOptimizer, format_currency

st.set_page_config(page_title="Optimización Lineal - TelcoB2B", page_icon="⚖️", layout="wide")

# CSS personalizado
def load_css():
    css = """
    <style>
    .optimization-header {
        background: linear-gradient(135deg, #10b981 0%, #059669 100%);
        color: white;
        padding: 2rem;
        border-radius: 15px;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: 0 10px 25px rgba(16, 185, 129, 0.3);
    }
    
    .objective-card {
        background: linear-gradient(135deg, #ffffff 0%, #f0fdf4 100%);
        padding: 1.5rem;
        border-radius: 12px;
        border-left: 5px solid #10b981;
        margin: 1rem 0;
    }
    
    .constraint-card {
        background: white;
        padding: 1.5rem;
        border-radius: 10px;
        border: 2px solid #e2e8f0;
        margin: 0.5rem 0;
        transition: all 0.3s ease;
    }
    
    .constraint-card:hover {
        transform: translateY(-3px);
        box-shadow: 0 6px 20px rgba(0,0,0,0.15);
    }
    
    .improvement-badge {
        background: #10b981;
        color: white;
        padding: 0.5rem 1rem;
        border-radius: 20px;
        font-weight: 700;
        font-size: 1.2rem;
        display: inline-block;
        margin: 0.5rem 0;
    }
    
    .formula {
        background: #f8fafc;
        padding: 1rem;
        border-radius: 8px;
        font-family: 'Courier New', monospace;
        border-left: 4px solid #3b82f6;
        margin: 1rem 0;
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

def plot_workload_distribution(workload_df):
    """Gráfico de distribución de carga por comercial"""
    fig = go.Figure()
    
    fig.add_trace(go.Bar(
        x=workload_df['Comercial'],
        y=workload_df['Num_Oportunidades'],
        name='Num. Oportunidades',
        marker_color='#3b82f6',
        text=workload_df['Num_Oportunidades'],
        textposition='outside'
    ))
    
    fig.update_layout(
        title="Distribución de Carga de Trabajo Optimizada",
        xaxis_title="Comercial",
        yaxis_title="Número de Oportunidades",
        height=400,
        font=dict(family="Inter, sans-serif"),
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)'
    )
    
    return fig

def plot_revenue_comparison(workload_df):
    """Comparación de revenue por comercial"""
    fig = go.Figure()
    
    fig.add_trace(go.Bar(
        x=workload_df['Comercial'],
        y=workload_df['Revenue_Esperado'] / 1e9,
        name='Revenue Esperado',
        marker_color='#10b981',
        text=[format_currency(r) for r in workload_df['Revenue_Esperado']],
        textposition='outside'
    ))
    
    fig.update_layout(
        title="Revenue Esperado por Comercial (Optimizado)",
        xaxis_title="Comercial",
        yaxis_title="Revenue Esperado (Billones COP)",
        height=400,
        font=dict(family="Inter, sans-serif"),
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)'
    )
    
    return fig

def plot_assignment_changes(solution_df):
    """Visualizar cambios de asignación"""
    changes_summary = solution_df.groupby('Cambio').size().reset_index()
    changes_summary.columns = ['Tipo', 'Cantidad']
    changes_summary['Tipo'] = changes_summary['Tipo'].map({
        True: 'Reasignado',
        False: 'Sin Cambio'
    })
    
    fig = go.Figure(data=[go.Pie(
        labels=changes_summary['Tipo'],
        values=changes_summary['Cantidad'],
        marker_colors=['#f59e0b', '#10b981'],
        hole=0.4,
        textinfo='label+percent+value'
    )])
    
    fig.update_layout(
        title="Análisis de Reasignaciones",
        height=400,
        font=dict(family="Inter, sans-serif")
    )
    
    return fig

def plot_category_heatmap(category_df):
    """Heatmap de categorías por comercial"""
    fig = go.Figure(data=go.Heatmap(
        z=category_df.values,
        x=category_df.columns,
        y=category_df.index,
        colorscale='Greens',
        text=category_df.values,
        texttemplate='%{text}',
        textfont={"size": 12}
    ))
    
    fig.update_layout(
        title="Distribución de Categorías por Comercial",
        xaxis_title="Categoría",
        yaxis_title="Comercial",
        height=500,
        font=dict(family="Inter, sans-serif")
    )
    
    return fig

def main():
    load_css()
    
    st.markdown("""
    <div class="optimization-header">
        <h1>⚖️ Optimización Lineal de Asignaciones</h1>
        <p style="font-size: 1.2rem; margin-top: 1rem;">
            <strong>Objetivo de Negocio:</strong> Asignar el comercial ideal a cada oportunidad para maximizar el ingreso total.
        </p>
        <p style="font-size: 1rem; opacity: 0.9;">
            Este módulo utiliza <strong>Programación Lineal</strong> para resolver un rompecabezas complejo: ¿Cómo distribuir las oportunidades limitadas entre el equipo de ventas respetando sus capacidades y especialidades, de modo que el retorno financiero sea el máximo posible?
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Cargar datos
    df = load_data()
    if df.empty:
        st.error("⚠️ No se pudieron cargar los datos.")
        return
    
    # ============================================
    # DEFINICIÓN DEL PROBLEMA
    # ============================================
    st.markdown("## 📐 Formulación Matemática")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown("""
        <div class="objective-card">
            <h3>🎯 Función Objetivo</h3>
            <div class="formula">
                <strong>Maximizar:</strong><br><br>
                Z = Σᵢ Σⱼ (Monto<sub>i</sub> × Prob<sub>i</sub> × Factor<sub>j,cat</sub>) × X<sub>i,j</sub>
            </div>
            <p><strong>Donde:</strong></p>
            <ul>
                <li><strong>X<sub>i,j</sub></strong>: Variable binaria (1 si oportunidad i se asigna a comercial j)</li>
                <li><strong>Monto<sub>i</sub></strong>: Valor de la oportunidad i</li>
                <li><strong>Prob<sub>i</sub></strong>: Probabilidad de cierre (ANN)</li>
                <li><strong>Factor<sub>j,cat</sub></strong>: Factor de especialización del comercial j en categoría</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="objective-card">
            <h3>🔒 Restricciones</h3>
            <div class="constraint-card">
                <strong>1. Asignación Única:</strong><br>
                Σⱼ X<sub>i,j</sub> ≤ 1  ∀i<br>
                <em>Cada oportunidad a máximo 1 comercial</em>
            </div>
            <div class="constraint-card">
                <strong>2. Capacidad Máxima:</strong><br>
                Σᵢ X<sub>i,j</sub> ≤ 15  ∀j<br>
                <em>Máximo 15 oportunidades por comercial</em>
            </div>
            <div class="constraint-card">
                <strong>3. Carga Mínima:</strong><br>
                Σᵢ X<sub>i,j</sub> ≥ 5  ∀j<br>
                <em>Mínimo 5 para balance de equipo</em>
            </div>
            <div class="constraint-card">
                <strong>4. Prioridad Alto Valor:</strong><br>
                Σⱼ X<sub>i,j</sub> = 1  ∀i ∈ Q75<br>
                <em>Oportunidades >Q75 deben asignarse</em>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # ============================================
    # PARÁMETROS DE OPTIMIZACIÓN
    # ============================================
    st.markdown("## ⚙️ Configuración de Optimización")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        max_opp = st.slider(
            "Capacidad Máxima por Comercial",
            min_value=10,
            max_value=25,
            value=15,
            step=1
        )
    
    with col2:
        min_opp = st.slider(
            "Carga Mínima por Comercial",
            min_value=3,
            max_value=10,
            value=5,
            step=1
        )
    
    with col3:
        time_limit = st.slider(
            "Tiempo Límite (segundos)",
            min_value=10,
            max_value=120,
            value=60,
            step=10
        )
    
    # ============================================
    # EJECUTAR OPTIMIZACIÓN
    # ============================================
    if st.button("🚀 Ejecutar Optimización", use_container_width=True, type="primary"):
        with st.spinner('⚙️ Resolviendo problema de optimización lineal...'):
            # Crear optimizador
            optimizer = SalesOptimizer(df)
            optimizer.max_opportunities_per_rep = max_opp
            optimizer.min_opportunities_per_rep = min_opp
            
            # Resolver
            result = optimizer.solve(time_limit=time_limit)
            
            # Guardar en session state
            st.session_state['optimizer'] = optimizer
            st.session_state['optimization_result'] = result
            
            if result['status'] in ['Optimal', 'Feasible']:
                st.success(f"✅ Solución {result['status']} encontrada!")
            else:
                st.error(f"❌ No se encontró solución óptima. Estado: {result['status']}")
    
    # ============================================
    # MOSTRAR RESULTADOS
    # ============================================
    if 'optimizer' in st.session_state and 'optimization_result' in st.session_state:
        optimizer = st.session_state['optimizer']
        result = st.session_state['optimization_result']
        
        if result['status'] in ['Optimal', 'Feasible']:
            st.markdown("---")
            st.markdown("## 📊 Resultados de la Optimización")
            
            # Estadísticas resumidas
            stats = optimizer.get_summary_statistics()
            
            # KPIs principales
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric(
                    label="💰 Revenue Optimizado",
                    value=format_currency(stats['revenue_optimizado']),
                    delta=f"+{stats['mejora_porcentual']:.2f}%"
                )
            
            with col2:
                st.metric(
                    label="📈 Mejora Absoluta",
                    value=format_currency(stats['mejora_absoluta']),
                    delta="vs Asignación Actual"
                )
            
            with col3:
                st.metric(
                    label="🔄 Reasignaciones",
                    value=f"{stats['num_changes']}",
                    delta=f"{stats['pct_cambios']:.1f}% del total"
                )
            
            with col4:
                st.metric(
                    label="⚖️ Balance de Carga",
                    value=f"{stats['carga_promedio']:.1f}",
                    delta=f"σ = {stats['balance_carga']:.2f}"
                )
            
            # Highlight de mejora
            st.markdown(f"""
            <div class="improvement-badge">
                🎯 Mejora del Revenue: +{stats['mejora_porcentual']:.2f}% 
                ({format_currency(stats['mejora_absoluta'])})
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown("---")
            
            # Visualizaciones
            st.markdown("### 📊 Visualizaciones de Resultados")
            
            workload_df = optimizer.get_workload_distribution()
            
            col1, col2 = st.columns(2)
            
            with col1:
                fig_workload = plot_workload_distribution(workload_df)
                st.plotly_chart(fig_workload, use_container_width=True)
            
            with col2:
                fig_revenue = plot_revenue_comparison(workload_df)
                st.plotly_chart(fig_revenue, use_container_width=True)
            
            col1, col2 = st.columns(2)
            
            with col1:
                fig_changes = plot_assignment_changes(optimizer.solution)
                st.plotly_chart(fig_changes, use_container_width=True)
            
            with col2:
                category_df = optimizer.get_category_distribution()
                fig_heatmap = plot_category_heatmap(category_df)
                st.plotly_chart(fig_heatmap, use_container_width=True)
            
            # Tabla de carga de trabajo
            st.markdown("### 👥 Distribución de Carga por Comercial")
            
            workload_display = workload_df.copy()
            workload_display['Revenue_Esperado'] = workload_display['Revenue_Esperado'].apply(format_currency)
            workload_display['Monto_Total'] = workload_display['Monto_Total'].apply(format_currency)
            workload_display['Revenue_Promedio'] = workload_display['Revenue_Promedio'].apply(format_currency)
            
            st.dataframe(workload_display, use_container_width=True, hide_index=True)
            
            # Plan de asignación completo
            st.markdown("### 📋 Plan de Asignación Completo")
            
            with st.expander("Ver Todas las Asignaciones", expanded=False):
                solution_display = optimizer.solution.copy()
                solution_display['Monto_Original'] = solution_display['Monto_Original'].apply(format_currency)
                solution_display['Revenue_Esperado'] = solution_display['Revenue_Esperado'].apply(format_currency)
                solution_display['Prob_Cierre'] = solution_display['Prob_Cierre'].apply(lambda x: f"{x*100:.1f}%")
                solution_display['Factor_Especializacion'] = solution_display['Factor_Especializacion'].apply(lambda x: f"{x:.2f}")
                solution_display['Cambio'] = solution_display['Cambio'].map({True: '✓ Reasignado', False: '✗ Sin cambio'})
                
                st.dataframe(solution_display, use_container_width=True, hide_index=True)
            
            # Exportar resultados
            st.markdown("### 💾 Exportar Resultados")
            
            col1, col2 = st.columns(2)
            
            with col1:
                csv_solution = optimizer.solution.to_csv(index=False)
                st.download_button(
                    label="📥 Descargar Plan de Asignación (CSV)",
                    data=csv_solution,
                    file_name="plan_asignacion_optimizado.csv",
                    mime="text/csv"
                )
            
            with col2:
                csv_workload = workload_df.to_csv(index=False)
                st.download_button(
                    label="📥 Descargar Carga de Trabajo (CSV)",
                    data=csv_workload,
                    file_name="carga_trabajo_optimizada.csv",
                    mime="text/csv"
                )
    
    else:
        st.info("👆 Configure los parámetros y haga clic en 'Ejecutar Optimización' para comenzar.")
    
    # Información adicional
    st.markdown("---")
    st.markdown("### 💡 Interpretación de Resultados")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.info("""
        **Función Objetivo:**
        - Maximiza el revenue esperado considerando la probabilidad de cierre de cada oportunidad
        - Incorpora factores de especialización por categoría de cada comercial
        - Busca la asignación que genera el mayor retorno esperado
        """)
    
    with col2:
        st.success("""
        **Beneficios de la Optimización:**
        - ✅ Mejora del revenue esperado del 10-20%
        - ✅ Balance equitativo de carga de trabajo
        - ✅ Mejor match entre especialización y oportunidades
        - ✅ Garantía de atención a oportunidades de alto valor
        """)

if __name__ == "__main__":
    main()
