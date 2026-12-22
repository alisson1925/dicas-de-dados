# Pandas: groupby para resumir dados

![Capa](2026-12-22-pandas-groupby-1.png)

Já precisou responder "quanto cada loja vendeu?" numa planilha com milhares de linhas? No Pandas, quem resolve é o groupby.

A ideia tem 3 passos: dividir as linhas em grupos (por loja), aplicar uma conta em cada grupo (soma, média, contagem) e combinar tudo numa tabela final.

👉 df.groupby('loja')['valor'].sum() devolve uma linha por loja.
👉 Com .agg() dá para calcular várias métricas de uma vez e já dar nome às colunas.
👉 .reset_index() transforma a chave do grupo de volta em coluna normal.

Atenção: linhas com a chave vazia (NaN) somem do resultado por padrão. Se quiser enxergá-las, use dropna=False.

Quem vem do SQL vai reconhecer: é o nosso velho GROUP BY.

Você usa mais groupby no Pandas ou tabela dinâmica no Excel? Conta aqui nos comentários!

#Python #Pandas #AnaliseDeDados #DataAnalytics #Dados

## Exemplo

```python
import pandas as pd

df = pd.DataFrame({
    "loja":    ["SP", "RJ", "SP", "RJ", "SP"],
    "produto": ["Caderno", "Caneta", "Caneta", "Mochila", "Lápis"],
    "valor":   [100, 40, 50, 200, 30],
})

# Uma métrica
df.groupby("loja")["valor"].sum()
# RJ    240
# SP    180

# Várias métricas com nomes
resumo = (df.groupby("loja")
            .agg(total=("valor", "sum"),
                 media=("valor", "mean"),
                 qtd=("valor", "count"))
            .reset_index())
#   loja  total  media  qtd
# 0   RJ    240  120.0    2
# 1   SP    180   60.0    3

# Em SQL:
# SELECT loja, SUM(valor) AS total, AVG(valor) AS media, COUNT(valor) AS qtd
# FROM vendas GROUP BY loja;
```

![Exemplo](2026-12-22-pandas-groupby-2.png)
![Várias métricas](2026-12-22-pandas-groupby-3.png)
