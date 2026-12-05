# Exemplo com pandas e biblioteca plotly

import pandas as pd
import plotly.express as px

df = pd.read_csv("base_dados/vendas_industriais_500.csv")

# Criando o gráfico de barras com a biblioteca Plotly

# cria um agrupamento de valores do faturamento dos produtos e realiza a soma
dados = df.groupby("produto",as_index=False)["faturamento_rs"].sum() 

# cria a variavel figura para armazenar o gráfico
fig = px.bar(dados,x="produto",y="faturamento_rs",color ="produto", title = "Faturamento total por produto",
             text_auto = True)
fig.show()
