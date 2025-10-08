import matplotlib.pyplot as plt

# --- Gráfico 1: Linha ---
# Dados
anos = [2018, 2019, 2020, 2021, 2022]
vendas = [150, 200, 180, 220, 300]

plt.figure(figsize=(6,4))
plt.plot(anos, vendas, marker='o', color='blue', linewidth=2)
plt.title('Vendas Anuais')
plt.xlabel('Ano')
plt.ylabel('Quantidade')
plt.grid(True)
plt.show()

# --- Gráfico 2: Barra ---
# Dados
categorias = ['A', 'B', 'C', 'D']
valores = [23, 45, 12, 30]

plt.figure(figsize=(6,4))
plt.bar(categorias, valores, color=['red', 'green', 'blue', 'orange'])
plt.title('Valores por Categoria')
plt.xlabel('Categoria')
plt.ylabel('Valor')
plt.show()


# --- Gráfico 3: Pizza ---
# Dados
categorias = ['Categoria A', 'Categoria B', 'Categoria C', 'Categoria D']
valores = [40, 25, 20, 15]

plt.figure(figsize=(6,6))
plt.pie(valores, labels=categorias, autopct='%1.1f%%', startangle=90, colors=['gold', 'lightblue', 'lightgreen', 'salmon'])
plt.title('Distribuição por Categoria')
plt.show()


import numpy as np

# --- Gráfico 4: Dispersão ---
# Dados
x = np.random.rand(50) * 10   # 50 valores aleatórios para X
y = np.random.rand(50) * 10   # 50 valores aleatórios para Y

plt.figure(figsize=(6,4))
plt.scatter(x, y, color='purple', marker='o', s=60, alpha=0.7)
plt.title('Gráfico de Dispersão')
plt.xlabel('Eixo X')
plt.ylabel('Eixo Y')
plt.show()

