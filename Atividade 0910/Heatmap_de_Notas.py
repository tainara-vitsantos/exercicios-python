import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

notas = pd.DataFrame({
    "Matemática": [8, 7, 9, 6, 8],
    "Português": [7, 8, 7, 9, 9],
    "Ciências": [9, 6, 7, 8, 7],
    "História": [6, 7, 8, 7, 8]
}, index=["Aluno 1", "Aluno 2", "Aluno 3", "Aluno 4", "Aluno 5"])

sns.heatmap(notas, annot=True, cmap="YlGnBu")
plt.title("Heatmap de Notas dos Alunos")
plt.show()
