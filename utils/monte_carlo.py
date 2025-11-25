"""
Módulo de Simulación Monte Carlo para TelcoB2B
==============================================
Simulación estocástica para análisis de escenarios de negocio y evaluación de riesgos.

Capacidades:
- Simulación de revenue del pipeline
- Análisis de distribuciones de variables clave
- Cálculo de probabilidades de eventos extremos
- Análisis de escenarios (optimista, base, pesimista)
- Métricas de riesgo (VaR, CVaR, Sharpe Ratio)
"""

import numpy as np
import pandas as pd
from typing import Dict, List, Tuple
from scipy import stats

class MonteCarloSimulator:
    def __init__(self, df: pd.DataFrame, num_simulations: int = 10000):
        """
        Inicializar simulador Monte Carlo
        
        Args:
            df: DataFrame con datos del pipeline
            num_simulations: Número de simulaciones a ejecutar
        """
        self.df = df.copy()
        self.num_simulations = num_simulations
        self.simulation_results = None
        self.scenarios = None
        
    def simulate_revenue(self, use_ml_predictions: bool = True, 
                        uncertainty_factor: float = 0.15):
        """
        Simular revenue esperado del pipeline
        
        Args:
            use_ml_predictions: Si True, usa Prob_ANN; si False, usa Probabilidad_Manual
            uncertainty_factor: Factor de incertidumbre (desviación estándar como % de la media)
        """
        prob_column = 'Prob_ANN' if use_ml_predictions else 'Probabilidad_Manual'
        
        # Inicializar array de resultados
        self.simulation_results = np.zeros(self.num_simulations)
        
        for sim in range(self.num_simulations):
            sim_revenue = 0
            
            for idx, row in self.df.iterrows():
                monto = row['Monto_Original']
                prob_base = row[prob_column]
                
                # Simular variabilidad en la probabilidad
                # Usar distribución Beta para mantener probabilidades en [0,1]
                # Parametrizar Beta para tener media=prob_base y desviación controlada
                alpha, beta = self._beta_params(prob_base, uncertainty_factor)
                prob_sim = np.random.beta(alpha, beta)
                
                # Simular cierre (éxito/fracaso)
                if np.random.random() < prob_sim:
                    # Simular variabilidad en el monto también
                    monto_sim = np.random.normal(monto, monto * 0.05)  # 5% variabilidad en monto
                    sim_revenue += max(0, monto_sim)  # Asegurar no negativo
            
            self.simulation_results[sim] = sim_revenue
        
        return self.simulation_results
    
    def _beta_params(self, mean: float, uncertainty: float) -> Tuple[float, float]:
        """
        Calcular parámetros alpha y beta para distribución Beta
        con media y desviación estándar deseadas
        """
        # Asegurar que mean esté en (0,1)
        mean = np.clip(mean, 0.01, 0.99)
        
        # Calcular varianza objetivo
        variance = (uncertainty * mean) ** 2
        
        # Calcular alpha y beta
        # mean = alpha / (alpha + beta)
        # variance = (alpha * beta) / ((alpha + beta)^2 * (alpha + beta + 1))
        
        # Simplificación: usar formulación común
        alpha = mean * ((mean * (1 - mean) / variance) - 1)
        beta = (1 - mean) * ((mean * (1 - mean) / variance) - 1)
        
        # Asegurar valores válidos
        alpha = max(0.5, alpha)
        beta = max(0.5, beta)
        
        return alpha, beta
    
    def simulate_win_rate(self, use_ml_predictions: bool = True):
        """
        Simular win rate del equipo
        """
        prob_column = 'Prob_ANN' if use_ml_predictions else 'Probabilidad_Manual'
        
        win_rates = np.zeros(self.num_simulations)
        
        for sim in range(self.num_simulations):
            wins = 0
            total = len(self.df)
            
            for idx, row in self.df.iterrows():
                prob = row[prob_column]
                if np.random.random() < prob:
                    wins += 1
            
            win_rates[sim] = wins / total
        
        return win_rates
    
    def simulate_cycle_time(self):
        """
        Simular tiempo de ciclo de cierre de oportunidades
        Basado en estado actual y probabilidades
        """
        # Tiempos base por estado (en días)
        state_durations = {
            'Prospecting': (30, 15),  # (media, std)
            'Qualification': (20, 10),
            'Proposal': (15, 7),
            'Negotiation': (10, 5),
            'Closed': (0, 0)
        }
        
        cycle_times = np.zeros(self.num_simulations)
        
        for sim in range(self.num_simulations):
            total_time = 0
            
            for idx, row in self.df.iterrows():
                estado = row['Estado']
                prob = row['Prob_ANN']
                
                if estado in state_durations:
                    mean_time, std_time = state_durations[estado]
                    # Tiempo base desde estado actual
                    time = np.random.normal(mean_time, std_time)
                    
                    # Ajustar por probabilidad (menor prob = más tiempo esperado)
                    time_factor = 1 + (1 - prob) * 0.5  # hasta 50% más tiempo si prob baja
                    time *= time_factor
                    
                    total_time += max(0, time)
            
            cycle_times[sim] = total_time / len(self.df)  # Promedio
        
        return cycle_times
    
    def get_statistics(self) -> Dict:
        """
        Calcular estadísticas descriptivas de la simulación
        """
        if self.simulation_results is None:
            return {}
        
        return {
            'mean': np.mean(self.simulation_results),
            'median': np.median(self.simulation_results),
            'std': np.std(self.simulation_results),
            'min': np.min(self.simulation_results),
            'max': np.max(self.simulation_results),
            'q25': np.percentile(self.simulation_results, 25),
            'q75': np.percentile(self.simulation_results, 75),
            'var_95': np.percentile(self.simulation_results, 5),  # Value at Risk 95%
            'var_99': np.percentile(self.simulation_results, 1),  # Value at Risk 99%
        }
    
    def get_confidence_interval(self, confidence: float = 0.95) -> Tuple[float, float]:
        """
        Calcular intervalo de confianza
        """
        if self.simulation_results is None:
            return (0, 0)
        
        alpha = 1 - confidence
        lower = np.percentile(self.simulation_results, alpha/2 * 100)
        upper = np.percentile(self.simulation_results, (1 - alpha/2) * 100)
        
        return lower, upper
    
    def scenario_analysis(self) -> pd.DataFrame:
        """
        Análisis de escenarios (pesimista, base, optimista)
        """
        if self.simulation_results is None:
            return pd.DataFrame()
        
        scenarios = [
            {
                'Escenario': 'Pesimista (P10)',
                'Percentil': 10,
                'Revenue_Esperado': np.percentile(self.simulation_results, 10),
                'Probabilidad': '10%',
                'Descripción': 'Resultado peor caso razonable'
            },
            {
                'Escenario': 'Conservador (P25)',
                'Percentil': 25,
                'Revenue_Esperado': np.percentile(self.simulation_results, 25),
                'Probabilidad': '25%',
                'Descripción': 'Escenario conservador'
            },
            {
                'Escenario': 'Base (Mediana)',
                'Percentil': 50,
                'Revenue_Esperado': np.median(self.simulation_results),
                'Probabilidad': '50%',
                'Descripción': 'Escenario más probable'
            },
            {
                'Escenario': 'Optimista (P75)',
                'Percentil': 75,
                'Revenue_Esperado': np.percentile(self.simulation_results, 75),
                'Probabilidad': '75%',
                'Descripción': 'Escenario favorable'
            },
            {
                'Escenario': 'Excelente (P90)',
                'Percentil': 90,
                'Revenue_Esperado': np.percentile(self.simulation_results, 90),
                'Probabilidad': '90%',
                'Descripción': 'Mejor caso razonable'
            }
        ]
        
        df_scenarios = pd.DataFrame(scenarios)
        
        # Calcular diferencia vs base
        base_revenue = df_scenarios[df_scenarios['Escenario'] == 'Base (Mediana)']['Revenue_Esperado'].values[0]
        df_scenarios['Dif_vs_Base'] = df_scenarios['Revenue_Esperado'] - base_revenue
        df_scenarios['Dif_vs_Base_Pct'] = (df_scenarios['Dif_vs_Base'] / base_revenue) * 100
        
        return df_scenarios
    
    def risk_metrics(self) -> Dict:
        """
        Calcular métricas avanzadas de riesgo
        """
        if self.simulation_results is None:
            return {}
        
        stats = self.get_statistics()
        
        # Expected Shortfall (CVaR) - promedio de pérdidas en el peor 5%
        var_95 = stats['var_95']
        expected_shortfall_95 = np.mean(self.simulation_results[self.simulation_results <= var_95])
        
        # Sharpe Ratio (asumiendo tasa libre de riesgo = 0 para simplificar)
        sharpe_ratio = stats['mean'] / stats['std'] if stats['std'] > 0 else 0
        
        # Probabilidad de no alcanzar el objetivo base
        base_target = np.median(self.simulation_results)
        prob_below_base = np.sum(self.simulation_results < base_target) / len(self.simulation_results)
        
        # Probabilidad de caída >10% vs esperado
        threshold_10pct = stats['mean'] * 0.9
        prob_loss_10pct = np.sum(self.simulation_results < threshold_10pct) / len(self.simulation_results)
        
        # Coeficiente de variación
        cv = (stats['std'] / stats['mean']) * 100 if stats['mean'] > 0 else 0
        
        return {
            'expected_shortfall_95': expected_shortfall_95,
            'sharpe_ratio': sharpe_ratio,
            'probability_below_median': prob_below_base,
            'probability_loss_10pct': prob_loss_10pct,
            'coefficient_of_variation': cv
        }
    
    def get_probability_threshold(self, threshold: float) -> float:
        """
        Calcular probabilidad de superar un threshold
        """
        if self.simulation_results is None:
            return 0.0
        
        return np.sum(self.simulation_results >= threshold) / len(self.simulation_results)
    
    def extreme_events_analysis(self) -> Dict:
        """
        Analizar eventos extremos (tail events)
        """
        if self.simulation_results is None:
            return {}
        
        stats = self.get_statistics()
        
        # Definir eventos extremos
        extreme_low_threshold = stats['mean'] - 2 * stats['std']  # 2 sigma below
        extreme_high_threshold = stats['mean'] + 2 * stats['std']  # 2 sigma above
        
        prob_extreme_low = np.sum(self.simulation_results < extreme_low_threshold) / len(self.simulation_results)
        prob_extreme_high = np.sum(self.simulation_results > extreme_high_threshold) / len(self.simulation_results)
        
        # Eventos catastróficos (3 sigma)
        catastrophic_threshold = stats['mean'] - 3 * stats['std']
        prob_catastrophic = np.sum(self.simulation_results < catastrophic_threshold) / len(self.simulation_results)
        
        # Eventos excepcionales (3 sigma positive)
        exceptional_threshold = stats['mean'] + 3 * stats['std']
        prob_exceptional = np.sum(self.simulation_results > exceptional_threshold) / len(self.simulation_results)
        
        return {
            'extreme_low_threshold': extreme_low_threshold,
            'extreme_high_threshold': extreme_high_threshold,
            'prob_extreme_low': prob_extreme_low,
            'prob_extreme_high': prob_extreme_high,
            'catastrophic_threshold': catastrophic_threshold,
            'prob_catastrophic': prob_catastrophic,
            'exceptional_threshold': exceptional_threshold,
            'prob_exceptional': prob_exceptional
        }
    
    def sensitivity_analysis(self, variable: str, variation_range: List[float]) -> pd.DataFrame:
        """
        Análisis de sensibilidad para una variable
        
        Args:
            variable: Nombre de la variable a analizar
            variation_range: Lista de factores de variación (ej: [0.8, 0.9, 1.0, 1.1, 1.2])
        """
        results = []
        
        original_df = self.df.copy()
        
        for factor in variation_range:
            # Modificar variable
            if variable in self.df.columns:
                self.df[variable] = original_df[variable] * factor
                
                # Ejecutar simulación
                self.simulate_revenue()
                stats = self.get_statistics()
                
                results.append({
                    'Factor': factor,
                    'Variacion_Pct': (factor - 1) * 100,
                    'Revenue_Mean': stats['mean'],
                    'Revenue_Std': stats['std'],
                    'Revenue_P10': stats['var_95'],
                    'Revenue_P90': np.percentile(self.simulation_results, 90)
                })
        
        # Restaurar datos originales
        self.df = original_df
        
        return pd.DataFrame(results)

def format_currency(value):
    """Formatear valor como moneda colombiana"""
    if value >= 1e9:
        return f"${value/1e9:.2f}B COP"
    elif value >= 1e6:
        return f"${value/1e6:.2f}M COP"
    else:
        return f"${value:,.0f} COP"
