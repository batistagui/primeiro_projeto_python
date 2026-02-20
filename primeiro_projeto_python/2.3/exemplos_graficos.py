import matplotlib.pyplot as plt

# criando um gráfico de linha

plt.plot([1, 2, 3, 4, 5], [10, 20, 30, 40, 50])
plt.title("Gráfico de Linha")

plt.show()


# Dados
x = ["maças", "laranjas", "bananas", "uvas"]
y = [10, 15, 7, 12]

plt.bar(x, y, color=["red", "orange", "yellow", "purple"])

plt.title("Quantidade de Frutas")
plt.xlabel("Frutas")
plt.ylabel("Quantidade")
plt.show()


###############################################################


# crie dois arrays com nomes e salarios de funcionários; em seguida, crie um gráfico de barras para mostrar a relação entre os nomes e os salários dos funcionários.
nomes_funcionarios = ["Ana", "Carlos", "Beatriz", "Daniel"]
salarios_funcionarios = [3000, 4500, 3200, 5000]

plt.bar(
    nomes_funcionarios, salarios_funcionarios, color=["blue", "green", "red", "purple"]
)

plt.title("Salários dos Funcionários")
plt.xlabel("Funcionários")
plt.ylabel("Salário (R$)")
plt.show()



#####################