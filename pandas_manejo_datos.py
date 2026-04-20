import pandas as pd

# URL del archivo CSV en GitHub
url = 'https://raw.githubusercontent.com/Wenchez/CIENCIA-DE-DATOS-8SM-WENCESLAO/main/pipol_dataset.csv'

# Leer el archivo CSV
df = pd.read_csv(url)

# Verificar el tipo de objeto
print("Tipo de objeto creado:")
print(type(df))
print()

# Mostrar información general del DataFrame
print("Información del DataFrame (tipos de datos y valores no nulos):")
df.info()
print()

# Mostrar las primeras 5 filas
print("\nPrimeros 5 elementos del DataFrame:")
print(df.head())
print()

# Mostrar columnas Nombre y País
print("Columnas 'Nombre' y 'País':")
print(df[['name', 'country']])
print()

# Mostrar 3 filas específicas por índice
print("Filas con índices 0, 1 y 2:")
print(df.loc[[0, 1, 2]])
print()

# Filtrar personas de México
print("Personas que pertenecen a México:")
print(df[df['country'] == 'Mexico'])
print()

# Filtrar personas de México que viven en Dusty City
print("Personas de México que viven en Dusty City:")
print(df[(df['country'] == 'Mexico') & (df['city'] == 'Dusty City')])   