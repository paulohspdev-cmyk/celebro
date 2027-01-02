---
tipo: erro_solucao
status: resolvido
projeto: SEGUNDO_CEREBRO
fonte:
  - "medição CLAUDE 2026-12-28 (lint original × cópia corrigida)"
  - "reauditoria ANTIGRAVITY_PESQUISADOR 2026-12-29 (EP-TAREFA-000009)"
confianca: alta
atualizado: 2026-12-29
tags:
  - erro_solucao
  - lint
origem: "Segundo_Cerebro/02_WIKI/07_ERROS_E_SOLUCOES/ERR - Lint conta link com escape de tabela como quebrado.md"
migrado_em: 2027-01-01
maturidade: a_classificar
---

# ERR: lint conta link com escape de tabela como quebrado

## Sintoma
- **2026-12-28:** `manutencao_wiki.py` relatou 169 links quebrados, mas o próprio Obsidian (`obsidian unresolved`) acusou só 2.
- **2026-12-29 (`LINT_2026-12-29.md`, v1):** `manutencao_wiki.py` relatou 168 links quebrados; na triagem (EP-TAREFA-000005 (cofre antigo, não migrado: `07_INTEGRACAO_IA/08_FILA_DE_TAREFAS/EP-TAREFA-000005.md`)), **164** eram falsos positivos com `\` final por escape `\|` em tabelas (todos os alvos existem no cofre) e **4** eram exemplos literais (`[[X\|Y]]` 3x em `tx_20261228_171711_9b0353.md` e `[[X]]` 1x em `tx_20261228_200023_b054b1.md`). Nenhum link realmente quebrado em `02_WIKI/`.

## Causa
Dentro de tabelas Markdown, o alias precisa de escape: `[[NOTA\|alias]]`. A regex `LINK_RE` da v1 capturava o alvo como `NOTA\` (com a barra invertida), que não existe.

## Solução (aplicada na v2)
- **Versão corrigida:** `09_SISTEMA/SCRIPTS/manutencao_wiki.py` **v2** (contrato ESPEC_LINT_WIKI_V2 (cofre antigo, não migrado: `07_INTEGRACAO_IA/MAESTRI/ESPECIFICACOES/ESPEC_LINT_WIKI_V2.md`), implementado em EP-TAREFA-000006 (cofre antigo, não migrado: `07_INTEGRACAO_IA/08_FILA_DE_TAREFAS/EP-TAREFA-000006.md`) e aprovado na rodada 3 de EP-TAREFA-000008 (cofre antigo, não migrado: `07_INTEGRACAO_IA/08_FILA_DE_TAREFAS/EP-TAREFA-000008.md`)). A função `link_alvo()` remove escapes `\|`, `\#` e `\^` antes de extrair o alvo, ignorando também blocos cercados/inline e `.maestri/`.
- **Evidência:** reauditoria no cofre real em EP-TAREFA-000009 (cofre antigo, não migrado: `07_INTEGRACAO_IA/08_FILA_DE_TAREFAS/EP-TAREFA-000009.md`) (`09_SISTEMA/RELATORIOS/LINT_2026-12-29.md`): `links_quebrados` caiu de **168 para 4** (todos exemplos literais `[[X]]`/`[[X\|Y]]`), `duplicidades_nome` de **4 para 1** e `duplicidades_conteudo` de **7 para 0**.

## Como evitar
- Manter suíte de testes unitários cobrindo wikilinks com escape (`\|`, `\#`, `\^`) em tabelas, blocos de código (` ``` ` / `~~~`) e código inline.
- Validar contagens de links do script contra `obsidian unresolved` (CLI oficial) antes de concluir auditorias.
