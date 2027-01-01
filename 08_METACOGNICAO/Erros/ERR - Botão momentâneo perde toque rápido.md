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
origem: "Segundo_Cerebro/02_WIKI/07_ERROS_E_SOLUCOES/ERR - Botão momentâneo perde toque rápido.md"
migrado_em: 2027-01-01
maturidade: a_classificar
---

# ERR - Botão momentâneo perde toque rápido

## Sintoma
Um toque rápido no botão − era perdido.
## Causa raiz
O botão momentâneo foi solto antes da leitura da macro, que roda a cada 100 ms.
## Solução
- Use um Bit State Switch do tipo **Set 1**: a macro consome o bit e o zera.
- Desmarque "Executed When The Button Is Released".
