---
tipo: decisao
data: 2026-12-22
projeto: SEGUNDO_CEREBRO
status: vigente
decidido_por: Paulo
registrado_por: CLAUDE
tags:
  - decisao
  - mcp
origem: "Segundo_Cerebro/05_MEMORIA/01_DECISOES/DEC-20261222-mcp-filesystem-local-stdio.md"
migrado_em: 2027-01-01
maturidade: a_classificar
---

# DEC-20261222-mcp-filesystem-local-stdio

## Decisão
- Como o Obsidian não tem servidor MCP oficial, o cofre é exposto às IAs pelo servidor oficial do projeto MCP, `@modelcontextprotocol/server-filesystem` 2.5.0, num lançador único.
- O servidor fica **restrito a `D:\Segundo_Cerebro`**, roda **só por stdio** (sem porta), com `--confine-roots` e com `.git`, `.obsidian`, `01_BRUTO` e `06_BIBLIOTECA` em somente leitura. Exclusões exigem confirmação.
- O MCP complementa o acesso direto e as instruções globais, sem substituí-los.
- ChatGPT Web: ver [[DEC-20261222-chatgpt-web-secure-mcp-tunnel]]. Endpoint HTTPS público está descartado.

Detalhes: [[ARQUITETURA_MCP]] · Registro mestre: [[DECISOES]]
