import numpy as np

arr2 = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])

print(arr2)
print(arr2[0, 0])  # imprime o elemento da primeira linha e primeira coluna
print(arr2[1, 2])  # imprime o elemento da segunda linha e terceira coluna
print(arr2[2, :])  # imprime a terceira linha inteira

print(f"shape da matriz: {arr2.shape}")  # imprime o formato da matriz
print(f"número de dimensões: {arr2.ndim}")  # imprime o número de dimensões da matriz
print(
    f"número total de elementos: {arr2.size}"
)  # imprime o número total de elementos da matriz
print(
    f"tipo de dados dos elementos: {arr2.dtype}"
)  # imprime o tipo de dados dos elementos da matriz


# operações matemáticas

arr1 = np.array([10, 20, 30, 40, 50])

print(arr1 + 5)  # soma 5 a cada elemento do array
print(arr1 * 2)  # multiplica cada elemento do array por 2
print(arr1 - 3)  # subtrai 3 de cada elemento do array
print(arr1 / 2)  # divide cada elemento do array por 2
print(arr1**2)  # eleva cada elemento do array ao quadrado
print(np.sqrt(arr1))  # calcula a raiz quadrada de cada elemento do array
print(np.sum(arr1))  # calcula a soma de todos os elementos do array
print(np.mean(arr1))  # calcula a média dos elementos do array
print(np.median(arr1))  # calcula a mediana dos elementos do array
print(np.std(arr1))  # calcula o desvio padrão dos elementos do array
print(np.min(arr1))  # encontra o valor mínimo do array
print(np.max(arr1))  # encontra o valor máximo do array


#############################################################


# crie um array com alguns valores inteiros em seguida, mostre na tela a media desses valores.
array2 = np.array([5, 10, 15, 20, 25])
print("media:")
print(np.mean(array2))  # calcula a média dos elementos do array
