import pandas as pd
import matplotlib.pyplot as plt

# import seaborn as sns
# import numpy as np


df = pd.read_csv("titanic.csv")

survived_counts = df["Survived"].value_counts()
print(survived_counts)

plt.figure(figsize=(8, 6))

plt.bar(survived_counts.index, survived_counts.values, color=["blue", "orange"])
plt.xlabel("Survived (0 / 1)")
plt.ylabel("Count")
plt.title("Count of Survived vs Not Survived")
plt.show()
