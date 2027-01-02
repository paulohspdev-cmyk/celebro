---
tipo: decisao
status: provisoria
atualizado: 2026-12-29
tags:
  - decisao
  - ep_ia_bridge
origem: "Segundo_Cerebro/05_MEMORIA/01_DECISOES/DEC-20261229-executor-v3-congelado.md"
migrado_em: 2027-01-01
maturidade: a_classificar
---

# Executor v3 congelado; ponte ativa (v2) mantida

**Data:** 2026-12-29 · **Decisor provisório:** CLAUDE_MAESTRO (reversível pelo Paulo) · Projeto: EP-IA-BRIDGE.

## Contexto
Quatro auditorias independentes do CODEX_REVISOR reprovaram o v3 (EP-TAREFA-000026 (cofre antigo, não migrado: `07_INTEGRACAO_IA/08_FILA_DE_TAREFAS/EP-TAREFA-000026.md`), EP-TAREFA-000033 (cofre antigo, não migrado: `07_INTEGRACAO_IA/08_FILA_DE_TAREFAS/EP-TAREFA-000033.md`), EP-TAREFA-000038 (cofre antigo, não migrado: `07_INTEGRACAO_IA/08_FILA_DE_TAREFAS/EP-TAREFA-000038.md`), EP-TAREFA-000050 (cofre antigo, não migrado: `07_INTEGRACAO_IA/08_FILA_DE_TAREFAS/EP-TAREFA-000050.md`)). Na quarta restaram P0 (R2-01 homônimo libera tarefa filha sem produto; R2-11 erro serial aceito e necessidade de isolamento independente do desktop industrial) e P1 (R2-07 status opcional; R2-08 deduplicação). O R2-11 não se resolve só com código de guarda: título e nome de processo não provam o que está em foco.

## Decisão
1. Congelar o desenvolvimento do v3 na cópia `D:\EP_IA_BRIDGE_V3_DEV` e seus testes (nada apagado).
2. Manter a ponte ativa v2 intacta; o v3 NÃO é instalado.
3. Não abrir nova rodada sem a decisão do Paulo. Pontos de retomada: P0 e P1 do parecer em EP-TAREFA-000050 (cofre antigo, não migrado: `07_INTEGRACAO_IA/08_FILA_DE_TAREFAS/EP-TAREFA-000050.md`); isolamento independente do desktop (outro usuário/sessão ou máquina) para o R2-11.
4. O pedido original do Paulo (menos interrupções por limite de turnos) fica para uma correção pontual e mínima da v2, só com autorização local dele.

## Por que
Quatro rodadas sem fechar os críticos, com achados novos a cada ciclo; o risco do executor operar desktop com equipamento industrial é maior que o ganho. Reverter: reabrir EP-TAREFA-000047 (cofre antigo, não migrado: `07_INTEGRACAO_IA/08_FILA_DE_TAREFAS/EP-TAREFA-000047.md`) com o parecer.
