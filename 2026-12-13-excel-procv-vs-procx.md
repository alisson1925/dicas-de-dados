# PROCV x PROCX no Excel

PROCV ou PROCX?

Imagine uma planilha com Código, Produto e Preço. Você quer o CÓDIGO do produto "Mouse".

Com PROCV, não dá direto: ele só procura na 1ª coluna do intervalo e só devolve colunas à direita. Resultado: #N/D.

Com PROCX, você escolhe onde procurar e o que devolver. Outras vantagens:

- correspondência exata por padrão (no PROCV, esquecer o FALSO pode trazer resultado errado)
- 4º argumento para "não encontrado", sem precisar de SEERRO
- não quebra se você inserir colunas no meio

Disponível no Excel 365 e no Excel 2021 em diante.

## Exemplo

| A: Código | B: Produto | C: Preço |
|-----------|------------|----------|
| A10       | Teclado    | 120      |
| B22       | Mouse      | 60       |
| C35       | Monitor    | 900      |

```
=PROCV("Mouse";A2:C4;1;FALSO)                  → #N/D (procura "Mouse" na coluna A)
=PROCX("Mouse";B2:B4;A2:A4)                    → B22
=PROCX("Mousepad";B2:B4;A2:A4;"Não achei")     → Não achei
```

Vídeo: `2026-12-13-excel-procv-vs-procx.mp4`

#Excel #AnaliseDeDados #PROCX #Dados #Estudos
