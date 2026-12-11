# Média x Mediana: qual usar para resumir os dados?

Média ou mediana: qual número usar para resumir seus dados? 📊

Imagine os salários de 5 pessoas: 2.000, 2.200, 2.500, 2.800 e 3.000.
➡️ Média = 2.500 | Mediana = 2.500. Tudo certo.

Agora troque o último por 30.000:
➡️ Média = 7.900 | Mediana = 2.500.

Um único valor extremo (outlier) puxou a média lá para cima, e ela deixou de representar a maioria do grupo. A mediana é o valor do meio com os dados ordenados, por isso quase não se mexe.

💡 Regra prática: dados equilibrados → média funciona bem. Dados com valores extremos (salários, preços, tempo de atendimento) → olhe também a mediana.

No Pandas dá para comparar rapidinho com .mean() e .median().

E você, já viu algum relatório onde a média enganava? Conta aqui nos comentários! 👇

#Estatistica #AnaliseDeDados #Python #Pandas #DicasDeDados

## Exemplo

```python
import pandas as pd

s = pd.Series([2000, 2200, 2500, 2800, 30000])
s.mean()    # 7900.0
s.median()  # 2500.0
```

Vídeo: `2026-12-11-media-vs-mediana.mp4`
