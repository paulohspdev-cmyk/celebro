---
tipo: hub
area: automacao
status: consolidado
fonte:
  - "conhecimento geral (inferência)"
confianca: media
criado: 2026-12-21
atualizado: 2026-12-21
tags:
  - wiki
  - automacao
origem: "Segundo_Cerebro/02_WIKI/06_AUTOMACAO/02_IHM/IHM.md"
migrado_em: 2027-01-01
maturidade: a_classificar
---

# IHM

Interface homem-máquina.

## Kinco DTools V4.5
- Projetos `.dpj`, telas `.whe`, pacote `.pkgx`/`.hmi`.
- Registros internos: LW (words) e LB (bits). Endereço PLCID 65534 = local (inferência).
- Macros em C chamadas por Timer. Ver [[KINCO - Padrões de macros C (DTools)]].
- Receitas práticas: [[KINCO - Receitas DTools V4.5]].

## Princípios de tela (Paulo)
- Sem dado confiável, mostrar traços e unidade.
- Prioridade de estados: falha > comunicação perdida > dados inválidos > parada > partida > operação.
