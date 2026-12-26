# 3 funções do Pandas para checar uma coluna de categoria

3 funções do Pandas para checar uma coluna de categoria.

df['status'].unique() → mostra os valores que aparecem.
df['status'].nunique() → conta quantos valores diferentes existem.
df['status'].value_counts() → mostra quantas vezes cada um aparece.

Numa base fictícia de chamados com "Aberto", "aberto" e "ABERTO", o nunique() aponta 5 categorias, não 3. Cada grafia vira um grupo separado.

Padronizando com .str.lower() antes de contar, cai para 3. Sem isso, o relatório mostra a fila "Aberto" menor do que a real.

Você confere a grafia antes de contar categorias?

#Python #Pandas #QualidadeDeDados #AnaliseDeDados

## Exemplo (dados fictícios)

```python
import pandas as pd

dados = {
    "chamado": [1, 2, 3, 4, 5, 6, 7, 8],
    "status": ["Aberto", "aberto", "Fechado", "Fechado", "ABERTO", "Pendente", "Fechado", "aberto"],
}
df = pd.DataFrame(dados)

df["status"].unique()
# ['Aberto' 'aberto' 'Fechado' 'ABERTO' 'Pendente']

df["status"].nunique()
# 5

df["status"].value_counts()
# Fechado     3
# aberto      2
# Aberto      1
# ABERTO      1
# Pendente    1

# Padronizando a grafia antes de contar
df["status_padrao"] = df["status"].str.lower()
df["status_padrao"].nunique()
# 3

df["status_padrao"].value_counts()
# aberto      4
# fechado     3
# pendente    1
```
