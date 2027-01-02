---
tipo: indice
status: ativo
maturidade: revisado
atualizado: 2027-01-02
autor: CLAUDE
fontes: []
revisado_por: []
---

# Capacidades das IAs

Como cada IA acessa o Celebro. O estado reflete **este computador em 2027-01-01**. "Verificado" = testado de fato; "previsto" = configuração preparada, ainda sem teste.

| IA | Acesso | Lê o protocolo por | Escreve como | Estado |
|---|---|---|---|---|
| **Claude Code** (Maestri) | clone local `D:\celebro` | `CLAUDE.md` → [[AGENTS]] | `celebro.py` (trava + commit `CLAUDE:`) | verificado |
| **Codex CLI** | clone local | `AGENTS.md` (nativo) | `celebro.py` (commit `CODEX:`) | ver teste E2E em [[ESTADO_ATUAL]] |
| **Cursor** | clone local (editor/agente) | `.cursor/rules/celebro.mdc` → `AGENTS.md` | `celebro.py` (commit `CURSOR:`) | previsto; MCP em `~/.cursor/mcp.json` repontado; teste pela interface pendente |
| **Antigravity** | clone local | `AGENTS.md` / `GEMINI.md` | `celebro.py` (commit `ANTIGRAVITY:`) | **testado 2027-01-02** (agy -p: protocolo global `~/.gemini/GEMINI.md`, leitura por MCP, busca) |
| **Grok Build** | clone local | `AGENTS.md` | `celebro.py` (commit `GROK:`) | **testado 2027-01-02** (grok -p: regra global `~/.grok/rules`, MCP registrado, busca) |
| **ChatGPT Web** | GitHub (conector GitHub do ChatGPT) | `AGENTS.md` no repositório | **somente por pull request** (não tem trava local; nunca direto na `main`) | previsto; depende de Paulo autorizar o conector |
| **Maestri** | canvas coordena os agentes locais acima | — | cada agente usa sua própria identidade | verificado (canvas ativo) |
| **Paulo** | Obsidian + Git | [[Início]] | `celebro.py salvar --ia PAULO` | — |

## Regras de convivência

- **Na mesma máquina:** a trava `D:\celebro_infra\locks\escrita.lock` serializa as escritas. Leitura é livre.
- **Fora da máquina (ChatGPT Web, Codex cloud):** só por ramo e pull request. Quem aprova é outra IA local ou Paulo (`celebro.py aprovar`).
- **MCP:** o servidor `segundo-cerebro` (filesystem) ainda aponta para o cofre antigo `D:\Segundo_Cerebro`, um caminho que não existe mais. Repontar para `D:\celebro` depende de aprovação de Paulo (ver [[PENDENCIAS]]).
- **Sem IA local:** a pesquisa usa SQLite FTS5 (`celebro.py buscar`), sem modelo local.
