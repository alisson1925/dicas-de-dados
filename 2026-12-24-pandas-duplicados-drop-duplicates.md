# Pandas: chamados duplicados com duplicated() e drop_duplicates()

![Imagem 1](2026-12-24-pandas-duplicados-drop-duplicates-1.png)
![Imagem 2](2026-12-24-pandas-duplicados-drop-duplicates-2.png)
![Imagem 3](2026-12-24-pandas-duplicados-drop-duplicates-3.png)

Chamado duplicado inflando o relatório de atendimento?

O erro comum: rodar df.drop_duplicates() e achar que resolveu. Ele só remove linhas 100% iguais. Como cada chamado tem id e horário próprios, nada sai da base.

O jeito certo é dizer o que define um duplicado, com subset:
chave = ["usuario", "problema"]
df[df.duplicated(chave, keep=False)] → mostra todos os pares para conferir
df.sort_values("abertura").drop_duplicates(chave, keep="first") → mantém o 1º aberto

Nos dados fictícios das imagens, 6 chamados viram 4.

Quando usar: antes de contar chamados, erros repetidos em logs ou cadastros. Confira os pares antes de apagar: às vezes o "duplicado" é um problema que voltou.

Na sua base, o que define um registro duplicado?

#Python #Pandas #QualidadeDeDados #AnaliseDeDados

## Exemplo

```python
import pandas as pd

# Dados fictícios de chamados
df = pd.DataFrame({
    "id":       [1, 2, 3, 4, 5, 6],
    "usuario":  ["ana", "bia", "ana", "caio", "bia", "ana"],
    "problema": ["VPN", "Impressora", "VPN", "E-mail", "Impressora", "Senha"],
    "abertura": ["08:02", "08:10", "08:05", "09:00", "08:40", "10:15"],
})

print(len(df.drop_duplicates()))  # 6 -> o id muda, nada é removido

chave = ["usuario", "problema"]
print(df[df.duplicated(subset=chave, keep=False)])  # confere antes

limpo = (df.sort_values("abertura")
           .drop_duplicates(subset=chave, keep="first"))
print(limpo.sort_values("id"))
print(len(limpo))
```

Saída: drop_duplicates() sem subset mantém 6 linhas; com subset=["usuario", "problema"] ficam 4 (ids 1, 2, 4 e 6).
