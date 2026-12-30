# Pandas: quando o dia vira mês na leitura da data

3 chamados de dezembro viraram março, maio e outubro no Pandas.

As datas vieram como texto, no padrão brasileiro (exemplo fictício):
03/12/2026, 05/12/2026 e 10/12/2026

O código era só este:
pd.to_datetime(df["abertura"])

Sem o formato, o Pandas leu o mês primeiro. E não deu erro, porque 3, 5 e 10 também são meses válidos.

A correção é informar o formato:
pd.to_datetime(df["abertura"], format="%d/%m/%Y")

Agora os 3 chamados ficam em dezembro.

Para conferir depois de converter:
df["abertura"].dt.month.value_counts()

Se aparecer um mês que não deveria estar no arquivo, desconfie da leitura.

Em que etapa você confere as datas de um arquivo novo?

#Python #Pandas #QualidadeDeDados #SuporteDeTI

## Exemplo (dados fictícios)

Executado com Pandas 2.2.3.

```python
import pandas as pd

df = pd.DataFrame({"abertura": ["03/12/2026", "05/12/2026", "10/12/2026"]})

errado = pd.to_datetime(df["abertura"])
print(errado.dt.month.tolist())  # [3, 5, 10]

certo = pd.to_datetime(df["abertura"], format="%d/%m/%Y")
print(certo.dt.month.tolist())   # [12, 12, 12]
```
