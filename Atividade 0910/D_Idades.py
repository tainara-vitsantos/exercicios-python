import seaborn as sns
import matplotlib.pyplot as plt

idades = [18, 20, 21, 19, 22, 23, 20, 21, 22, 20, 19, 24]

sns.histplot(idades, kde=True, bins=6, color="coral")
plt.title("Distribuição de Idades")
plt.xlabel("Idade")
plt.ylabel("Frequência")
plt.show()