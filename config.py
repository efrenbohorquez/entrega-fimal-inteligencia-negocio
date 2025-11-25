"""
Configuration - TelcoB2B Analytics
=================================
Configuración centralizada para la aplicación Streamlit.

Contiene:
- Configuraciones de la aplicación
- Constantes de negocio  
- Parámetros de modelos ML
- Configuración de visualizaciones

Autor: Equipo Data Science TelcoB2B
"""

from datetime import datetime

# Configuración de la aplicación
APP_CONFIG = {
    "name": "TelcoB2B Analytics Platform",
    "version": "1.0.0",
    "description": "Plataforma de analítica avanzada con ML para maximizar revenue B2B",
    "author": "Equipo Data Science TelcoB2B",
    "contact_email": "analytics@telcob2b.com",
    "last_updated": datetime.now().strftime("%Y-%m-%d"),
    "environment": "production"  # development, testing, production
}

# URLs y endpoints (para futuras integraciones)
ENDPOINTS = {
    "api_base": "https://api.telcob2b.com/v1",
    "ml_models": "/ml/predictions",
    "data_pipeline": "/data/pipeline",
    "alerts": "/notifications/alerts"
}

# Configuración de datos
DATA_CONFIG = {
    "pipeline_file": "data/pipeline_data.csv",
    "backup_retention_days": 90,
    "max_file_size_mb": 50,
    "supported_formats": [".csv", ".xlsx", ".json"],
    "refresh_interval_hours": 4
}

# Parámetros de modelos ML (del proyecto original)
ML_MODELS = {
    "ann": {
        "name": "Artificial Neural Network",
        "accuracy": 0.873,
        "precision": 0.89,
        "recall": 0.85,
        "f1_score": 0.87,
        "description": "Deep learning para predicción de probabilidad de cierre"
    },
    "xgboost": {
        "name": "XGBoost Regression", 
        "r2_score": 0.856,
        "rmse_cop": 245e6,
        "mape": 0.087,
        "description": "Gradient boosting para predicción de montos"
    },
    "random_forest": {
        "name": "Random Forest Classifier",
        "accuracy": 0.841,
        "f1_score": 0.83,
        "auc": 0.91,
        "description": "Ensemble para clasificación robusta"
    },
    "kmeans": {
        "name": "K-Means Clustering",
        "n_clusters": 4,
        "silhouette_score": 0.73,
        "inertia": 2.1e6,
        "description": "Segmentación para personalización comercial"
    }
}

# Métricas de negocio (baseline del proyecto)
BUSINESS_METRICS = {
    "baseline": {
        "win_rate": 0.296,
        "mape": 0.234,
        "cycle_time_days": 45,
        "revenue_billions_cop": 28.6
    },
    "ml_improved": {
        "win_rate": 0.348,
        "mape": 0.087,
        "cycle_time_days": 32,
        "revenue_billions_cop": 31.1
    },
    "roi_multiple": 1025,
    "total_investment_cop": 40e6,
    "total_return_cop": 41e9
}

# Configuración de visualización
VIS_CONFIG = {
    "theme": "corporate_blue",
    "primary_color": "#1e3a8a",
    "secondary_color": "#10b981", 
    "accent_color": "#f59e0b",
    "warning_color": "#ef4444",
    "font_family": "Inter, sans-serif",
    "chart_height_default": 400,
    "chart_height_large": 600
}

# Categorías de productos TelcoB2B
PRODUCT_CATEGORIES = {
    "movilidad": {"name": "Movilidad", "color": "#1e3a8a", "priority": 1},
    "colaboracion": {"name": "Colaboración", "color": "#10b981", "priority": 2}, 
    "conectividad": {"name": "Conectividad", "color": "#3b82f6", "priority": 3},
    "seguridad": {"name": "Seguridad", "color": "#ef4444", "priority": 4},
    "cloud": {"name": "Cloud", "color": "#8b5cf6", "priority": 5},
    "iot": {"name": "IoT", "color": "#f59e0b", "priority": 6}
}

# Regiones de cobertura
REGIONS = {
    "bogota": {"name": "Bogotá", "color": "#1e3a8a", "market_share": 0.35},
    "medellin": {"name": "Medellín", "color": "#10b981", "market_share": 0.20},
    "cali": {"name": "Cali", "color": "#ef4444", "market_share": 0.15}, 
    "barranquilla": {"name": "Barranquilla", "color": "#f59e0b", "market_share": 0.15},
    "bucaramanga": {"name": "Bucaramanga", "color": "#8b5cf6", "market_share": 0.15}
}

# Configuración de alertas y notificaciones
ALERTS_CONFIG = {
    "model_drift_threshold": 0.05,  # 5% degradación en accuracy
    "revenue_variance_threshold": 0.10,  # 10% variación en revenue
    "pipeline_health_check_hours": 6,
    "executive_report_frequency": "weekly",  # daily, weekly, monthly
    "stakeholder_emails": [
        "executives@telcob2b.com",
        "sales-managers@telcob2b.com", 
        "data-science@telcob2b.com"
    ]
}

# Configuración de exportación
EXPORT_CONFIG = {
    "formats": ["pdf", "xlsx", "csv", "json"],
    "default_format": "pdf",
    "include_charts": True,
    "include_raw_data": False,  # Por defecto, solo insights
    "max_export_records": 10000,
    "export_path": "/home/user/output/reports/"
}

# Configuración de seguridad (básica)
SECURITY_CONFIG = {
    "require_authentication": False,  # Para demo, en prod sería True
    "session_timeout_minutes": 120,
    "max_failed_attempts": 3,
    "data_encryption": False,  # Para demo, en prod sería True
    "audit_log": True
}

def get_model_config(model_name: str) -> dict:
    """Obtener configuración específica de un modelo ML."""
    return ML_MODELS.get(model_name.lower(), {})

def get_category_color(category: str) -> str:
    """Obtener color asociado a una categoría de producto."""
    return PRODUCT_CATEGORIES.get(category.lower().replace(" ", "_"), {}).get("color", VIS_CONFIG["primary_color"])

def get_region_color(region: str) -> str:
    """Obtener color asociado a una región."""
    return REGIONS.get(region.lower().replace(" ", "_"), {}).get("color", VIS_CONFIG["primary_color"])
