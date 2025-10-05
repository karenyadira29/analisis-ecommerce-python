# -----------------------------------------------
# 1. IMPORTAR LIBRERÍAS
# -----------------------------------------------
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# -----------------------------------------------
# 2. CARGAR DATOS
# -----------------------------------------------
ruta_csv = '../data/kz.csv'
 # Archivo en la misma carpeta que este script

try:
    df = pd.read_csv(ruta_csv)
    print("✅ Archivo cargado correctamente.\n")
except FileNotFoundError:
    print("❌ No se encontró el archivo. Verifica que 'kz.csv' esté en la carpeta del proyecto.")
    exit()

# -----------------------------------------------
# 3. EXPLORACIÓN INICIAL
# -----------------------------------------------
print("📋 Columnas:")
print(df.columns)
print("\n🔍 Primeras filas:")
print(df.head())
print("\nℹ️ Info general:")
print(df.info())
print("\n📊 Estadísticas:")
print(df.describe())

# -----------------------------------------------
# 4. ANÁLISIS DE ÓRDENES Y PRODUCTOS
# -----------------------------------------------

# Total de órdenes únicas
ordenes_unicas = df['order_id'].nunique()
print(f"\n🛒 Total de órdenes únicas: {ordenes_unicas}")

# Total de productos únicos
productos_unicos = df['product_id'].nunique()
print(f"📦 Total de productos únicos: {productos_unicos}")

# Marcas más comunes
print("\n🏷️ Marcas más vendidas:")
print(df['brand'].value_counts().head(10))

# Categorías más comunes
print("\n📂 Categorías más vendidas:")
print(df['category_code'].value_counts().head(10))

# -----------------------------------------------
# 5. ANÁLISIS POR HORA DEL DÍA
# -----------------------------------------------
# Asegurar que la columna 'event_time' es datetime
df['event_time'] = pd.to_datetime(df['event_time'], utc=True, errors='coerce')
df['hora'] = df['event_time'].dt.hour

# Eventos por hora
eventos_por_hora = df['hora'].value_counts().sort_index()
print("\n⏰ Eventos por hora:")
print(eventos_por_hora)

# -----------------------------------------------
# 6. VISUALIZACIÓN
# -----------------------------------------------
sns.set(style="whitegrid")
plt.figure(figsize=(10, 5))
sns.countplot(x='hora', data=df, palette='viridis')
plt.title('Eventos por Hora del Día')
plt.xlabel('Hora')
plt.ylabel('Cantidad de Eventos')
plt.tight_layout()
plt.show()

# -----------------------------------------------
# 7. CONCLUSIONES
# -----------------------------------------------
print("""
📌 CONCLUSIONES:
- Este dataset no tiene tipos de evento (como 'view' o 'purchase'), pero sí datos de órdenes completas.
- Hay marcas y categorías que dominan en volumen.
- La actividad tiene picos en ciertas horas del día.
""")
