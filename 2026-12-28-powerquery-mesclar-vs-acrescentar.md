# Power Query: mesclar ou acrescentar consultas?

Mesclar ou acrescentar? No Power Query, uma pergunta resolve.

Você precisa de mais linhas ou de mais colunas?

Mais linhas: Acrescentar (Append)
Põe os chamados de dezembro embaixo dos de novembro.

Mais colunas: Mesclar (Merge)
Traz o setor de cada máquina do cadastro, por uma coluna em comum.

Exemplo fictício, com 3 chamados em novembro e 2 em dezembro:
Acrescentar os meses: 5 linhas
Mesclar com o cadastro: as mesmas 5 linhas, agora com o setor

O cuidado ao acrescentar: ele junta pelo nome da coluna, não pela posição. Se um mês usa "maquina" e o outro "equipamento", surgem duas colunas, com null nas linhas do outro mês.

O cuidado ao mesclar: máquina repetida no cadastro repete o chamado.

Qual desses dois erros aparece mais por aí?

#PowerQuery #PowerBI #Excel #AnaliseDeDados

## Exemplo

Dados fictícios. A mesma lógica em Python, para conferir as contagens:

```python
import pandas as pd

nov = pd.DataFrame({"id": [1, 2, 3], "maquina": ["PC-01", "PC-02", "PC-01"]})
dez = pd.DataFrame({"id": [4, 5], "maquina": ["PC-03", "PC-02"]})
cadastro = pd.DataFrame({
    "maquina": ["PC-01", "PC-02", "PC-03"],
    "setor": ["RH", "Vendas", "Estoque"],
})

# Acrescentar: mais linhas
chamados = pd.concat([nov, dez], ignore_index=True)
print(len(chamados))  # 5

# Mesclar: mais colunas
com_setor = chamados.merge(cadastro, on="maquina", how="left")
print(len(com_setor))  # 5

# Nome de coluna diferente: surgem duas colunas, com valores vazios
dez2 = dez.rename(columns={"maquina": "equipamento"})
print(pd.concat([nov, dez2], ignore_index=True))

# Máquina repetida no cadastro: o chamado se repete
repetido = pd.concat([cadastro, cadastro.head(1)], ignore_index=True)
print(len(chamados.merge(repetido, on="maquina", how="left")))  # 7
```

No Power Query, em linguagem M:

```
// Acrescentar
Table.Combine({Novembro, Dezembro})

// Mesclar e depois expandir a coluna "setor"
Table.NestedJoin(Chamados, {"maquina"}, Cadastro, {"maquina"}, "Cadastro", JoinKind.LeftOuter)
```

Referências: [Acrescentar consultas](https://learn.microsoft.com/pt-br/power-query/append-queries) e [Mesclar consultas](https://learn.microsoft.com/pt-br/power-query/merge-queries-overview), na documentação da Microsoft.
