# Análisis Monte Carlo - TelcoB2B Analytics

## Descripción

La sección de Análisis Monte Carlo implementa simulaciones estocásticas para evaluar el riesgo y la incertidumbre asociada con las predicciones de revenue del pipeline comercial.

## Características

### 🎲 Simulaciones Monte Carlo
- **10,000 simulaciones** (configurable: 1K, 5K, 10K, 50K)
- Distribución Beta para probabilidades (mantiene valores entre 0-1)
- Distribución Normal para montos (con truncamiento en 0)
- Comparación ML vs Manual en tiempo real

### 📊 Visualizaciones Interactivas
1. **Distribución de Probabilidad**: Histograma comparativo ML vs Manual
2. **Análisis de Percentiles**: Línea de tiempo de percentiles clave
3. **Distribución de Riesgo**: Box plot con media y desviación estándar
4. **Comparación de Escenarios**: Barras agrupadas por escenario
5. **Probabilidad de Objetivos**: Gráfico de probabilidad de alcanzar diferentes metas

### 📈 Escenarios Implementados
- **Pesimista (P10)**: Peor 10% de los casos
- **Conservador (P25)**: Primer cuartil
- **Base (P50)**: Mediana
- **Optimista (P75)**: Tercer cuartil
- **Muy Optimista (P90)**: Mejor 10% de los casos

### ⚠️ Métricas de Riesgo
- **VaR (Value at Risk)**: P5 y P1
- **Coeficiente de Variación**: Dispersión relativa
- **Expected Shortfall (CVaR)**: Pérdida esperada en peor 5%
- **Sharpe Ratio**: Ratio de retorno/riesgo
- **Probabilidad de Caída >10%**: Riesgo de pérdida significativa

## Uso

1. Navegar a la página "🎯 Recomendaciones"
2. Configurar parámetros:
   - Número de simulaciones
   - Nivel de confianza (90%-99%)
3. Hacer clic en "🚀 Ejecutar Simulación Monte Carlo"
4. Explorar:
   - KPIs principales
   - Distribuciones de probabilidad
   - Análisis de escenarios
   - Métricas avanzadas de riesgo
   - Probabilidad de alcanzar objetivos

## Implementación Técnica

### Archivos Modificados/Creados
- `utils/monte_carlo.py`: Clase MonteCarloSimulator con toda la lógica
- `pages/5_🎯_Recomendaciones.py`: Interfaz completa de usuario
- `requirements.txt`: Agregado scipy>=1.11.0

### Clase Principal: MonteCarloSimulator

```python
# Ejemplo de uso básico
from utils.monte_carlo import MonteCarloSimulator

simulator = MonteCarloSimulator(df, num_simulations=10000)
simulator.simulate_revenue(use_ml_predictions=True)
stats = simulator.get_statistics()
scenarios = simulator.scenario_analysis()
risk = simulator.risk_metrics()
```

### Métodos Disponibles
- `simulate_revenue()`: Ejecuta las simulaciones
- `get_statistics()`: Retorna estadísticas descriptivas
- `get_confidence_interval()`: Calcula intervalo de confianza
- `get_probability_threshold()`: Probabilidad de superar umbral
- `scenario_analysis()`: Análisis de escenarios
- `risk_metrics()`: Métricas avanzadas de riesgo
- `opportunity_level_analysis()`: Análisis individual (hasta 1000 sims/oportunidad)

## Supuestos del Modelo

1. **Probabilidades**: Distribución Beta con α y β derivados de la probabilidad base
   - α = prob_base × 20 + 1
   - β = (1 - prob_base) × 20 + 1
   - Esto crea concentración alrededor del valor base

2. **Montos**: Distribución Normal con σ = 10% del monto base
   - Truncada en 0 (no permite valores negativos)

3. **Independencia**: Las simulaciones asumen independencia entre oportunidades
   - En realidad podría haber correlaciones

## Interpretación de Resultados

### Coeficiente de Variación (CV)
- **<10%**: Riesgo Bajo - Alta predictibilidad
- **10-20%**: Riesgo Medio - Volatilidad moderada
- **>20%**: Riesgo Alto - Alta incertidumbre

### Value at Risk (VaR 95%)
- Representa el peor caso en el 95% de los escenarios
- Útil para planificación conservadora

### Expected Shortfall (CVaR 95%)
- Pérdida esperada si caemos en el peor 5%
- Más conservador que VaR

## Recomendaciones de Uso

1. **Planificación Trimestral**: Ejecutar simulación al inicio de cada trimestre
2. **Ajuste de Objetivos**: Usar P75 o P90 para metas optimistas
3. **Presupuesto**: Usar P25 o P50 para presupuestos conservadores
4. **Gestión de Riesgo**: Monitorear VaR y CVaR mensualmente
5. **Benchmarking**: Comparar ML vs Manual regularmente

## Próximas Mejoras

- [ ] Análisis de sensibilidad a parámetros
- [ ] Correlación entre oportunidades
- [ ] Simulación por segmento/región
- [ ] Exportar resultados a Excel
- [ ] Análisis temporal (revenue por mes)
- [ ] Optimización de portfolio bajo restricciones de riesgo
