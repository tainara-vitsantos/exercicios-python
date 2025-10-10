import plotly.express as px
import pandas as pd

dados = pd.DataFrame({
    "País": ["Brasil", "China", "EUA", "Índia", "Alemanha"],
    "Continente": ["América", "Ásia", "América", "Ásia", "Europa"],
    "População": [214e6, 1448e6, 331e6, 1399e6, 83e6],
    "PIB": [1.46e12, 14.14e12, 21.04e12, 2.87e12, 3.85e12]
})

# Criando o gráfico de bolhas
fig = px.scatter(
     dados, x="PIB", y="População",
    size="População", color="Continente",
     hover_name="País", log_x=True, size_max=60,
    title="População e PIB por País"
)

# Salvando como HTML offline
fig.write_html("grafico_bolhas.html")

print("Gráfico salvo como 'grafico_bolhas.html'. Abra este arquivo em qualquer navegador.")