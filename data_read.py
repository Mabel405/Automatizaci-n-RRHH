import pandas as pd

# Tu archivo de RRHH
archivo_csv_original = 'HR-Employee-Attrition.csv'

try:
    # Leemos el archivo (usando coma como separador por defecto)
    data = pd.read_csv(archivo_csv_original)
    
    # Guardamos un CSV temporal para el siguiente paso
    archivo_csv_temp = 'empleados_temp.csv'
    data.to_csv(archivo_csv_temp, index=False)
    
    print(f"✅ Datos de empleados leídos y guardados en {archivo_csv_temp}")
except Exception as e:
    print(f"Error al leer el archivo: {e}")