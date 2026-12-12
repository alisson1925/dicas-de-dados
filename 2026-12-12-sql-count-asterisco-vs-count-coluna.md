# COUNT(*) x COUNT(coluna) no SQL

COUNT(*) e COUNT(coluna) dão o mesmo resultado? Nem sempre! 🤔

Imagine uma tabela de clientes com 5 linhas, onde 2 clientes não têm e-mail cadastrado (NULL):

👉 SELECT COUNT(*) FROM clientes; → 5
Conta TODAS as linhas, mesmo as que têm NULL.

👉 SELECT COUNT(email) FROM clientes; → 3
Conta só os valores preenchidos. O NULL fica de fora!

Dica extra: SUM e AVG também ignoram NULL. Por isso, um AVG pode mudar bastante dependendo de como os valores vazios são tratados.

Na prática: use COUNT(*) para saber quantos registros existem e COUNT(coluna) para saber quantos têm aquela informação preenchida. A diferença entre os dois já mostra quantos dados estão faltando.

Você já levou um susto com NULL em alguma consulta? Conta aqui nos comentários! 👇

#SQL #DicasDeDados #AnaliseDeDados #BancoDeDados #NULL

## Exemplo

```sql
-- tabela clientes: 5 linhas, 2 com email NULL
SELECT
  COUNT(*)               AS total_linhas,     -- 5
  COUNT(email)           AS com_email,        -- 3
  COUNT(*) - COUNT(email) AS sem_email        -- 2
FROM clientes;
```

🎬 Vídeo: [2026-12-12-count-asterisco-vs-count-coluna.mp4](2026-12-12-count-asterisco-vs-count-coluna.mp4)
