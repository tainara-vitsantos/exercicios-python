import plotly.express as px
import pandas as pd

# Dados
df = pd.DataFrame({
     "Mês": ["Jan", "Fev", "Mar", "Abr"],
     "Produto A": [100, 120, 90, 110],
     "Produto B": [80, 85, 95, 100]
})

 # Criando o gráfico
fig = px.line(df, x="Mês", y=["Produto A", "Produto B"], markers=True, title="Evolução de Vendas")

# Salvando como arquivo HTML offline
fig.write_html("grafico_vendas.html")

print("Gráfico salvo como 'grafico_vendas.html'. Abra este arquivo em qualquer navegador.")