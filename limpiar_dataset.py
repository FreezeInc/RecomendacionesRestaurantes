import pandas as pd

# Paso 1: Cargar el dataset
df = pd.read_csv("zomato.csv", encoding="latin-1")

# Paso 2: Seleccionar solo las columnas necesarias
df = df[['Restaurant Name', 'City', 'Cuisines', 'Aggregate rating',
         'Votes', 'Price range', 'Has Online delivery', 'Has Table booking']]

# Paso 3: Renombrar las columnas a español (para que sea más claro)
df.columns = ['nombre', 'ciudad', 'tipo_cocina', 'rating',
              'reseñas', 'precio', 'delivery', 'reserva']

# Paso 4: Eliminar filas con valores faltantes o duplicados
df = df.dropna().drop_duplicates()

# Paso 5: Convertir columnas numéricas a formato correcto
df['rating'] = pd.to_numeric(df['rating'], errors='coerce')
df['reseñas'] = pd.to_numeric(df['reseñas'], errors='coerce')
df['precio'] = pd.to_numeric(df['precio'], errors='coerce')

# Paso 6: Mostrar resumen general del dataset
print("✅ Datos cargados y limpiados correctamente.")
print(df.info())
print(df.head(10))

# Paso 7 (opcional): guardar el nuevo dataset limpio
df.to_csv("restaurantes_limpio.csv", index=False)
print("\n💾 Archivo 'restaurantes_limpio.csv' creado con éxito.")
