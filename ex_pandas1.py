import pandas as pd

dataframe = pd.DataFrame()
venda = {'data': ['15/02/2021', '16/02/2021'],
         'valor': [500, 300],
         'produto': ['feijao', 'arroz'],
         'qtde': [50, 70],
}
vendas_df = pd.DataFrame(venda)

print(vendas_df)

vendas_df = pd.read_excel("Arquivos - Introdução ao Pandas/Vendas.xlsx")
print(vendas_df)

print(vendas_df.head(10))
print(vendas_df.shape)
print(vendas_df.describe())

produto = vendas_df[['Produto', 'ID Loja']]
print(produto)