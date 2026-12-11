# WHERE x HAVING no SQL

- **WHERE** filtra as linhas ANTES do agrupamento.
- **HAVING** filtra os grupos DEPOIS do GROUP BY.

Exemplo: total de vendas por vendedor em 2025, mostrando só quem passou de R$ 10 mil:

```sql
SELECT vendedor, SUM(valor) AS total
FROM vendas
WHERE ano = 2025
GROUP BY vendedor
HAVING SUM(valor) > 10000;
```

Colocar `SUM(valor) > 10000` no WHERE gera erro, porque a soma ainda não existe nessa etapa.

Ordem lógica de execução: FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY.
