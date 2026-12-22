# Power BI / DAX: o que o CALCULATE faz de verdade

Se você está aprendendo DAX, entender o CALCULATE muda o jogo. 🧮

A ideia central: o CALCULATE muda o contexto de filtro ANTES de fazer a conta.

Exemplo com uma tabela Vendas:
• Total Vendas = SUM(Vendas[Valor]) → soma o que estiver filtrado no momento
• Vendas Sul = CALCULATE([Total Vendas], Vendas[Regiao] = "Sul") → aplica o filtro "Sul" e só depois soma

O detalhe que confunde: numa tabela com uma linha por região, a medida Vendas Sul mostra o mesmo valor em todas as linhas. Isso acontece porque o filtro do CALCULATE substitui o filtro de Região que vem da linha. Se a ideia for manter o filtro da linha, dá para usar KEEPFILTERS.

No vídeo eu mostro isso passo a passo.

Você já se pegou com um resultado "estranho" no CALCULATE? Conta aqui nos comentários!

#PowerBI #DAX #AnaliseDeDados #BusinessIntelligence

## Exemplo

```dax
-- Tabela Vendas: Sul 100 | Norte 150 | Sul 200 | Sudeste 300 | Norte 50

Total Vendas = SUM ( Vendas[Valor] )          -- 800 sem filtro

Vendas Sul =
CALCULATE (
    [Total Vendas],
    Vendas[Regiao] = "Sul"                     -- 100 + 200 = 300
)

-- Numa tabela por Região, "Vendas Sul" mostra 300 em todas as linhas:
-- o filtro do CALCULATE substitui o filtro de Região da linha.

-- Para manter o filtro da linha (Sul = 300, demais = vazio):
Vendas Sul (mantendo filtro) =
CALCULATE (
    [Total Vendas],
    KEEPFILTERS ( Vendas[Regiao] = "Sul" )
)
```

Vídeo: `2026-12-22-powerbi-calculate-contexto-de-filtro.mp4`
