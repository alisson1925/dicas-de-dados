# Coluna calculada x Medida no Power BI (DAX)

No Power BI, as duas usam DAX e parecem fazer a mesma coisa, mas funcionam de jeitos bem diferentes.

📌 **Coluna calculada**: calcula linha a linha quando os dados são atualizados e o resultado fica salvo no modelo (ocupa memória). Use quando precisar do valor em cada linha, por exemplo para filtrar, segmentar ou usar no eixo de um gráfico.

📌 **Medida**: é calculada na hora, dentro do visual, respeitando os filtros aplicados. Não guarda um valor por linha. É o caminho para totais, médias e percentuais.

⚠️ A armadilha: criar "Margem %" como coluna e depois somar ou tirar a média no visual. Com os produtos A (100 de valor, 60 de custo) e B (300 de valor, 270 de custo), a soma dá 50% e a média dá 25%. O certo é (400 − 330) / 400 = 17,5%, e isso a medida calcula sozinha.

Regra de bolso: vai filtrar ou segmentar? Coluna. Vai somar ou calcular %? Medida.

Você já caiu nessa do percentual? Conta aqui nos comentários! 👇

#PowerBI #DAX #AnaliseDeDados #BusinessIntelligence

## Exemplo

```dax
-- Coluna calculada (tabela Vendas): calculada linha a linha
Lucro = Vendas[Valor] - Vendas[Custo]

-- Medida: calculada no contexto de filtro do visual
Total Vendas = SUM(Vendas[Valor])

-- Medida para percentual (o jeito certo)
Margem % = DIVIDE(SUM(Vendas[Lucro]), SUM(Vendas[Valor]))
```

| Produto | Valor | Custo | Margem % (coluna) |
|---|---|---|---|
| A | 100 | 60 | 40% |
| B | 300 | 270 | 10% |
| **Total** | **400** | **330** | soma 50% / média 25% ❌ → medida: **17,5%** ✅ |

Imagens: `2026-12-14-powerbi-coluna-calculada-vs-medida-1.png` a `-3.png`
