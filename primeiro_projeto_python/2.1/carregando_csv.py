import pandas as pd

df = pd.read_csv("dados.csv")

print(df)
print(df.head())  # mostra as primeiras 5 linhas do dataframe
print(df.tail())  # mostra as últimas 5 linhas do dataframe

