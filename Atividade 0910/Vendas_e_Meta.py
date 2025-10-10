import matplotlib.pyplot as plt

meses = ["Jan", "Fev", "Mar", "Abr", "Mai", "Jun"]
vendas = [250, 300, 400, 350, 500, 450]
meta = [300, 300, 350, 350, 450, 450]

plt.bar(meses, vendas, color='skyblue', label='Vendas')
plt.plot(meses, meta, color='red', marker='o', label='Meta')
plt.title("Vendas Mensais x Meta")
plt.xlabel('Mês')
plt.ylabel('Quantidade')
plt.legend()
plt.show()