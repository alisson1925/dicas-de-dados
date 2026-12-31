# Excel: 3 funções para quando o PROCV não encontra o código

O código está na tabela, mas pode ter um espaço escondido no fim. Para o PROCV, "PC-07" e "PC-07 " são textos diferentes.

1. `NÚM.CARACT` conta os caracteres. "PC-07" deve dar 5. Se der 6, sobrou algo na célula.
2. `ARRUMAR` tira os espaços do começo e do fim, e os repetidos no meio.
3. `SUBSTITUIR` com `CARACT(160)` troca o espaço especial, comum em texto copiado da web, que o `ARRUMAR` não tira.

## Exemplo (dados fictícios)

Cadastro com uma máquina: `PC-07`, setor Financeiro (colunas F e G). Na coluna A, o mesmo código escrito de 3 jeitos.

| Célula | Conteúdo | NÚM.CARACT | PROCV direto | Com ARRUMAR | Com SUBSTITUIR e ARRUMAR |
|---|---|---|---|---|---|
| A2 | `PC-07` | 5 | encontra | encontra | encontra |
| A3 | `PC-07` + espaço comum | 6 | não encontra | encontra | encontra |
| A4 | `PC-07` + espaço especial (160) | 6 | não encontra | não encontra | encontra |

```excel
=NÚM.CARACT(A2)

=ARRUMAR(SUBSTITUIR(A2;CARACT(160);" "))

=PROCV(ARRUMAR(SUBSTITUIR(A2;CARACT(160);" "));$F$2:$G$2;2;FALSO)
```

Se o espaço escondido estiver no cadastro, limpe também a coluna de lá.
