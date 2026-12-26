# SQL: BETWEEN com data e hora perde o último dia

O relatório de novembro perdeu os chamados do dia 30.

O filtro parecia certo:  
`BETWEEN '2026-11-01' AND '2026-11-30'`

O problema: a coluna guarda data e hora. Sem hora no filtro, o limite final vira 30/11 à meia-noite. Um chamado aberto às 8h40 do dia 30 já fica de fora.

A correção é ir até antes do dia 1º do mês seguinte:  
`abertura >= '2026-11-01'`
`AND abertura < '2026-12-01'`

Exemplo fictício: 4 chamados em novembro, 2 deles no dia 30.

- `BETWEEN`: 2 chamados
- `>=` e `<`: 4 chamados

A consulta não dá erro, só entrega um número menor. Por isso vale conferir se o último dia do período aparece no resultado.

Como você filtra um mês inteiro no SQL?

#SQL #QualidadeDeDados #AnaliseDeDados #SuporteDeTI

## Exemplo

Dados fictícios. Testado em SQLite, que guarda a data como texto. Em bancos com tipo de data e hora (DATETIME, TIMESTAMP), o limite sem hora é lido como meia-noite, e o efeito é o mesmo.

```sql
CREATE TABLE chamados (id INTEGER, abertura TEXT);

INSERT INTO chamados VALUES
  (1, '2026-10-31 17:20:00'),
  (2, '2026-11-01 00:00:00'),
  (3, '2026-11-12 09:15:00'),
  (4, '2026-11-30 08:40:00'),
  (5, '2026-11-30 16:05:00'),
  (6, '2026-12-01 00:00:00');

-- Perde os chamados 4 e 5: retorna 2
SELECT COUNT(*) FROM chamados
WHERE abertura BETWEEN '2026-11-01' AND '2026-11-30';

-- Mês completo: retorna 4
SELECT COUNT(*) FROM chamados
WHERE abertura >= '2026-11-01'
  AND abertura < '2026-12-01';
```
