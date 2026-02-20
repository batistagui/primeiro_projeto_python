import pandas as pd
import numpy as np
# import seaborn as sns

df = pd.read_csv("titanic.csv")

df.columns = df.columns.str.lower()  # converte os nomes das colunas para minúsculas

print(df.head())

print(df.info())

print(df.describe())

# Datatypes
print(df.dtypes)

# filtro
print(df[df["age"] <= 10].head())

duplicateRows = df[df.duplicated()]  # encontra linhas duplicadas
print(len(duplicateRows))

print(len(df))
df.drop_duplicates(
    keep="last", inplace=True
)  # remove linhas duplicadas, mantendo a última ocorrência

print(len(df))

# df.dropna(subset=['deck'], inplace=True) # remove linhas onde a coluna 'deck' tem valores nulos

# Substituindo NaN por zero
df.replace(np.nan, "0", inplace=True)
print(df)


# Renomeando colunas
df = df.rename(columns={"sex": "Genero"})
print(df.head(5))


sorted_df = df.sort_values(
    by="Genero", ascending=True
)  # ordena o dataframe pela coluna 'Genero' em ordem decrescente

print(sorted_df)


# groupby
grouped_by = df.groupby("age")

print(grouped_by.head())
