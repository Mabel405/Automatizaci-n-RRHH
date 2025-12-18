import pandas as pd

archivo_csv_ordenado = 'empleados_ordenados.csv'

try:
    # Leer el archivo ya procesado
    data_final = pd.read_csv(archivo_csv_ordenado)
    
    # Exportar a Excel
    archivo_excel = 'Reporte_Analisis_RRHH.xlsx'
    data_final.to_excel(archivo_excel, index=False)
    
    print(f"🚀 Exportación exitosa: El archivo '{archivo_excel}' está listo.")
except Exception as e:
    print(f"Error al exportar a Excel: {e}")