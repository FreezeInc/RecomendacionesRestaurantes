import pandas as pd
import numpy as np

# ==============================
# Cargar el dataset limpio
# ==============================
df = pd.read_csv("restaurantes_chile.csv")

# Crear columna de puntuación ponderada (para ordenar)
df['score'] = 0.7 * df['rating'] + 0.3 * (df['reseñas'] / df['reseñas'].max())

# ==============================
# Función principal de recomendación
# ==============================
def recomendar(ciudad=None, tipo_cocina=None, precio=None):
    df_filtrado = df.copy()
    print("\n Buscando recomendaciones...\n")

    # Escenario 1: Sin información (incertidumbre total)
    if not ciudad and not tipo_cocina and not precio:
        print("Sin información del usuario: mostrando los más populares globalmente.\n")
        resultado = df_filtrado.sort_values(['rating', 'reseñas'], ascending=False).head(5)
    
    # Escenario 2: Solo ciudad
    elif ciudad and not tipo_cocina and not precio:
        df_filtrado = df_filtrado[df_filtrado['ciudad'].str.contains(ciudad, case=False)]
        print(f" Recomendaciones en {ciudad.title()} basadas en rating y reseñas.\n")
        resultado = df_filtrado.sort_values(['rating', 'reseñas'], ascending=False).head(5)

    # Escenario 3: Solo tipo de cocina
    elif tipo_cocina and not ciudad and not precio:
        df_filtrado = df_filtrado[df_filtrado['tipo_cocina'].str.contains(tipo_cocina, case=False)]
        if len(df_filtrado) == 0:
            print("No se encontraron coincidencias, mostrando los más populares globalmente.\n")
            resultado = df.sort_values(['rating', 'reseñas'], ascending=False).head(5)
        else:
            df_filtrado['puntuacion'] = df_filtrado['rating'] * np.log(df_filtrado['reseñas'] + 1)
            print(f" Recomendaciones del tipo de cocina '{tipo_cocina.title()}'.\n")
            resultado = df_filtrado.sort_values('puntuacion', ascending=False).head(5)

    # Escenario 4: Ciudad + tipo + precio (información completa)
    else:
        if ciudad:
            df_filtrado = df_filtrado[df_filtrado['ciudad'].str.contains(ciudad, case=False)]
        if tipo_cocina:
            df_filtrado = df_filtrado[df_filtrado['tipo_cocina'].str.contains(tipo_cocina, case=False)]
        if precio:
            df_filtrado = df_filtrado[df_filtrado['precio'] == precio]

        if len(df_filtrado) == 0:
            print("No se encontraron coincidencias exactas, mostrando sugerencias generales.\n")
            resultado = df.sort_values('score', ascending=False).head(5)
        else:
            print(f" Recomendaciones filtradas por ciudad, tipo y precio.\n")
            resultado = df_filtrado.sort_values(['rating', 'reseñas'], ascending=False).head(5)

    return resultado[['nombre', 'ciudad', 'tipo_cocina', 'rating', 'reseñas', 'precio']]

# ==============================
# Interacción con el usuario
# ==============================
if __name__ == "__main__":
    print("Sistema de Recomendación de Restaurantes\n")
    ciudad = input("Ingrese una ciudad (o deje vacío): ").strip()
    tipo_cocina = input("Ingrese un tipo de cocina (o deje vacío): ").strip()
    
    try:
        precio = input("Ingrese un rango de precio (1=bajo, 4=alto, o vacío): ").strip()
        precio = int(precio) if precio else None
    except:
        precio = None

    recomendaciones = recomendar(ciudad, tipo_cocina, precio)
    print("\n Recomendaciones:")
    print(recomendaciones.to_string(index=False))
