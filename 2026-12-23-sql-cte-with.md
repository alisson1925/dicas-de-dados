# SQL: CTE (WITH) para deixar a consulta legível

Sua consulta SQL virou um labirinto de subconsultas? Conheça a CTE (WITH).

Uma CTE (Common Table Expression) é um "passo com nome" que você define antes da consulta principal e depois usa como se fosse uma tabela.

## Antes: subconsulta

```sql
SELECT cliente, total
FROM (
  SELECT cliente, SUM(valor) AS total
  FROM pedidos
  GROUP BY cliente
) t
WHERE total > 500;
```

## Depois: CTE

```sql
WITH totais AS (
  SELECT cliente, SUM(valor) AS total
  FROM pedidos
  GROUP BY cliente
)
SELECT cliente, total
FROM totais
WHERE total > 500;
```

Exemplo: se `totais` tiver Ana = 800, Bruno = 300 e Carla = 650, o resultado traz só Ana e Carla.

## Por que usar

- A consulta é lida de cima para baixo, passo a passo.
- Dá para encadear várias CTEs: `WITH a AS (...), b AS (...) SELECT ...`
- Fica mais fácil testar cada parte isoladamente.

**Atenção:** a CTE só existe durante aquela consulta. Ela não fica salva no banco como uma view.

E você, prefere subconsulta ou CTE?

#SQL #AnaliseDeDados #Dados #EstudandoDados

🎬 Vídeo: `2026-12-23-sql-cte-with.mp4`
