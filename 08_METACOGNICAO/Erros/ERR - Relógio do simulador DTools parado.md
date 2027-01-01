---
tipo: erro_solucao
data: 2026-12-21
projeto: SISTEMA_DE_RACAO
equipamento: Kinco DTools V4.5
status: resolvido
fonte:
  - "racao/IHM_RACAO/SEGUNDO_CEREBRO/07_LICOES.md"
tags:
  - erro
origem: "Segundo_Cerebro/02_WIKI/07_ERROS_E_SOLUCOES/ERR - Relógio do simulador DTools parado.md"
migrado_em: 2027-01-01
maturidade: a_classificar
---

# ERR - Relógio do simulador DTools parado

## Sintoma
O perfil de demonstração nunca carregava. Temporizações baseadas no relógio não andavam.
## Causa raiz
O relógio LW9010–9017 não avança no KHSimulator.
## Solução
Use o tick do Timer (1×100 ms) como base de tempo dentro da macro.
