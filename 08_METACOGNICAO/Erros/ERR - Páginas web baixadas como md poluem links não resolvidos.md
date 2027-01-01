---
tipo: erro_solucao
status: resolvido
projeto: SEGUNDO_CEREBRO
fonte:
  - "ocorrência CLAUDE 2026-12-28 (ingestão do manual RouterOS)"
confianca: alta
atualizado: 2026-12-28
tags:
  - erro_solucao
  - ingest
origem: "Segundo_Cerebro/02_WIKI/07_ERROS_E_SOLUCOES/ERR - Páginas web baixadas como md poluem links não resolvidos.md"
migrado_em: 2027-01-01
maturidade: a_classificar
---

# ERR: páginas web baixadas como .md poluem links não resolvidos

## Sintoma
Depois de baixar 30 páginas do manual da MikroTik em Markdown para `01_BRUTO`, `obsidian unresolved` passou de 2 para centenas de itens (`./docs/...`, `./img/...`).

## Causa
As páginas trazem links relativos ao site de origem. Com extensão `.md`, o Obsidian indexa esses links como notas inexistentes, o que também polui o grafo e o lint.

## Solução
Gravar as cópias brutas de sites com extensão `.txt` (conteúdo idêntico, hash no manifesto). O resumo legível fica na nota `FONTE - ...`.

## Como evitar
Na ingestão de páginas web, salvar como `.txt` (ou PDF) e conferir `obsidian unresolved` antes e depois.
