# Estatística: correlação não é causalidade

![Capa](2026-12-23-estatistica-correlacao-vs-causalidade-1.png)

Vendas de sorvete e de protetor solar sobem juntas. Então sorvete faz vender protetor? Claro que não! 😄

Esse é o clássico "correlação não é causalidade". As duas variáveis andam juntas porque existe um terceiro fator influenciando ambas: o calor. É a chamada variável de confusão.

Antes de concluir que "X causa Y", vale perguntar:
👉 Existe um terceiro fator por trás?
👉 A causa acontece antes do efeito?
👉 Pode ser coincidência por poucos dados?
👉 Dá para testar com um experimento ou teste A/B?

No Pandas, df['a'].corr(df['b']) mostra o quanto duas colunas andam juntas (de -1 a 1). Ótimo ponto de partida, mas é só isso: um ponto de partida.

Qual a correlação mais estranha que você já viu num gráfico? Conta aqui nos comentários!

#Estatistica #AnaliseDeDados #Dados #Python #DataAnalytics

## Exemplo

```python
import pandas as pd

# Dados fictícios: 8 meses
df = pd.DataFrame({
    "temperatura": [18, 20, 22, 25, 27, 30, 32, 34],
    "sorvete":     [120, 135, 160, 190, 210, 250, 270, 300],
    "protetor":    [40, 48, 50, 62, 70, 78, 88, 95],
})

df["sorvete"].corr(df["protetor"])   # 0.99 (Pearson, vai de -1 a 1)

df.corr().round(2)
# As três colunas têm correlação ~1 entre si.
# A temperatura (calor) explica as duas vendas:
# sorvete e protetor andam juntos, mas um não causa o outro.
```

![Variável de confusão](2026-12-23-estatistica-correlacao-vs-causalidade-2.png)
![Checklist](2026-12-23-estatistica-correlacao-vs-causalidade-3.png)
