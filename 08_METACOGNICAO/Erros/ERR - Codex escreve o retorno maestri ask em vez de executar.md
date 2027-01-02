---
tipo: erro_solucao
status: resolvido
atualizado: 2026-12-28
fonte:
  - "PILOTO_FLUXO_COMPLETO_2026-12-28 (cofre antigo, não migrado: `07_INTEGRACAO_IA/MAESTRI/08_TESTES_E_EVIDENCIAS/PILOTO_FLUXO_COMPLETO_2026-12-28.md`)"
  - "TESTES_EP_MAESTRI_1_0 (cofre antigo, não migrado: `07_INTEGRACAO_IA/MAESTRI/08_TESTES_E_EVIDENCIAS/TESTES_EP_MAESTRI_1_0.md`)"
confianca: alta
tags:
  - maestri
  - codex
origem: "Segundo_Cerebro/02_WIKI/07_ERROS_E_SOLUCOES/ERR - Codex escreve o retorno maestri ask em vez de executar.md"
migrado_em: 2027-01-01
maturidade: a_classificar
---

# ERR: Codex escreve o retorno `maestri ask` em vez de executar

- **Sintoma:** no piloto EP MAESTRI, o CODEX_REVISOR terminou a tarefa e mostrou a linha `maestri ask "CLAUDE_MAESTRO" "..."` como texto da resposta. O Maestro nunca recebeu o retorno.
- **Causa comprovada:** o agente admitiu, ao ser perguntado: "Só escrevi a linha maestri ask. Não executei o comando." A role dizia "responda ao Maestro com UMA linha: `maestri ask ...`", e o Codex leu isso como formato de resposta. O canal em si funcionava: `maestri list` executou normalmente, graças à regra `prefix_rule(pattern=["maestri"])` em `~/.codex/rules/default.rules`.
- **Solução:** a role passou a dizer "EXECUTE DE FATO no shell (não basta escrever a linha na resposta) o comando de retorno". Retestado às 22:11: o CODEX_CONSELHEIRO executou e a mensagem chegou ao Maestro.
- **Como reproduzir:** role com o comando em crase, sem verbo imperativo de execução.
- **Como evitar:** em qualquer role, escreva "execute no shell"; confira a recepção com `maestri check` no destinatário.
- **Tecnologia e versão:** Codex CLI 0.179.0 (GPT-6.2 Sol / 6.3 Astra), Maestri 0.35.7.
- **Descoberto por:** CLAUDE (agente de configuração) com o CLAUDE_MAESTRO, em 2026-12-28.

Relacionado: PROTOCOLO_COMUNICACAO_EP_MAESTRI (cofre antigo, não migrado: `07_INTEGRACAO_IA/MAESTRI/05_COMUNICACAO/PROTOCOLO_COMUNICACAO_EP_MAESTRI.md`)
