---
tipo: decisao
data: 2026-12-22
projeto: SEGUNDO_CEREBRO
status: vigente_atualizada
decidido_por: Paulo
registrado_por: CLAUDE
tags:
  - decisao
  - mcp
origem: "Segundo_Cerebro/05_MEMORIA/01_DECISOES/DEC-20261222-mcp-filesystem-local-stdio.md"
migrado_em: 2027-01-01
maturidade: a_classificar
---

> [!note] Atualizada em 2027-01-02: o mesmo servidor (stdio, `--confine-roots`) agora aponta para `D:\celebro` (+ `D:\celebro_acervo` só leitura), com `.git`, `.obsidian`, `10_INFRA` e `11_ARQUIVO` só leitura. Fonte da configuração (comentada): `C:\Users\paulo\AppData\Local\segundo-cerebro-mcp\segundo-cerebro-mcp.cmd`; teste: `D:\celebro_infra\testes\mcp_smoke.py`. Ver também [[ARQUITETURA]].

# DEC-20261222-mcp-filesystem-local-stdio

## Decisão
- Como o Obsidian não tem servidor MCP oficial, o cofre é exposto às IAs pelo servidor oficial do projeto MCP, `@modelcontextprotocol/server-filesystem` 2.5.0, num lançador único.
- O servidor fica **restrito a `D:\Segundo_Cerebro`**, roda **só por stdio** (sem porta), com `--confine-roots` e com `.git`, `.obsidian`, `01_BRUTO` e `06_BIBLIOTECA` em somente leitura. Exclusões exigem confirmação.
- O MCP complementa o acesso direto e as instruções globais, sem substituí-los.
- ChatGPT Web: ver [[DEC-20261222-chatgpt-web-secure-mcp-tunnel]]. Endpoint HTTPS público está descartado.

Detalhes: ARQUITETURA_MCP (cofre antigo, não migrado: `07_INTEGRACAO_IA/00_CENTRAL/ARQUITETURA_MCP.md`) · Registro mestre: [[DECISOES]]
