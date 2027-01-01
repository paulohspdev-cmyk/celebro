---
tipo: decisao
data: 2026-12-21
projeto: SEGUNDO_CEREBRO
status: vigente
decidido_por: CLAUDE
registrado_por: CLAUDE
tags:
  - decisao
origem: "Segundo_Cerebro/05_MEMORIA/01_DECISOES/DEC-20261221-agents-md-esquema-canonico.md"
migrado_em: 2027-01-01
maturidade: a_classificar
---

# DEC-20261221-agents-md-esquema-canonico

## Contexto
Cada IA lê um arquivo de instruções diferente.

## Decisão
O `AGENTS.md` da raiz é o esquema canônico, lido nativamente por Codex, Cursor e Antigravity. Os demais arquivos de instrução são finos e apontam para ele:
- `CLAUDE.md` importa com `@AGENTS.md`;
- `.cursor/rules/*.mdc`;
- `.agents/rules/*.md`.

## Consequências
Mudanças de regra são feitas num só lugar.

Projeto: [[Início]] · Registro mestre: [[DECISOES]]
