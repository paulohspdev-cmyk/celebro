---
tipo: procedimento
area: segundo_cerebro
versao: 1.0
atualizado: 2026-12-21
fonte:
  - "Segundo Cérebro"
tags:
  - procedimento
origem: "Segundo_Cerebro/02_WIKI/08_PROCEDIMENTOS/PROC - Ingestão de fonte (INGEST).md"
migrado_em: 2027-01-01
maturidade: a_classificar
---

# PROC - Ingestão de fonte (INGEST)

1. Salve o original em `01_BRUTO/<subpasta>` (ou `06_BIBLIOTECA` se for manual). Não edite o original.
2. Crie `02_WIKI/09_FONTES/FONTE - <título>.md` (modelo `TPL_FONTE`) com resumo, pontos-chave e páginas afetadas.
3. Atualize ou crie as páginas de conceito, equipamento, entidade e projeto. Cite a fonte no frontmatter `fonte:`.
4. Se encontrar contradição: callout `> [!contradicao]` na página e uma linha em CONFLITOS (cofre antigo, não migrado: `07_INTEGRACAO_IA/11_CONFLITOS/CONFLITOS.md`).
5. Acrescente uma linha ao [[index]] e uma entrada ao [[log]]: `## [AAAA-MM-DD] ingest | <título>`.
6. Faça o commit Git.
