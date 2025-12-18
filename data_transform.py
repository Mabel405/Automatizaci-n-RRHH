import pandas as pd

archivo_csv_temp = 'empleados_temp.csv'

try:
    # Leer el CSV temporal
    data = pd.read_csv(archivo_csv_temp)
    
    # ORDENAR: Primero por Departamento y luego por Ingreso Mensual de forma descendente
    # Cambiamos 'Nombre1' por columnas reales de tu archivo
    data_ordenada = data.sort_values(by=['Department', 'MonthlyIncome'], ascending=[True, False])
    
    # Guardamos el resultado listo para exportar
    archivo_csv_ordenado = 'empleados_ordenados.csv'
    data_ordenada.to_csv(archivo_csv_ordenado, index=False)
    
    print(f"✅ Datos transformados y ordenados en {archivo_csv_ordenado}")
except Exception as e:
    print(f"Error al transformar los datos: {e}")