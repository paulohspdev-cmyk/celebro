---
tipo: indice
status: ativo
maturidade: testado
atualizado: 2027-01-02
autor: CLAUDE
fontes: ["evidências em D:\\celebro_infra\\testes e D:\\celebro_infra\\migracao"]
---

# Homologação SC40 — fase 2 (2027-01-02)

Continuação de [[HOMOLOGACAO_2027-01-01]]. Só está "aprovado" o que tem evidência real. **A missão não está 100% concluída** (ver *Não validado*).

## Evidências por requisito

| # | Requisito | Resultado | Evidência |
|---|---|---|---|
| 1 | Backup das configurações antes de mudar | ✅ 18 arquivos + SHA256SUMS | `D:\celebro_infra\backups\configs_20270102_0646` |
| 2 | Instruções globais atualizadas (Claude, Codex, Antigravity/Gemini, Grok) | ✅ mesmo arquivo nos 4 (sha256 `8cd69c1e…`) | [[PROTOCOLO_GLOBAL_IAS]] |
| 3 | MCP `segundo-cerebro` repontado para `D:\celebro` (+ acervo só leitura) | ✅ lê nota, recusa escrita em `10_INFRA`, recusa fora do escopo | `testes/mcp_smoke.py` |
| 4 | MCP do ChatGPT Web (túnel) repontado | ✅ pesquisa/leitura/pendências OK; executor só aceita origem do túnel | `testes/web_mcp_smoke.py` |
| 5 | Teste individual **Claude Code** (pasta neutra) | ✅ protocolo global, última sessão, **MCP**, busca FTS5 | `testes/ia_claude.txt` |
| 6 | Teste individual **Codex CLI** | ✅ idem, leitura por MCP | `testes/ia_codex.txt` |
| 7 | Teste individual **Antigravity (agy)** | ✅ idem, leitura por MCP | `testes/ia_antigravity.txt` |
| 8 | Teste individual **Grok Build** | ✅ idem (MCP registrado no Grok nesta fase) | `testes/ia_grok.txt`, `grok inspect` |
| 9 | Gráfico com cores por área (12 áreas + sistema) | ✅ antes cinza → depois colorido | `testes/evidencia_grafo_cores*.png`; antes: `celebro_acervo/Diversos/Screenshots/Captura de tela 2027-01-02 064356.png` |
| 10 | Navegação por fabricante/modelo/linguagem/tecnologia | ✅ [[Catálogo Técnico.base]] (5 vistas) + favoritos + legenda em [[MAPA_DA_MEMORIA]] | — |
| 11 | Revisão das 505 notas migradas | ✅ 0 anexos faltando, 0 duplicidades, 0 dados sensíveis em públicas, classificação coerente (4 alertas verificados = corretos) | `migracao/auditoria_migracao.txt`, `auditoria_classificacao.txt` |
| 12 | Links quebrados | ✅ 205 → **0** (37 públicos + 168 privados viraram referência explícita ao cofre antigo; nada inventado) | `migracao/links_reescritos.tsv` |
| 13 | Integridade do acervo por **SHA-256** | ✅ 250 191 arquivos, 0 divergências, 0 faltando | `migracao/sha256/RESUMO.txt` |
| 14 | Revisão independente do `celebro.py` pelo CODEX | ✅ 22 achados (12 altos) → 18 corrigidos ou ampliados, 1 mitigado (entre máquinas), 3 pendentes (identidade real — depende do GitHub; falsos positivos; seleção do índice) | [[2027-01-02_CODEX_revisao_seguranca_celebro_py]] |
| 15 | Testes de segurança/concorrência | ✅ **18/18** (parecer por hash, invalidação, autoaprovação, travas atômicas, privados, pre-push, segredo mascarado, mojibake) | `testes/evidencia_testes_seguranca_v2.log` |
| 16 | Revisão cruzada real com reprovação | ✅ CODEX **reprovou** (regressão de regex) → correção → r2 **aprovada** → merge `6b4a4d1` por hash | [[2027-01-02_CODEX_revisao_migracao_lote1]], [[2027-01-02_CODEX_revisao_migracao_lote1_r2]] |
| 17 | Aprendizado contínuo (mecanismo + ciclo real) | ✅ [[PROC_APRENDIZADO_CONTINUO]]; lacuna CRC-16 Modbus RTU: fonte oficial **bloqueada e registrada**, 4 fontes independentes, laboratório 9/9, CODEX recalculou e aprovou, merge `87bc3ec`, `maturidade: testado` | [[LAC-20270102-crc16-modbus-rtu]] |
| 18 | Fluxo GitHub → disco D → Obsidian | ✅ commit `71f74f9` de outro clone → `celebro.py sincronizar` (ff) → nota visível no Obsidian | `testes/evidencia_fluxo_github_obsidian.png`, `celebro_infra/logs/sincronizar.log` |
| 19 | Fluxo disco D → GitHub | ✅ arquivo publicado daqui lido em raw.githubusercontent.com | — |
| 20 | Incorporação automática segura de alterações remotas | ✅ tarefa `Celebro_Sincronizar_GitHub` (15 min; só ff, sem trava, árvore limpa) | — |
| 21 | Backup integral + restauração isolada | ✅ restauração **0 falhas** (fsck, manifesto, privado, espelho do acervo) | [[ESTRATEGIA_BACKUP]] |
| 22 | Preservação dos projetos ativos | ✅ cofre antigo não alterado; `Documents\plc`/`racao` inexistentes e não tocados; acervo só leitura no MCP | — |

## Não validado / bloqueios reais

- **Cursor (IDE):** não testado pela interface. Paulo estava usando a área de trabalho (PowerShell de administrador com comando pela metade); digitar ali era arriscado, então o teste foi interrompido. Cursor não tem arquivo de instruções globais: usa `AGENTS.md`/`.cursor/rules` do projeto e `~/.cursor/mcp.json` (já aponta para o servidor repontado). O `cursor agent` é o Grok Build, que passou.
- **ChatGPT Web:** teste de escrita pelo conector GitHub **não executado** (exige a conta do Paulo); o MCP do túnel foi repontado e testado localmente. As instruções personalizadas do ChatGPT ficam na nuvem: colar o bloco de [[PROTOCOLO_GLOBAL_IAS]].
- **Identidade real dos agentes:** continua declarada. Só GitHub resolve: repositório privado, proteção da `main` (PR obrigatório, aprovação, descartar aprovações antigas, sem force push/exclusão), secret scanning/push protection, e idealmente contas/chaves por agente. **Ação de Paulo.**
- **Fonte oficial Modbus:** modbus.org recusou o acesso automático (404/403); CRC-16 fica em `testado`, não `homologado`. Nada foi testado em equipamento real.
- Backup no **mesmo disco físico** (risco aceito por Paulo).
- Notas `a_classificar` (505) ainda sem maturidade definida; 219 notas privadas aguardam o repositório privado.
