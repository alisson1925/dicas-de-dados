# LEFT JOIN com filtro no WHERE

As máquinas sem chamado aberto sumiram do relatório.

A ideia era listar todas as máquinas do suporte, até as que têm zero chamados abertos. Por isso, LEFT JOIN.

Mas o filtro ficou no WHERE:
WHERE c.status = 'Aberto'

Máquina sem chamado fica com status NULL. O WHERE descarta essa linha, e o LEFT JOIN passa a se comportar como INNER JOIN.

A correção é levar o filtro para o ON:
ON c.maquina = m.maquina
AND c.status = 'Aberto'

Em uma base fictícia com 5 máquinas:
Filtro no WHERE: 2 máquinas
Filtro no ON: 5 máquinas, 3 delas com zero

Para o zero aparecer, conte o id do chamado: COUNT(id). O COUNT(*) mostraria 1.

Depois de um LEFT JOIN, como você confere se nenhuma linha sumiu?

#SQL #AnaliseDeDados #QualidadeDeDados #SuporteDeTI

## Exemplo (dados fictícios, executado no SQLite)

```sql
CREATE TABLE maquinas (maquina TEXT);
CREATE TABLE chamados (id INTEGER, maquina TEXT, status TEXT);

INSERT INTO maquinas VALUES
  ('PC-01'), ('PC-02'), ('PC-03'), ('PC-04'), ('PC-05');
INSERT INTO chamados VALUES
  (1, 'PC-01', 'Aberto'), (2, 'PC-01', 'Aberto'),
  (3, 'PC-02', 'Aberto'), (4, 'PC-03', 'Fechado');

-- Filtro no WHERE: só PC-01 (2) e PC-02 (1)
SELECT m.maquina, COUNT(c.id) AS abertos
FROM maquinas m
LEFT JOIN chamados c
  ON c.maquina = m.maquina
WHERE c.status = 'Aberto'
GROUP BY m.maquina
ORDER BY m.maquina;

-- Filtro no ON: PC-01 (2), PC-02 (1), PC-03 (0), PC-04 (0), PC-05 (0)
SELECT m.maquina, COUNT(c.id) AS abertos
FROM maquinas m
LEFT JOIN chamados c
  ON c.maquina = m.maquina
  AND c.status = 'Aberto'
GROUP BY m.maquina
ORDER BY m.maquina;
```
