import pandas as pd

data = {
    "Nome": ["Alice", "Bob", "Charlie", "David", "Eve"],
    "Idade": [25, 30, 35, 40, 45],
    "Cidade": [
        "São Paulo",
        "Rio de Janeiro",
        "Belo Horizonte",
        "Curitiba",
        "Porto Alegre",
    ],
}

df = pd.DataFrame(data)

print(df)

print(df["Nome"])

print(df.iloc[0])  # imprime a primeira linha
print(df.iloc[:, 0])  # imprime a primeira coluna (Nome)

print(df.loc[0, "Nome"])  # imprime o nome da primeira linha


#######################################################

# crie um dataframe que contenha algumas linhas e colunas de daddos sobre funcionarios; inclua as colunas; nome, endereço, data de nascimento, data de admissão, salario e cargo; em seguida mostre na tela todas as linhas e colunas de data de admissão.
funcionarios_data = {
    "Nome": ["Alice", "Bob", "Charlie", "David", "Eve"],
    "Endereço": [
        "Rua A, 123",
        "Rua B, 456",
        "Rua C, 789",
        "Rua D, 101",
        "Rua E, 202",
    ],
    "Data de Nascimento": [
        "1990-01-01",
        "1985-05-15",
        "1992-07-20",
        "1988-03-10",
        "1995-12-25",
    ],
    "Data de Admissão": [
        "2015-06-01",
        "2010-09-15",
        "2018-11-20",
        "2012-04-10",
        "2020-01-05",
    ],
    "Salário": [5000, 6000, 5500, 7000, 4500],
    "Cargo": ["Analista", "Gerente", "Desenvolvedor", "Designer", "Assistente"],
}

funcionarios_df = pd.DataFrame(funcionarios_data)

print(funcionarios_df["Data de Admissão"])
