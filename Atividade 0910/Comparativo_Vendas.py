import pandas as pd
import matplotlib.pyplot as plt

df = pd.DataFrame({
     "Mes": ["Jan", "Fev", "Mar", "Abr"],
     "Produto A": [100, 120, 90, 110],
     "Produto B": [80, 85, 95, 100],
     "Produto C": [60, 70, 65, 75]
})
df.set_index("Mes").plot(kind='bar', stacked=True)
plt.title("Vendas Mensais por Produto")
plt.ylabel("Quantidade Vendida")
plt.show()