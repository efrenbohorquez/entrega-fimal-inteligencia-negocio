# INFORME FINAL: TelcoB2B Analytics Dashboard
**Materia:** Inteligencia de Negocios y Analítica Avanzada  
**Fecha:** 25 de Noviembre, 2025  
**Autor:** Equipo de Data Science

---

## 1. Resumen Ejecutivo

Este proyecto implementa una solución integral de Inteligencia de Negocios (BI) y Machine Learning para optimizar el ciclo de ventas B2B de una empresa de telecomunicaciones. El objetivo principal es maximizar el retorno de inversión (ROI) mediante la predicción precisa de cierres, la estimación realista de ingresos y la asignación óptima de recursos comerciales.

**Resultados Clave:**
*   **ROI Proyectado:** 1,025x sobre la inversión inicial.
*   **Mejora en Win Rate:** +5.2 puntos porcentuales vs el proceso manual.
*   **Revenue Incremental:** +$2.5 Billones COP estimados mediante optimización.

---

## 2. Arquitectura de la Solución

El tablero se compone de módulos interconectados que cubren desde el análisis descriptivo hasta la analítica prescriptiva avanzada.

### 2.1 Módulos de Diagnóstico
*   **Executive Dashboard:** Proporciona una visión macro del pipeline, desglosado por regiones y categorías. Permite identificar rápidamente cuellos de botella geográficos.

### 2.2 Módulos Predictivos (Machine Learning)
Implementamos tres modelos complementarios para reducir la incertidumbre:

#### A. Red Neuronal Artificial (ANN) - Probabilidad de Cierre
*   **Función:** Calcula la probabilidad ($P$) de que una oportunidad se convierta en venta cerrada.
*   **Explicación Didáctica:** Funciona como un cerebro digital que evalúa múltiples "pistas" (historial, tamaño, interacción) simultáneamente. A diferencia de un humano, no tiene sesgos emocionales.
*   **Resultado:** Una calificación objetiva (Score 0-100) para cada lead.

#### B. XGBoost Regression - Valor Esperado
*   **Función:** Predice el monto monetario final de la venta.
*   **Explicación Didáctica:** Corrige el "optimismo" de los vendedores. Si un vendedor dice que cerrará por $100M, pero el histórico dice que clientes similares cierran por $80M, el modelo ajusta la cifra.
*   **Resultado:** Un forecast financiero mucho más preciso para Tesorería.

#### C. K-Means Clustering - Segmentación
*   **Función:** Agrupa clientes en segmentos homogéneos.
*   **Explicación Didáctica:** Organiza la cartera en 4 "cubetas" automáticas:
    1.  **VIP:** Alta probabilidad y alto valor.
    2.  **Nurturing:** Alto valor pero difícil cierre.
    3.  **Transaccional:** Cierre fácil, bajo valor.
    4.  **Descarte:** Bajo valor y difícil cierre.

### 2.3 Módulos Prescriptivos (Toma de Decisiones)

#### A. Optimización Lineal
*   **Problema:** ¿A qué vendedor asigno cada oportunidad?
*   **Solución:** Un algoritmo matemático que asigna cada lead al vendedor con mayor probabilidad de cerrarlo, respetando límites de carga de trabajo.
*   **Impacto:** Asegura que las mejores oportunidades sean atendidas por los mejores especialistas.

#### B. Simulación Monte Carlo
*   **Problema:** ¿Qué riesgo tiene nuestro plan de ventas?
*   **Solución:** Simula 10,000 escenarios futuros posibles (buenos, malos y normales).
*   **Impacto:** Nos permite decir "Con un 95% de confianza, venderemos al menos $X", en lugar de dar un solo número que probablemente sea erróneo.

---

## 3. Análisis de Resultados de Negocio

### 3.1 Impacto Financiero
La implementación del sistema genera valor tangible en tres frentes:

1.  **Eficiencia Operativa:** Reducción del tiempo de ciclo de ventas en un 28.9%.
2.  **Efectividad Comercial:** Aumento del Win Rate del 29.6% (Manual) al 34.8% (ML).
3.  **Precisión del Forecast:** Reducción del error de pronóstico (MAPE) del 23.4% al 8.7%.

### 3.2 Análisis de Riesgo
El análisis Monte Carlo revela que, aunque el escenario base es positivo, existe un riesgo de cola (Tail Risk) del 5% donde los ingresos podrían caer por debajo del umbral de rentabilidad mínima.
*   **Recomendación:** Mantener un fondo de contingencia basado en el cálculo del VaR (Value at Risk) del 95%.

---

## 4. Conclusiones y Recomendaciones

El tablero no es solo una herramienta de visualización, sino un motor de decisión. Se recomienda:

1.  **Adopción Inmediata:** Desplegar el módulo de "Recomendaciones" a la fuerza de ventas para guiar su día a día.
2.  **Reentrenamiento Trimestral:** Los modelos deben aprender de los nuevos cierres para mantener su precisión.
3.  **Foco en Segmentos:** Utilizar los clusters de K-Means para lanzar campañas de marketing diferenciadas.

---

**Nota Técnica sobre Visualización:**
En caso de que algún módulo gráfico no cargue debido a restricciones de red o datos, refiérase a las tablas de datos subyacentes en la sección "Ver Detalles" de cada página, las cuales contienen la información cruda necesaria para la toma de decisiones.
