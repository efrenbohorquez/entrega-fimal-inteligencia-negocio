import streamlit as st
import plotly.graph_objects as go

st.set_page_config(page_title="Resultados de Negocio - TelcoB2B", page_icon="📈", layout="wide")

def main():
    st.title("📈 Resultados de Negocio")
    st.markdown("---")

    st.markdown("### Impacto Financiero del Proyecto")
    
    col1, col2, col3 = st.columns(3)
    col1.metric("Inversión Total", "$40M COP")
    col2.metric("Valor Generado", "$41.0B COP", delta="1025x ROI")
    col3.metric("Payback Period", "2.3 Meses")
    
    st.markdown("### 📊 Comparativa de Performance")
    
    # Waterfall chart for ROI
    fig = go.Figure(go.Waterfall(
        name = "20", orientation = "v",
        measure = ["relative", "relative", "total"],
        x = ["Revenue Base", "Incremento ML", "Revenue Total"],
        textposition = "outside",
        text = ["$28.6B", "+$2.5B", "$31.1B"],
        y = [28.6, 2.5, 31.1],
        connector = {"line":{"color":"rgb(63, 63, 63)"}},
    ))

    fig.update_layout(
            title = "Generación de Valor Incremental (Billones COP)",
            showlegend = True
    )

    st.plotly_chart(fig, use_container_width=True)

if __name__ == "__main__":
    main()
