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
origem: "Segundo_Cerebro/05_MEMORIA/01_DECISOES/DEC-20261222-chatgpt-web-secure-mcp-tunnel.md"
migrado_em: 2027-01-01
maturidade: a_classificar
---

# DEC-20261222-chatgpt-web-secure-mcp-tunnel

## Decisão
- O ChatGPT Web acessa o cofre **só** pelo OpenAI Secure MCP Tunnel (saída HTTPS, sem porta pública), com o plugin "Segundo Cerebro Paulo".
- O servidor do ChatGPT Web é **separado** e mínimo: pesquisa, leitura, projetos, decisões, pendências e criação de registro de sessão. Sem exclusão, edição, comandos ou acesso fora do cofre.
- A credencial é uma chave restrita (Tunnels Read + Use), guardada com DPAPI fora do cofre. O túnel inicia no logon por tarefa agendada.
- Nenhuma cobrança foi autorizada.

Detalhes: ARQUITETURA_MCP (cofre antigo, não migrado: `07_INTEGRACAO_IA/00_CENTRAL/ARQUITETURA_MCP.md`) · Teste: TESTE_CHATGPT_WEB (cofre antigo, não migrado: `07_INTEGRACAO_IA/06_COMPARTILHADO/TESTE_CHATGPT_WEB.md`) · Registro mestre: [[DECISOES]]
