# Checklist: conferir um merge no Pandas

5 chamados entraram no merge do Pandas e 7 saíram.

Nenhum erro na tela. O motivo: uma máquina aparecia duas vezes no cadastro, e cada chamado dela foi duplicado.

Checklist para conferir um merge (exemplo com dados fictícios):

☐ A chave se repete no cadastro?
`maquinas["maquina"].duplicated().sum()`

☐ O total de linhas mudou?
Compare `len()` antes e depois.

☐ Algum chamado ficou sem par?
Use `indicator=True` e procure `left_only`.

☐ Quer que o Pandas barre o problema?
Use `validate="many_to_one"`: ele gera erro se a chave repetir no cadastro.

Sem isso, o relatório pode mostrar mais chamados do que realmente existem.

Qual conferência você faz primeiro depois de juntar duas tabelas?

## Exemplo (dados fictícios)

```python
import pandas as pd

chamados = pd.DataFrame({
    "id": [1, 2, 3, 4, 5],
    "maquina": ["PC01", "PC02", "PC02", "PC03", "PC09"],
})
maquinas = pd.DataFrame({
    "maquina": ["PC01", "PC02", "PC02", "PC03"],
    "setor": ["RH", "Vendas", "Compras", "TI"],
})

# 1. A chave se repete no cadastro?
print(maquinas["maquina"].duplicated().sum())  # 1

# 2. O total de linhas mudou?
r = chamados.merge(maquinas, on="maquina", how="left", indicator=True)
print(len(chamados), len(r))  # 5 7

# 3. Algum chamado ficou sem par?
print(r[r["_merge"] == "left_only"])  # id 5, PC09

# 4. Barrar o problema
try:
    chamados.merge(maquinas, on="maquina", how="left", validate="many_to_one")
except pd.errors.MergeError as e:
    print("MergeError:", e)
```
