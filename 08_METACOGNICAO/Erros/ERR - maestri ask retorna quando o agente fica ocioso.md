---
tipo: erro_solucao
status: contornado
atualizado: 2026-12-28
fonte:
  - "PILOTO_FLUXO_COMPLETO_2026-12-28 (cofre antigo, não migrado: `07_INTEGRACAO_IA/MAESTRI/08_TESTES_E_EVIDENCIAS/PILOTO_FLUXO_COMPLETO_2026-12-28.md`)"
confianca: alta
tags:
  - maestri
origem: "Segundo_Cerebro/02_WIKI/07_ERROS_E_SOLUCOES/ERR - maestri ask retorna quando o agente fica ocioso.md"
migrado_em: 2027-01-01
maturidade: a_classificar
---

# ERR: `maestri ask` retorna quando o agente fica ocioso, não quando termina

- **Sintoma:** `maestri ask --batch` voltou em cerca de 10 s com o conteúdo da tela, com agentes ainda trabalhando. As respostas reais chegaram depois, como mensagens novas no terminal do Maestro.
- **Causa:** comportamento do Maestri 0.35.7. A própria skill diz que o ask "returns as soon as the other agent finishes", mas o Codex e o agy têm pausas que parecem ociosidade. Isto é *inferência* a partir do piloto.
- **Contorno adotado:**
  1. o estado verdadeiro está sempre no arquivo EP-TAREFA;
  2. o agente executa a linha de retorno (`maestri ask "CLAUDE_MAESTRO" "..."`), que chega como nova mensagem;
  3. o Maestro **não** faz laço de `sleep`: espera a linha ou usa `maestri check`. Isso está na role do Maestro.
- **Como reproduzir:** batch com tarefas de mais de 1 min para agentes Codex.
- **Versão:** Maestri 0.35.7 (CLI `0c04e9a1`).
- **Descoberto por:** CLAUDE_MAESTRO, no piloto de 2026-12-28.

Relacionado: [[ERR - Codex escreve o retorno maestri ask em vez de executar]] · PROTOCOLO_COMUNICACAO_EP_MAESTRI (cofre antigo, não migrado: `07_INTEGRACAO_IA/MAESTRI/05_COMUNICACAO/PROTOCOLO_COMUNICACAO_EP_MAESTRI.md`)
