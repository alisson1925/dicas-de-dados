# Indicadores: média de porcentagens ou total sobre total?

70% ou 86% dos chamados no prazo? Depende da conta.

Exemplo fictício com duas filas:

- Acesso: 90 de 100 no prazo (90%)
- Rede: 5 de 10 no prazo (50%)

**Conta A: média das porcentagens**
(90 + 50) / 2 = 70%

**Conta B: total sobre total**
95 / 110 = 86,4%

A conta A dá o mesmo peso a uma fila de 10 e a uma de 100. A conta B dá o mesmo peso a cada chamado.

Para o indicador geral, prefira a B. E mostre as filas separadas, porque os 86% escondem os 50% da Rede.

## Exemplo (SQLite, dados fictícios)

Tabela `chamados(fila, no_prazo)`, em que `no_prazo` vale 1 ou 0.

```sql
-- Por fila: Acesso 90.0, Rede 50.0
SELECT fila, 100.0 * SUM(no_prazo) / COUNT(*) AS pct
FROM chamados
GROUP BY fila;

-- Conta A, média das porcentagens: 70.0
SELECT AVG(pct)
FROM (
  SELECT 100.0 * SUM(no_prazo) / COUNT(*) AS pct
  FROM chamados
  GROUP BY fila
) AS por_fila;

-- Conta B, total sobre total: 86.36
SELECT 100.0 * SUM(no_prazo) / COUNT(*) AS pct_geral
FROM chamados;
```
