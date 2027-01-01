---
tipo: procedimento
area: automacao
versao: 1.0
atualizado: 2026-12-21
fonte:
  - "racao/IHM_RACAO/SEGUNDO_CEREBRO/04_DTOOLS_COMO_FAZER.md"
tags:
  - procedimento
origem: "Segundo_Cerebro/02_WIKI/08_PROCEDIMENTOS/PROC - Compile All e verificação da macro no DTools.md"
migrado_em: 2027-01-01
maturidade: a_classificar
---

# PROC - Compile All e verificação da macro no DTools

## Passos
1. Tools → **Compile All**. Esperado: 0 erros, 0 avisos.
2. Confira a data e hora de `tar\HMI0\<macro>.dll`. Ela deve ser posterior à edição.
3. Capture a tela como evidência (`EVIDENCIAS\capturas\NN_compile_all_*.png`).
4. Simulação: F5 → KHSimulator → Simulate. Confira o `.pkg` em File Path. A macro começa de 15 a 25 s depois.
