# ROW_NUMBER x RANK x DENSE_RANK no SQL

ROW_NUMBER, RANK ou DENSE_RANK? A diferença aparece no empate.

Imagine um ranking de vendas: Ana 950, Bruno 900, Carla 900, Davi 800.

- **ROW_NUMBER** → 1, 2, 3, 4: numera em sequência e nunca repete. No empate, quem fica em 2º não é garantido: inclua um critério de desempate no ORDER BY.
- **RANK** → 1, 2, 2, 4: os empatados recebem a mesma posição e o número seguinte é pulado.
- **DENSE_RANK** → 1, 2, 2, 3: os empatados ficam juntos e a sequência não tem buracos.

Com PARTITION BY dá para fazer o ranking dentro de cada grupo (por região, por mês...).

## Exemplo

```sql
SELECT
  nome,
  total,
  ROW_NUMBER() OVER (ORDER BY total DESC, nome) AS row_number,
  RANK()       OVER (ORDER BY total DESC)       AS rank,
  DENSE_RANK() OVER (ORDER BY total DESC)       AS dense_rank
FROM vendas;

-- nome  | total | row_number | rank | dense_rank
-- Ana   | 950   | 1          | 1    | 1
-- Bruno | 900   | 2          | 2    | 2
-- Carla | 900   | 3          | 2    | 2
-- Davi  | 800   | 4          | 4    | 3
```

Vídeo: `2026-12-14-sql-row-number-rank-dense-rank.mp4`

#SQL #AnaliseDeDados #Dados #FuncoesDeJanela #Estudos
