# Guía Rápida: Análisis Monte Carlo

## 🎯 ¿Qué es el Análisis Monte Carlo?

El análisis Monte Carlo es una técnica de simulación estocástica que permite evaluar el riesgo y la incertidumbre asociada con las predicciones de revenue. En lugar de dar una sola predicción, ejecuta miles de escenarios posibles para mostrar la distribución completa de resultados potenciales.

## 🚀 Cómo Usar la Funcionalidad

### Paso 1: Acceder a la Página
1. Abrir la aplicación TelcoB2B Analytics
2. En el menú lateral, hacer clic en **🎯 Recomendaciones**
3. Desplazarse hasta la sección "🎲 Análisis Monte Carlo de Riesgo"

### Paso 2: Configurar Parámetros
- **Número de Simulaciones**: Seleccionar entre 1,000, 5,000, 10,000 o 50,000
  - Más simulaciones = más precisión pero más tiempo de procesamiento
  - Recomendado: 10,000 para balance óptimo
  
- **Nivel de Confianza**: Ajustar entre 90% y 99%
  - 95% es el estándar de la industria
  - 99% para análisis más conservador

### Paso 3: Ejecutar Simulación
1. Hacer clic en el botón **🚀 Ejecutar Simulación Monte Carlo**
2. Esperar mientras se procesan las simulaciones (5-30 segundos según configuración)
3. Ver mensaje de confirmación "✅ Simulación completada exitosamente!"

## 📊 Interpretar Resultados

### KPIs Principales

1. **💰 Revenue Esperado (ML)**
   - Promedio de todas las simulaciones con predicciones ML
   - Delta muestra mejora vs estimaciones manuales
   - **Ejemplo**: $30.5B COP (+8.2% vs Manual)

2. **📊 Intervalo de Confianza**
   - Rango donde caerá el revenue con X% de probabilidad
   - **Ejemplo**: $28.3B - $32.8B (95% confianza)
   - Más estrecho = mayor certeza

3. **⚠️ VaR 95% (Value at Risk)**
   - Peor caso en el 95% de los escenarios
   - Útil para planificación conservadora
   - **Ejemplo**: $26.1B COP (-14.4% vs promedio)

4. **📈 Coeficiente de Variación**
   - Mide la volatilidad relativa
   - **<10%**: Riesgo Bajo
   - **10-20%**: Riesgo Medio
   - **>20%**: Riesgo Alto

### Gráficos Clave

#### 1. Distribución de Probabilidad
- **Histograma superpuesto** mostrando ML (azul) vs Manual (gris)
- Más concentrada = menor riesgo
- Líneas verticales marcan las medias
- **Uso**: Comparar precisión entre métodos

#### 2. Análisis de Percentiles
- **Línea de percentiles** desde P5 hasta P95
- Zona sombreada = intervalo de confianza 90%
- **Uso**: Ver distribución completa de resultados

#### 3. Distribución de Riesgo
- **Box plot** mostrando mediana, cuartiles y outliers
- Caja = 50% central de los resultados
- Bigotes = rango extendido
- **Uso**: Identificar asimetría y valores extremos

#### 4. Escenarios de Revenue
- **5 escenarios** desde Pesimista hasta Muy Optimista
- Comparación ML vs Manual lado a lado
- **Uso**: Planificación de diferentes casos

#### 5. Probabilidad de Alcanzar Objetivos
- **4 niveles de objetivos**: Conservador, Base, Optimista, Stretch
- Altura de barra = probabilidad de éxito
- **Uso**: Establecer metas realistas

### Métricas Avanzadas de Riesgo

1. **📊 Desviación Estándar**
   - Volatilidad absoluta del revenue
   - Mayor valor = mayor riesgo

2. **🎯 Expected Shortfall (CVaR 95%)**
   - Pérdida esperada si caemos en el peor 5%
   - Más conservador que VaR

3. **⚠️ Probabilidad de Caída >10%**
   - Riesgo de pérdida significativa
   - **<10%**: Bajo riesgo (verde)
   - **10-30%**: Riesgo medio (amarillo)
   - **>30%**: Alto riesgo (rojo)

## 💡 Casos de Uso

### Caso 1: Planificación de Presupuesto
**Objetivo**: Establecer targets de revenue conservadores

1. Ejecutar simulación con 10,000 iteraciones
2. Mirar el escenario **"Conservador (P25)"**
3. Usar ese valor como target de presupuesto
4. **Beneficio**: 75% de probabilidad de cumplir o superar

### Caso 2: Evaluación de Riesgo
**Objetivo**: Cuantificar el riesgo del pipeline actual

1. Ejecutar simulación
2. Revisar **Coeficiente de Variación**
3. Verificar **VaR 95%** y **Expected Shortfall**
4. Si CV >20%, identificar oportunidades de alto riesgo
5. **Acción**: Implementar estrategias de mitigación

### Caso 3: Establecimiento de Metas
**Objetivo**: Definir objetivos realistas para el equipo

1. Ejecutar simulación
2. Ver gráfico **"Probabilidad de Alcanzar Objetivos"**
3. Meta Base (50% prob) = objetivo conservador
4. Meta Optimista (33% prob) = objetivo stretch
5. **Comunicar**: Probabilidades claras al equipo

### Caso 4: Comparación de Métodos
**Objetivo**: Validar mejora de ML vs Manual

1. Ejecutar simulación (compara ambos automáticamente)
2. Ver **mejora porcentual** en KPI principal
3. Comparar **distribuciones** en histograma
4. Verificar que ML tiene menor CV (menos riesgo)
5. **Decisión**: Justificar inversión en ML

## 🔄 Frecuencia Recomendada

| Análisis | Frecuencia | Propósito |
|----------|-----------|-----------|
| **Completo** | Mensual | Planificación y revisión estratégica |
| **Rápido** | Semanal | Monitoreo de cambios en riesgo |
| **Ad-hoc** | Según necesidad | Evaluación de nuevas oportunidades |

## ⚡ Tips y Mejores Prácticas

1. **Ejecutar al inicio de mes**: Para informar planificación mensual
2. **Comparar tendencias**: Guardar screenshots para ver evolución
3. **Combinar con otros análisis**: Usar junto con optimización de asignación
4. **Documentar decisiones**: Registrar qué escenario se usa para qué propósito
5. **Comunicar incertidumbre**: Usar intervalos, no solo promedios
6. **Validar supuestos**: Revisar si distribuciones reflejan realidad del negocio

## 🚨 Limitaciones y Supuestos

### Supuestos del Modelo
- ✓ Independencia entre oportunidades (pueden estar correlacionadas en realidad)
- ✓ Distribución Beta para probabilidades (concentrada en valor base)
- ✓ Distribución Normal para montos (10% de variabilidad)
- ✓ No hay efectos estacionales

### Cuando NO Usar
- ❌ Con datos históricos insuficientes (<50 oportunidades)
- ❌ Cuando las probabilidades ML no están calibradas
- ❌ Para proyecciones >12 meses (incertidumbre muy alta)

## 📞 Soporte

Para preguntas o problemas con el análisis Monte Carlo:
- 📧 Email: analytics@telcob2b.com
- 📚 Documentación completa: `docs/MONTE_CARLO_ANALYSIS.md`
- 💻 Issues técnicos: Contactar a equipo de Data Science

---

**Última actualización**: Noviembre 2025  
**Versión**: 1.0.0
