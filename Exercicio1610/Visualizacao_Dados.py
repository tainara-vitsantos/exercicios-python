# Atividade: Gráficos Simples com pandas + matplotlib

# Entrega: este .py + o CSV + as 2 imagens geradas.

import pandas as pd
import matplotlib.pyplot as plt

# 1) Ler dados
df = pd.read_csv("dados_simples.csv")

# 2) Gráfico 1: Barras (Vendas) + Linha (Meta)
plt.figure()
plt.bar(df["Mes"], df["Vendas"], label="Vendas")
plt.plot(df["Mes"], df["Meta"], marker="o", label="Meta")
plt.title("Vendas por Mês x Meta")
plt.xlabel("Mês")
plt.ylabel("R$")
plt.legend()
plt.tight_layout()
plt.savefig("g1_barras_linha.png")
plt.close()

# 3) Gráfico 2: Linhas (Vendas e Meta)
plt.figure()
plt.plot(df["Mes"], df["Vendas"], marker="o", label="Vendas")
plt.plot(df["Mes"], df["Meta"], marker="o", label="Meta")
plt.title("Comparativo Mensal: Vendas vs Meta")
plt.xlabel("Mês")
plt.ylabel("R$")
plt.legend()
plt.tight_layout()
plt.savefig("g2_linhas.png")
plt.close()




# 4) Perguntas-guia para o relatório (responder em 3-5 linhas no final do código):

# - Em quais meses as vendas superaram a meta? Em quais ficaram abaixo? 
""" Janeiro, Fevereiro, Abril e Setembro Ficaram abaixo da meta"""
""" Junho, Julho, Agosto, Outubro,Novembro e Dezembro """

# - Há tendência de crescimento ao longo do ano? Onde ocorrem quedas/estagnações?
""" Há tendencias de crescimento sim, ocorre uma queda em Em abril e Setembro, porem nos meses seguintes demonstra crescimento """

# - Se você pudesse propor uma meta para o próximo ano, como ajustaria?
""" Ajustaria de forma crescente, porém focaria nos meses que mais vende que sao out, nov e dez. No começo do ano deixaria a meta mais linear porque é a epoca que vende menos aumentaria talvez de 2%... """

# (Opcional) Ideias de extensão:
# - Adicione uma coluna "Custo" ao CSV e gere um gráfico de Lucro (Vendas - Custo).
# - Destaque visualmente os meses acima/abaixo da meta (ex.: cores diferentes).

# Criar coluna de custo (exemplo: 75% do valor vendido)
df["Custo"] = df["Vendas"] * 0.75

# Calcular lucro
df["Lucro"] = df["Vendas"] - df["Custo"]

# Gerar gráfico de lucro
plt.figure()
plt.plot(df["Mes"], df["Lucro"], marker="o", label="Lucro")
plt.title("Lucro Mensal")
plt.xlabel("Mês")
plt.ylabel("R$")
plt.legend()
plt.tight_layout()
plt.savefig("g3_lucro.png")
plt.close()

# Criar lista de cores com base na meta
cores = ["green" if v >= m else "red" for v, m in zip(df["Vendas"], df["Meta"])]

plt.figure()
plt.bar(df["Mes"], df["Vendas"], color=cores, label="Vendas")
plt.plot(df["Mes"], df["Meta"], marker="o", label="Meta")
plt.title("Vendas x Meta (Destaques)")
plt.xlabel("Mês")
plt.ylabel("R$")
plt.legend()
plt.tight_layout()
plt.savefig("g4_destaque_meta.png")
plt.close()


print("Concluído! Arquivos gerados: g1_barras_linha.png, g2_linhas.png")
