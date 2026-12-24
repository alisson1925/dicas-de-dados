# SQL: qual erro do log investigar primeiro?

Qual erro do log investigar primeiro? 3 passos em SQL.

O erro que mais aparece nem sempre é o que afeta mais gente. Uma única máquina pode repetir a mesma falha o dia todo.

Agrupe com GROUP BY erro e siga:

1. Conte as ocorrências
COUNT(*) AS vezes

2. Conte as máquinas afetadas
COUNT(DISTINCT maquina) AS maquinas

3. Ordene pelo alcance
ORDER BY maquinas DESC, vezes DESC

Em um log fictício:
Timeout: 6 vezes, 1 máquina
Disco cheio: 4 vezes, 4 máquinas

Pela contagem simples, o timeout vem primeiro. Pelo alcance, o disco cheio passa na frente.

O alcance não mede gravidade: um servidor parado pode ser mais urgente que os dois.

Para priorizar um erro, você olha primeiro a frequência ou o alcance?

#SQL #AnaliseDeDados #Dados #SuporteDeTI

## Exemplo (dados fictícios, testado no SQLite)

```sql
CREATE TABLE log (maquina TEXT, erro TEXT);

INSERT INTO log VALUES
  ('PC-01', 'Timeout'), ('PC-01', 'Timeout'), ('PC-01', 'Timeout'),
  ('PC-01', 'Timeout'), ('PC-01', 'Timeout'), ('PC-01', 'Timeout'),
  ('PC-02', 'Disco cheio'), ('PC-03', 'Disco cheio'),
  ('PC-04', 'Disco cheio'), ('PC-05', 'Disco cheio');

SELECT erro,
       COUNT(*) AS vezes,
       COUNT(DISTINCT maquina) AS maquinas
FROM log
GROUP BY erro
ORDER BY maquinas DESC, vezes DESC;
```

| erro | vezes | maquinas |
|---|---|---|
| Disco cheio | 4 | 4 |
| Timeout | 6 | 1 |
