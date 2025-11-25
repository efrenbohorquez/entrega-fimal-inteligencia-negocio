"""
Módulo de Optimización Lineal para TelcoB2B
===========================================
Optimización de asignación de comerciales a oportunidades para maximizar revenue esperado.

Función Objetivo:
    Maximizar: Σ(Revenue_Esperado_ij * X_ij)
    donde Revenue_Esperado_ij = Monto_i * Prob_Cierre_i * Factor_Especialización_j

Restricciones:
    1. Cada oportunidad asignada a máximo 1 comercial
    2. Capacidad máxima de oportunidades por comercial
    3. Balance de carga de trabajo
    4. Especialización por categoría
"""

import pulp
import pandas as pd
import numpy as np
from typing import Dict, List, Tuple

class SalesOptimizer:
    def __init__(self, df: pd.DataFrame):
        """
        Inicializar optimizador con datos del pipeline
        
        Args:
            df: DataFrame con columnas [OpportunityID, Monto_Original, Prob_ANN, 
                                        Comercial, Categoria, Region, Estado]
        """
        self.df = df.copy()
        self.opportunities = df['OpportunityID'].tolist()
        self.sales_reps = df['Comercial'].unique().tolist()
        self.categories = df['Categoria'].unique().tolist()
        
        # Configuración de constraints
        self.max_opportunities_per_rep = 15  # Máximo de oportunidades por comercial
        self.min_opportunities_per_rep = 5   # Mínimo para balance de carga
        
        # Factor de especialización por categoría
        self.specialization_factors = self._calculate_specialization_factors()
        
        # Resultados
        self.model = None
        self.assignment_vars = None
        self.solution = None
        
    def _calculate_specialization_factors(self) -> Dict:
        """
        Calcular factor de especialización basado en histórico de cada comercial por categoría
        Factor entre 0.8 (baja especialización) y 1.2 (alta especialización)
        """
        factors = {}
        
        for rep in self.sales_reps:
            factors[rep] = {}
            rep_data = self.df[self.df['Comercial'] == rep]
            
            for cat in self.categories:
                cat_count = len(rep_data[rep_data['Categoria'] == cat])
                total_count = len(rep_data)
                
                if total_count > 0:
                    # Factor proporcional a la experiencia
                    specialty_ratio = cat_count / total_count
                    # Mapear de 0.8 a 1.2
                    factors[rep][cat] = 0.8 + (specialty_ratio * 0.4)
                else:
                    factors[rep][cat] = 1.0
        
        return factors
    
    def build_model(self):
        """Construir modelo de programación lineal"""
        
        # Crear problema de maximización
        self.model = pulp.LpProblem("TelcoB2B_Sales_Assignment", pulp.LpMaximize)
        
        # Variables de decisión: X_ij = 1 si oportunidad i se asigna a comercial j
        self.assignment_vars = pulp.LpVariable.dicts(
            "assign",
            ((opp, rep) for opp in self.opportunities for rep in self.sales_reps),
            cat='Binary'
        )
        
        # ============================================
        # FUNCIÓN OBJETIVO: Maximizar Revenue Esperado
        # ============================================
        revenue_objective = []
        
        for idx, row in self.df.iterrows():
            opp_id = row['OpportunityID']
            monto = row['Monto_Original']
            prob = row['Prob_ANN']
            categoria = row['Categoria']
            
            for rep in self.sales_reps:
                # Revenue esperado con factor de especialización
                specialization_factor = self.specialization_factors[rep].get(categoria, 1.0)
                expected_revenue = monto * prob * specialization_factor
                
                revenue_objective.append(
                    expected_revenue * self.assignment_vars[(opp_id, rep)]
                )
        
        self.model += pulp.lpSum(revenue_objective), "Total_Expected_Revenue"
        
        # ============================================
        # RESTRICCIONES
        # ============================================
        
        # Restricción 1: Cada oportunidad asignada a máximo 1 comercial
        for opp in self.opportunities:
            self.model += (
                pulp.lpSum([self.assignment_vars[(opp, rep)] for rep in self.sales_reps]) <= 1,
                f"One_Rep_Per_Opportunity_{opp}"
            )
        
        # Restricción 2: Capacidad máxima por comercial
        for rep in self.sales_reps:
            self.model += (
                pulp.lpSum([self.assignment_vars[(opp, rep)] for opp in self.opportunities]) 
                <= self.max_opportunities_per_rep,
                f"Max_Capacity_{rep}"
            )
        
        # Restricción 3: Mínimo de oportunidades para balance de carga
        for rep in self.sales_reps:
            self.model += (
                pulp.lpSum([self.assignment_vars[(opp, rep)] for opp in self.opportunities]) 
                >= self.min_opportunities_per_rep,
                f"Min_Load_Balance_{rep}"
            )
        
        # Restricción 4: Priorizar oportunidades de alto valor
        # Asegurar que oportunidades >Q75 sean asignadas
        high_value_threshold = self.df['Monto_Original'].quantile(0.75)
        high_value_opps = self.df[self.df['Monto_Original'] > high_value_threshold]['OpportunityID'].tolist()
        
        for opp in high_value_opps:
            self.model += (
                pulp.lpSum([self.assignment_vars[(opp, rep)] for rep in self.sales_reps]) == 1,
                f"Assign_High_Value_{opp}"
            )
    
    def solve(self, time_limit=60):
        """
        Resolver modelo de optimización
        
        Args:
            time_limit: Tiempo máximo en segundos para resolver
            
        Returns:
            Dict con resultados
        """
        if self.model is None:
            self.build_model()
        
        # Resolver con solver por defecto (CBC)
        solver = pulp.PULP_CBC_CMD(timeLimit=time_limit, msg=1)
        self.model.solve(solver)
        
        # Procesar resultados
        status = pulp.LpStatus[self.model.status]
        
        if status == 'Optimal' or status == 'Feasible':
            self.solution = self._extract_solution()
            return {
                'status': status,
                'objective_value': pulp.value(self.model.objective),
                'assignments': self.solution
            }
        else:
            return {
                'status': status,
                'objective_value': None,
                'assignments': None
            }
    
    def _extract_solution(self) -> pd.DataFrame:
        """Extraer solución en formato DataFrame"""
        assignments = []
        
        for (opp, rep), var in self.assignment_vars.items():
            if var.varValue == 1:
                # Obtener datos de la oportunidad
                opp_data = self.df[self.df['OpportunityID'] == opp].iloc[0]
                
                specialization_factor = self.specialization_factors[rep].get(
                    opp_data['Categoria'], 1.0
                )
                
                expected_revenue = (
                    opp_data['Monto_Original'] * 
                    opp_data['Prob_ANN'] * 
                    specialization_factor
                )
                
                assignments.append({
                    'OpportunityID': opp,
                    'Comercial_Asignado': rep,
                    'Comercial_Actual': opp_data['Comercial'],
                    'Categoria': opp_data['Categoria'],
                    'Region': opp_data['Region'],
                    'Monto_Original': opp_data['Monto_Original'],
                    'Prob_Cierre': opp_data['Prob_ANN'],
                    'Factor_Especializacion': specialization_factor,
                    'Revenue_Esperado': expected_revenue,
                    'Estado': opp_data['Estado'],
                    'Cambio': rep != opp_data['Comercial']
                })
        
        return pd.DataFrame(assignments)
    
    def get_summary_statistics(self) -> Dict:
        """Obtener estadísticas resumidas de la optimización"""
        if self.solution is None:
            return {}
        
        # Revenue optimizado
        optimized_revenue = self.solution['Revenue_Esperado'].sum()
        
        # Revenue actual (sin optimización)
        actual_revenue = (self.df['Monto_Original'] * self.df['Prob_ANN']).sum()
        
        # Mejora
        improvement = ((optimized_revenue - actual_revenue) / actual_revenue) * 100
        
        # Cambios de asignación
        num_changes = self.solution['Cambio'].sum()
        total_assigned = len(self.solution)
        
        # Carga por comercial
        workload = self.solution.groupby('Comercial_Asignado').size()
        
        return {
            'revenue_optimizado': optimized_revenue,
            'revenue_actual': actual_revenue,
            'mejora_porcentual': improvement,
            'mejora_absoluta': optimized_revenue - actual_revenue,
            'num_cambios': num_changes,
            'total_asignadas': total_assigned,
            'pct_cambios': (num_changes / total_assigned) * 100 if total_assigned > 0 else 0,
            'carga_promedio': workload.mean(),
            'carga_min': workload.min(),
            'carga_max': workload.max(),
            'balance_carga': workload.std()
        }
    
    def get_workload_distribution(self) -> pd.DataFrame:
        """Obtener distribución de carga de trabajo por comercial"""
        if self.solution is None:
            return pd.DataFrame()
        
        workload = self.solution.groupby('Comercial_Asignado').agg({
            'OpportunityID': 'count',
            'Revenue_Esperado': 'sum',
            'Monto_Original': 'sum'
        }).reset_index()
        
        workload.columns = ['Comercial', 'Num_Oportunidades', 'Revenue_Esperado', 'Monto_Total']
        workload['Revenue_Promedio'] = workload['Revenue_Esperado'] / workload['Num_Oportunidades']
        
        return workload.sort_values('Revenue_Esperado', ascending=False)
    
    def get_category_distribution(self) -> pd.DataFrame:
        """Distribución de oportunidades por categoría y comercial"""
        if self.solution is None:
            return pd.DataFrame()
        
        category_dist = self.solution.groupby(['Comercial_Asignado', 'Categoria']).size().reset_index()
        category_dist.columns = ['Comercial', 'Categoria', 'Count']
        
        return category_dist.pivot(index='Comercial', columns='Categoria', values='Count').fillna(0)

def format_currency(value):
    """Formatear valor como moneda colombiana"""
    if value >= 1e9:
        return f"${value/1e9:.2f}B COP"
    elif value >= 1e6:
        return f"${value/1e6:.2f}M COP"
    else:
        return f"${value:,.0f} COP"
