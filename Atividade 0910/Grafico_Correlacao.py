import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

dados = pd.DataFrame({
     "Horas de Estudo": [2, 4, 6, 8, 5, 7, 3],
     "Notas": [60, 70, 80, 90, 75, 85, 65],
     "Horas de Sono": [8, 7, 6, 5, 7, 6, 8]
})

correlacao = dados.corr() # Calcula a correlação entre as variáveis
sns.heatmap(correlacao, annot=True, cmap="coolwarm")
plt.title("Mapa de Correlação entre Variáveis")
plt.show()