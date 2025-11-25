"""
Script de Verificación Pre-Despliegue
=====================================
Verifica que todos los archivos necesarios estén presentes y correctos
antes de desplegar en Streamlit Cloud.
"""

import os
import sys
from pathlib import Path

def check_file_exists(filepath, required=True):
    """Verificar si un archivo existe"""
    exists = Path(filepath).exists()
    status = "✅" if exists else ("❌" if required else "⚠️")
    req_text = "(REQUERIDO)" if required else "(OPCIONAL)"
    print(f"{status} {filepath} {req_text}")
    return exists

def check_requirements():
    """Verificar requirements.txt"""
    required_packages = [
        'streamlit',
        'pandas',
        'numpy',
        'plotly',
        'scipy',
        'pulp',
        'openpyxl'
    ]
    
    try:
        with open('requirements.txt', 'r') as f:
            content = f.read().lower()
            
        print("\n📦 Verificando dependencias en requirements.txt:")
        all_found = True
        for package in required_packages:
            if package in content:
                print(f"  ✅ {package}")
            else:
                print(f"  ❌ {package} - FALTA")
                all_found = False
        
        return all_found
    except FileNotFoundError:
        print("❌ requirements.txt no encontrado!")
        return False

def check_structure():
    """Verificar estructura de directorios"""
    print("\n📁 Verificando estructura de directorios:")
    
    required_dirs = [
        'data',
        'pages',
        'utils',
        '.streamlit'
    ]
    
    all_exist = True
    for directory in required_dirs:
        exists = check_file_exists(directory, required=True)
        all_exist = all_exist and exists
    
    return all_exist

def check_files():
    """Verificar archivos críticos"""
    print("\n📄 Verificando archivos críticos:")
    
    required_files = [
        'app.py',
        'requirements.txt',
        'README.md',
        'config.py',
        'data/pipeline_data.csv',
        '.streamlit/config.toml',
        'utils/__init__.py',
        'utils/linear_optimization.py',
        'utils/monte_carlo.py'
    ]
    
    optional_files = [
        'data/Plan_Asignacion_Optimizado_TelcoB2B.xlsx',
        '.gitignore',
        'DEPLOYMENT_GUIDE.md'
    ]
    
    all_required_exist = True
    for filepath in required_files:
        exists = check_file_exists(filepath, required=True)
        all_required_exist = all_required_exist and exists
    
    print("\n📄 Archivos opcionales:")
    for filepath in optional_files:
        check_file_exists(filepath, required=False)
    
    return all_required_exist

def check_pages():
    """Verificar que todas las páginas existan"""
    print("\n📄 Verificando páginas de la aplicación:")
    
    expected_pages = [
        'pages/1_📊_Executive_Dashboard.py',
        'pages/2_🤖_ML_Predictivo.py',
        'pages/3_🔮_Analitica_Prescriptiva.py',
        'pages/4_📈_Resultados_Negocio.py',
        'pages/5_🎯_Recomendaciones.py',
        'pages/6_🧠_ANN_Pipeline.py',
        'pages/7_⚖️_Optimizacion_Lineal.py',
        'pages/8_🎲_Simulacion_Monte_Carlo.py'
    ]
    
    all_exist = True
    for page in expected_pages:
        exists = check_file_exists(page, required=True)
        all_exist = all_exist and exists
    
    return all_exist

def check_data_size():
    """Verificar tamaño de archivos de datos"""
    print("\n💾 Verificando tamaño de archivos de datos:")
    
    data_files = [
        'data/pipeline_data.csv'
    ]
    
    max_size_mb = 100  # Límite recomendado para Streamlit Cloud
    
    for filepath in data_files:
        if Path(filepath).exists():
            size_mb = Path(filepath).stat().st_size / (1024 * 1024)
            if size_mb < max_size_mb:
                print(f"  ✅ {filepath}: {size_mb:.2f} MB")
            else:
                print(f"  ⚠️  {filepath}: {size_mb:.2f} MB (>100MB puede causar problemas)")
        else:
            print(f"  ❌ {filepath}: No encontrado")

def main():
    print("=" * 60)
    print("🔍 VERIFICACIÓN PRE-DESPLIEGUE - TELCOB2B ANALYTICS")
    print("=" * 60)
    
    # Verificar que estamos en el directorio correcto
    if not Path('app.py').exists():
        print("\n❌ ERROR: No se encontró app.py")
        print("Por favor, ejecute este script desde el directorio raíz del proyecto.")
        sys.exit(1)
    
    # Ejecutar verificaciones
    structure_ok = check_structure()
    files_ok = check_files()
    pages_ok = check_pages()
    requirements_ok = check_requirements()
    
    check_data_size()
    
    # Resumen
    print("\n" + "=" * 60)
    print("📊 RESUMEN DE VERIFICACIÓN")
    print("=" * 60)
    
    checks = {
        "Estructura de directorios": structure_ok,
        "Archivos críticos": files_ok,
        "Páginas de la app": pages_ok,
        "Dependencias": requirements_ok
    }
    
    all_ok = all(checks.values())
    
    for check_name, status in checks.items():
        symbol = "✅" if status else "❌"
        print(f"{symbol} {check_name}")
    
    print("=" * 60)
    
    if all_ok:
        print("\n🎉 ¡TODO LISTO PARA DESPLEGAR!")
        print("\nPróximos pasos:")
        print("1. git add .")
        print("2. git commit -m 'Preparado para despliegue'")
        print("3. git push")
        print("4. Ir a Streamlit Cloud y seleccionar el repositorio")
        return 0
    else:
        print("\n⚠️  ATENCIÓN: Hay problemas que deben corregirse antes de desplegar.")
        print("Por favor, revise los ❌ arriba y corrija los problemas.")
        return 1

if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
