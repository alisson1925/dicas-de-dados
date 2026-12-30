# SQL: LAG para medir os dias entre um chamado e outro

Em quantos dias a mesma máquina volta ao suporte?

Contar chamados por máquina não responde isso. O `LAG` responde, porque traz para a linha atual um valor da linha anterior.

1. Busque a abertura anterior de cada máquina com `LAG`.
2. Subtraia as duas datas. A função muda conforme o banco.
3. Filtre os retornos em até 7 dias em uma CTE, porque o `WHERE` não aceita `LAG` direto.

## Exemplo (dados fictícios, testado no SQLite)

```sql
CREATE TABLE chamados (id INTEGER, maquina TEXT, abertura TEXT);

INSERT INTO chamados VALUES
  (1, 'PC-07', '2026-12-01'),
  (2, 'PC-12', '2026-12-02'),
  (3, 'PC-07', '2026-12-04'),
  (4, 'PC-07', '2026-12-15'),
  (5, 'PC-12', '2026-12-22');

WITH historico AS (
  SELECT id, maquina, abertura,
         LAG(abertura) OVER (
           PARTITION BY maquina
           ORDER BY abertura
         ) AS anterior
  FROM chamados
)
SELECT id, maquina, abertura, anterior,
       CAST(julianday(abertura) - julianday(anterior) AS INTEGER) AS dias
FROM historico
ORDER BY maquina, abertura;
```

| id | maquina | abertura | anterior | dias |
|---|---|---|---|---|
| 1 | PC-07 | 2026-12-01 | NULL | NULL |
| 3 | PC-07 | 2026-12-04 | 2026-12-01 | 3 |
| 4 | PC-07 | 2026-12-15 | 2026-12-04 | 11 |
| 2 | PC-12 | 2026-12-02 | NULL | NULL |
| 5 | PC-12 | 2026-12-22 | 2026-12-02 | 20 |

Para ver só os retornos em até 7 dias, troque o `ORDER BY` final por:

```sql
WHERE julianday(abertura) - julianday(anterior) <= 7;
```

Resultado: só o chamado 3, do PC-07.

O primeiro chamado de cada máquina fica com `NULL`, porque não existe linha anterior.
