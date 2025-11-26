# Manual de Módulos - TelcoB2B Analytics Dashboard

**Fecha:** 25 de Noviembre, 2025  
**Versión:** 1.0.0  
**Autor:** Equipo Data Science TelcoB2B

---

## 1. Introducción

El **TelcoB2B Analytics Dashboard** es una plataforma avanzada de inteligencia de negocios y machine learning diseñada para optimizar el ciclo de ventas B2B. Esta herramienta integra modelos predictivos, analítica prescriptiva y simulaciones estocásticas para maximizar el retorno de inversión (ROI) y mejorar la toma de decisiones estratégicas.

Este documento detalla la funcionalidad y propósito de cada módulo que compone el tablero.

---

## 2. Estructura del Tablero

La aplicación está dividida en una página principal y 8 módulos especializados accesibles a través de la barra lateral de navegación.

### 🏠 Página Principal (Home)
**Archivo:** `app.py`

La página de aterrizaje ofrece una visión holística del estado del proyecto y el impacto de la inteligencia artificial.

*   **KPIs Principales:** Muestra métricas críticas como el Pipeline Total, Win Rate del modelo ML vs Manual, Revenue Esperado y número de Oportunidades.
*   **ROI Highlight:** Destaca el retorno de inversión proyectado (e.g., 1,025x).
*   **Resumen de Métodos:** Tarjetas informativas sobre los modelos utilizados (ANN, XGBoost, Random Forest, K-Means).
*   **Comparativa Baseline vs ML:** Gráfico de barras que contrasta el rendimiento actual vs el optimizado por IA.

---

## 3. Descripción de Módulos

### 📊 Módulo 1: Executive Dashboard
**Archivo:** `pages/1_📊_Executive_Dashboard.py`

Diseñado para la alta gerencia, este módulo presenta un resumen ejecutivo de los indicadores más relevantes.

*   **Funcionalidad:**
    *   Visualización de KPIs financieros macro.
    *   **Distribución del Pipeline:** Gráficos de pastel y barras interactivos que desglosan el pipeline por Región y Categoría de producto.
    *   **Propósito:** Permitir una evaluación rápida de la salud del negocio y la distribución geográfica/categórica de las oportunidades.

### 🤖 Módulo 2: ML Predictivo
**Archivo:** `pages/2_🤖_ML_Predictivo.py`

Centro de exploración de los modelos de Machine Learning implementados.

*   **Pestañas:**
    1.  **Probabilidad de Cierre (ANN):** Histograma de las probabilidades predichas por la Red Neuronal. Ayuda a entender la confianza del modelo en el pipeline.
    2.  **Predicción de Monto (XGBoost):** Gráfico de dispersión comparando el Monto Original vs el Predicho, útil para identificar oportunidades sub o sobrevaloradas.
    3.  **Segmentación (K-Means):** Visualización 3D de los clusters de clientes, permitiendo identificar patrones de comportamiento.

### 🔮 Módulo 3: Analítica Prescriptiva
**Archivo:** `pages/3_🔮_Analitica_Prescriptiva.py`

Enfocado en la toma de decisiones basada en datos (Data-Driven Decision Making).

*   **Funcionalidad:**
    *   **Asignación Óptima:** Muestra el resumen del plan de asignación de recursos generado por el algoritmo de optimización lineal.
    *   **Carga de Trabajo:** Gráfico de barras con la distribución de oportunidades por comercial según el plan óptimo.
    *   **Propósito:** Traducir las predicciones en acciones concretas de asignación de recursos.

### 📈 Módulo 4: Resultados de Negocio
**Archivo:** `pages/4_📈_Resultados_Negocio.py`

Módulo financiero que justifica la inversión en el proyecto de analítica.

*   **Funcionalidad:**
    *   **Métricas de Impacto:** Inversión Total, Valor Generado y Payback Period.
    *   **Waterfall Chart:** Gráfico de cascada que ilustra cómo el ML incrementa el revenue base hasta llegar al revenue total proyectado.
    *   **Propósito:** Demostrar el valor tangible y el retorno financiero de la implementación de IA.

### 🎯 Módulo 5: Recomendaciones
**Archivo:** `pages/5_🎯_Recomendaciones.py`

Provee guías estratégicas y análisis de riesgo para la operación.

*   **Funcionalidad:**
    *   **Análisis Monte Carlo (Integrado):** Ejecución simplificada de simulaciones para evaluar riesgos.
    *   **Roadmap de Implementación:** Acciones sugeridas a corto, mediano y largo plazo.
    *   **Estrategias por Cluster:** Recomendaciones tácticas específicas para cada segmento de clientes (e.g., "Nurturing" para alto valor/baja probabilidad).

### 🧠 Módulo 6: ANN Pipeline
**Archivo:** `pages/6_🧠_ANN_Pipeline.py`

Módulo técnico que transparenta el funcionamiento de la "Caja Negra" de la Red Neuronal.

*   **Funcionalidad:**
    *   **Diagrama de Pipeline:** Visualización del flujo de datos desde crudos hasta predicción.
    *   **Arquitectura de Red:** Visualización interactiva de las capas neuronales (Input, Hidden, Output).
    *   **Métricas de Entrenamiento:** Curvas de Loss y Accuracy para validar la robustez del modelo.
    *   **Feature Importance:** Gráfico que muestra qué variables influyen más en la predicción.

### ⚖️ Módulo 7: Optimización Lineal
**Archivo:** `pages/7_⚖️_Optimizacion_Lineal.py`

Herramienta interactiva para ejecutar y ajustar el modelo de asignación de recursos.

*   **Funcionalidad:**
    *   **Configuración:** Sliders para definir restricciones (carga máxima/mínima por comercial).
    *   **Ejecución:** Botón para correr el algoritmo de optimización en tiempo real.
    *   **Resultados:** Comparativa de "Antes vs Después", métricas de mejora de revenue y balance de carga.
    *   **Exportación:** Opción para descargar el plan de asignación óptimo en CSV.

### 🎲 Módulo 8: Simulación Monte Carlo
**Archivo:** `pages/8_🎲_Simulacion_Monte_Carlo.py`

Herramienta avanzada para el análisis estocástico de riesgos y escenarios.

*   **Funcionalidad:**
    *   **Configuración Avanzada:** Selección de número de simulaciones, tipo de predicción (ML vs Manual) y factor de incertidumbre.
    *   **Análisis de Distribución:** Histogramas y curvas de probabilidad acumulada (CDF) del revenue esperado.
    *   **Métricas de Riesgo:** VaR (Value at Risk), CVaR (Expected Shortfall) y Coeficiente de Variación.
    *   **Eventos Extremos:** Análisis de colas (Tail Events) para cuantificar la probabilidad de escenarios catastróficos o excepcionales.
    *   **Análisis de Sensibilidad:** Herramienta para evaluar cómo variaciones en inputs clave afectan el resultado final.

---

## 4. Requerimientos Técnicos

*   **Lenguaje:** Python 3.8+
*   **Framework Web:** Streamlit
*   **Visualización:** Plotly Interactive
*   **Procesamiento de Datos:** Pandas, NumPy
*   **Modelado:** Scikit-learn, TensorFlow/Keras (para ANN), XGBoost

---

**Nota:** Para generar una versión PDF de este documento, puede utilizar la función "Imprimir" de su navegador o editor de texto y seleccionar "Guardar como PDF".
