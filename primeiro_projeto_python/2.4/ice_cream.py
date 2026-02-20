# importe a base de dados ice_cream.csv usando o pandas e mostre na tela os valores ordenados da coluna de temperatura.
import pandas as pd

df = pd.read_csv("ice_cream.csv")
print(df.sort_values(by="Temperature"))
