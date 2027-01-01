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
origem: "Segundo_Cerebro/02_WIKI/07_ERROS_E_SOLUCOES/ERR - DTools F5 não recompila macro.md"
migrado_em: 2027-01-01
maturidade: a_classificar
---

# ERR - DTools F5 não recompila macro

## Sintoma
A macro alterada não entra em vigor na simulação.
## Causa raiz
O F5 não recompila um projeto "limpo" (sem alterações pendentes no editor).
## Solução
Tools → **Compile All**. Depois, confira a data de `tar\HMI0\*.dll`.
## Relacionados
[[KINCO - Receitas DTools V4.5]]
