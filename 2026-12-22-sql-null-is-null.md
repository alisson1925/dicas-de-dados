# SQL: por que `= NULL` não funciona (use IS NULL)

![Capa](2026-12-22-sql-null-is-null-1.png)
![Exemplo](2026-12-22-sql-null-is-null-2.png)
![Cuidados](2026-12-22-sql-null-is-null-3.png)

Já escreveu WHERE telefone = NULL e a consulta voltou vazia, mesmo tendo cliente sem telefone? Não é bug: é o jeito do SQL tratar o NULL.

NULL não é zero nem texto vazio. Ele significa "valor desconhecido". Por isso, comparar qualquer coisa com NULL usando = ou <> dá UNKNOWN (nem verdadeiro, nem falso), e o WHERE só mantém as linhas verdadeiras.

👉 Para achar os vazios: WHERE telefone IS NULL
👉 Para excluir: WHERE telefone IS NOT NULL
👉 Para exibir um valor padrão: COALESCE(telefone, 'sem tel.')

Outros cuidados: NULL + 10 resulta em NULL, e COUNT(coluna), SUM e AVG ignoram as linhas com NULL.

Qual "pegadinha" do NULL já te pegou? Conta aqui nos comentários!

#SQL #Dados #AnaliseDeDados #BancoDeDados

## Exemplo

```sql
-- clientes: Ana (9999-1111), Bruno (NULL), Carla (9999-3333)

SELECT nome FROM clientes WHERE telefone = NULL;      -- 0 linhas (UNKNOWN)
SELECT nome FROM clientes WHERE telefone IS NULL;     -- Bruno
SELECT nome FROM clientes WHERE telefone IS NOT NULL; -- Ana, Carla

-- Valor padrão no lugar do NULL
SELECT nome, COALESCE(telefone, 'sem tel.') AS telefone
FROM clientes;

-- Agregações ignoram NULL
SELECT COUNT(*)        AS total_linhas,   -- 3
       COUNT(telefone) AS com_telefone    -- 2
FROM clientes;
```
