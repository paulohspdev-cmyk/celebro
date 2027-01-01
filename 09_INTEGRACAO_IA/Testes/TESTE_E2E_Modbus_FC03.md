---
tipo: conhecimento
status: ativo
maturidade: revisado
atualizado: 2027-01-01
autor: CLAUDE
fontes:
  - "Modbus Application Protocol Specification V1.1b3, modbus.org (acesso 2027-01-01)"
licenca: "conteúdo próprio; especificação citada por referência"
revisado_por: [CODEX]
teste_e2e: true
---

# TESTE E2E — Modbus função 03 (Read Holding Registers)

> [!note] Nota de teste de ponta a ponta entre IAs (conteúdo técnico público, não confidencial).

- Código de função **0x03** lê de 1 a **125** holding registers contíguos (16 bits cada).
- Requisição (PDU): código de função (1 byte) + endereço inicial (2 bytes) + quantidade de registradores (2 bytes).
- Resposta (PDU): código de função (1 byte) + contagem de bytes (1 byte, = 2 × N) + valores dos registradores.
- Resposta de exceção: código de função **0x83** + código de exceção (ex.: 0x02 = endereço inválido).
- O endereço no PDU começa em 0; a notação "40001" é convenção de documentação, não parte do protocolo.

## Revisão
CODEX aprovou as cinco afirmações sem correções. Ver [[2027-01-01_CODEX_revisao_teste_e2e]].
