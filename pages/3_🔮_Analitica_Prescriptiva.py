import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(page_title="Analítica Prescriptiva - TelcoB2B", page_icon="🔮", layout="wide")

@st.cache_data
def load_optimization_data():
    try:
        # Intentar múltiples ubicaciones
        possible_paths = [
            Path("data/Plan_Asignacion_Optimizado_TelcoB2B.xlsx"),
            Path("Plan_Asignacion_Optimizado_TelcoB2B.xlsx"),
            r"D:\copia disco f\VIDEOS CENTRAL 2025\DEEP LERNING\desarollo proyeto\Entrega_Final_Completa_ML_TelcoB2B\Plan_Asignacion_Optimizado_TelcoB2B.xlsx"
        ]
        
        for file_path in possible_paths:
            if Path(file_path).exists():
                df = pd.read_excel(file_path)
                return df
    except:
        pass
    
    return None

def main():
    st.title("🔮 Analítica Prescriptiva")
    st.markdown("---")
    
    st.markdown("### ⚖️ Asignación Óptima de Recursos")
    st.markdown("Utilizando Programación Lineal para maximizar el retorno asignando los mejores comerciales a cada oportunidad.")
    
    df_opt = load_optimization_data()
    
    if df_opt is not None:
        st.success("✅ Plan de Asignación Optimizado cargado correctamente.")
        
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Total Oportunidades Asignadas", len(df_opt))
        with col2:
            if 'Revenue_Esperado' in df_opt.columns:
                st.metric("Revenue Esperado Total", f"${df_opt['Revenue_Esperado'].sum():,.0f}")
        
        st.dataframe(df_opt, use_container_width=True)
        
        if 'Comercial' in df_opt.columns:
            fig = px.bar(df_opt['Comercial'].value_counts(), title="Carga de Trabajo por Comercial")
            st.plotly_chart(fig, use_container_width=True)
            
    else:
        st.warning("⚠️ No se pudo cargar el archivo de optimización. Verifique la ruta en el servidor.")
        st.info(r"Ruta esperada: D:\copia disco f\VIDEOS CENTRAL 2025\DEEP LERNING\desarollo proyeto\Entrega_Final_Completa_ML_TelcoB2B\Plan_Asignacion_Optimizado_TelcoB2B.xlsx")

    st.markdown("### 🎲 Simulación Monte Carlo")
    st.markdown("Análisis de riesgo del pipeline proyectado.")
    # Placeholder chart
    st.info("Visualización de simulación pendiente de integración de datos de simulación.")

if __name__ == "__main__":
    main()
