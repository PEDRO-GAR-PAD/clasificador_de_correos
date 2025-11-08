import pandas as pd
import matplotlib.pyplot as plt
import re

data_path = "./spam.csv"
df = pd.read_csv(data_path, encoding='latin-1')[['v1', 'v2']]
df.columns = ['etiqueta', 'mensaje']

# 1.- Mostrar las primeras filas
primeras_filas = df.head()
print("1.- Primeras filas del dataset\n")
print(primeras_filas)
print("--------------------------------------------------\n")

# 2.- Mostrar la información general de las columnas
info_general = df.info()
print("2.- Información general del dataset\n")
print(info_general)
print("--------------------------------------------------\n")

# 3.- Reemplazar etiquetas por valores numéricos
df['etiqueta'] = df['etiqueta'].replace({'ham': 0, 'spam': 1})
print("3.- Etiquetas reemplazadas (0 = ham, 1 = spam)\n")
print(df['etiqueta'].value_counts())
print("--------------------------------------------------\n")

# 4.- Limpiar texto (minúsculas, eliminar símbolos, números y signos)
def clean_text(text):
    if not isinstance(text, str):
        return ""
    text = text.lower()
    text = re.sub(r'[^a-z\s]', '', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

df['mensaje_limpio'] = df['mensaje'].apply(clean_text)
print("4.-: Ejemplo de limpieza de texto\n")
print(df[['mensaje', 'mensaje_limpio']].head())
print("--------------------------------------------------\n")

# 5.- Palabras más comunes por tipo (spam y ham)
from collections import Counter

mensajes_ham = ' '.join(df[df['etiqueta'] == 0]['mensaje_limpio']).split()
mensajes_spam = ' '.join(df[df['etiqueta'] == 1]['mensaje_limpio']).split()

palabras_comunes_ham = Counter(mensajes_ham).most_common(10)
palabras_comunes_spam = Counter(mensajes_spam).most_common(10)

print("5.1.- Palabras más comunes en mensajes HAM\n")
print(palabras_comunes_ham)
print("5.2.- Palabras más comunes en mensajes SPAM\n")
print(palabras_comunes_spam)
