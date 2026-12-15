# Outliers com o método IQR

Um único valor pode bagunçar toda a sua análise. 📦

Imagine o prazo de entrega de 9 pedidos: 2, 3, 3, 4, 4, 5, 5, 6 e 30 dias. A média dá 6,9 dias, mas a mediana é 4. Quem puxou tudo pra cima foi o 30.

Um jeito simples de identificar outliers é o método IQR:
1️⃣ Q1 (25%) = 3 e Q3 (75%) = 5
2️⃣ IQR = Q3 − Q1 = 2
3️⃣ Limites: Q1 − 1,5×IQR = 0 e Q3 + 1,5×IQR = 8
4️⃣ Tudo fora de 0 a 8 é outlier → só o 30

⚠️ Outlier não é erro automaticamente. Pode ser digitação, mas também pode ser um caso real (uma greve, uma entrega para outra região). Investigue antes de apagar.

No carrossel tem o passo a passo e o código em Pandas.

Você costuma remover, corrigir ou manter os outliers? Conta aqui nos comentários! 👇

#Estatistica #AnaliseDeDados #Python #Pandas #Dados

## Exemplo

```python
import pandas as pd

df = pd.DataFrame({'dias': [2, 3, 3, 4, 4, 5, 5, 6, 30]})

q1, q3 = df['dias'].quantile([0.25, 0.75])   # 3.0 e 5.0
iqr = q3 - q1                                # 2.0
inf = q1 - 1.5 * iqr                         # 0.0
sup = q3 + 1.5 * iqr                         # 8.0

fora = df[(df['dias'] < inf) | (df['dias'] > sup)]
print(fora)   # só a linha com 30 dias

print(df['dias'].mean())    # 6.89
print(df['dias'].median())  # 4.0
```

> Observação: ferramentas diferentes podem calcular quartis com métodos diferentes (o Pandas usa interpolação linear por padrão, igual ao QUARTIL.INC do Excel), então os limites podem variar um pouco.

Imagens: `2026-12-15-estatistica-outliers-iqr-1.png` a `-3.png`
