import seaborn as sns
import matplotlib.pyplot as plt

titanic = sns.load_dataset("titanic")

plt.figure(figsize=(8, 5))

sns.histplot(data=titanic, x="age")

plt.show()
