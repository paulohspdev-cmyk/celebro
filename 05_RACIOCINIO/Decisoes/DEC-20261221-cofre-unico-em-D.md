---
tipo: decisao
data: 2026-12-21
projeto: SEGUNDO_CEREBRO
status: substituida
decidido_por: Paulo
registrado_por: CLAUDE
tags:
  - decisao
origem: "Segundo_Cerebro/05_MEMORIA/01_DECISOES/DEC-20261221-cofre-unico-em-D.md"
migrado_em: 2027-01-01
maturidade: a_classificar
---

> [!note] Substituída: desde 2027-01-01 a memória única é o Celebro (`D:\celebro`, Git + GitHub); o cofre antigo foi movido e é somente leitura. Ver [[ARQUITETURA]] e [[DECISOES]].

# DEC-20261221-cofre-unico-em-D

## Contexto
Várias IAs precisam compartilhar a mesma memória.

## Decisão
Um único cofre em `D:\Segundo_Cerebro`, com Git local, para todas as IAs. O caminho sugerido antes (`Documents\Segundo_Cerebro`) foi descartado.

## Consequências
- Todas as integrações apontam para este caminho.
- O nome exibido do cofre no Obsidian é o nome da pasta, `Segundo_Cerebro`. O título "Segundo Cérebro — Paulo" aparece no painel [[Início]].

Projeto: [[Início]] · Registro mestre: [[DECISOES]]
