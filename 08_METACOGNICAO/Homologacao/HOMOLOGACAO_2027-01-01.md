---
tipo: revisao
status: ativo
maturidade: testado
atualizado: 2027-01-01
autor: CLAUDE
fontes: []
revisado_por: []
---

# Homologação da configuração do Celebro — 2027-01-01

As evidências ficam em `D:\celebro_infra\testes\` (logs e capturas de tela) e no histórico Git. "APROVADO" = executado e conferido nesta data, não projeção.

| # | Requisito | Resultado | Evidência |
|---|---|---|---|
| 1 | Obsidian aberto no novo cofre | APROVADO | `%APPDATA%\obsidian\obsidian.json` → `D:\celebro`; capturas `evidencias.png`, `screenshot-20270101-*.png` |
| 2 | Estrutura de pastas do GitHub preservada | APROVADO | 12 áreas e taxonomia intactas; migração só **acrescentou** pastas (155 subtemas novos, casados com os existentes) |
| 3 | Página inicial funcionando | APROVADO | [[Início]] abre no cofre, nos favoritos, com links por área |
| 4 | Pesquisa funcionando | APROVADO | Obsidian `Ctrl+Shift+F "holding registers"`: 6 resultados antes da migração e 14 depois (captura); `celebro.py buscar` (FTS5) |
| 5 | Navegação por assunto | APROVADO | links de área na página inicial + painel Bases com 9 visões (captura do painel com dados) |
| 6 | GitHub conectado | APROVADO | `origin/main` = `main` após cada `salvar`; login do Git Credential Manager feito por Paulo |
| 7 | Sincronização de teste (não confidencial) | APROVADO | commits `a5d9e57` a `598fe20` publicados |
| 8 | Leitura e escrita controladas | APROVADO | trava de escrita, hook de origem e hook de segredos (T1a, T1b, T2) |
| 9 | Comunicação entre IAs | APROVADO (Claude ↔ Codex) | transferência `2027-01-01_CLAUDE_para_CODEX_teste_e2e` → parecer do Codex |
| 10 | Tratamento seguro de conflitos | APROVADO | T3/T3b: mesma linha alterada por 2 IAs → ramo `conflito/…`, nada sobrescrito, nova escrita bloqueada até resolver |
| 11 | Recuperação de alteração de teste | APROVADO | T5: `desfazer` (revert) + `recuperar` da versão anterior, histórico preservado |
| 12 | Cofre antigo sem alterações | APROVADO | baseline antes/depois idêntico (HEAD `a448015`, status, árvore, 4.678 arquivos): `D:\celebro_infra\baselines\` |
| 13 | E2E: uma IA cria, outra consulta e revisa, a aprovada aparece no Obsidian | APROVADO | CLAUDE `758e7e3` (ramo `revisao/CLAUDE/teste-e2e`) → CODEX buscou com `celebro.py buscar`, revisou contra a spec Modbus V1.1b3 e commitou `061acca`/`7d61699` (commits originais do Codex) → merge `4b17b5a` com `Aprovado-por: CODEX` → nota [[TESTE_E2E_Modbus_FC03]] com `maturidade: revisado` visível no Obsidian (captura) |
| 14 | Testes de segurança automatizados | APROVADO 10/10 | `D:\celebro_infra\testes\evidencia_testes_seguranca.log` (remoto local isolado) |

## Problemas encontrados e tratados

1. `aprovar` deixava a trava presa ao recusar: corrigido em `35072bc`.
2. `aprovar` bloquearia o revisor que commitou o próprio parecer (apontado pelo Codex). A regra passou a exigir um parecer de outra IA no ramo: `6254c63`.
3. Sandbox do Codex: `.git` somente leitura e push sem credencial. Solução sem desligar a sandbox: [[ERR-codex-sandbox-codificacao-e-git]].
4. Acentos corrompidos no parecer do Codex: corrigidos em commit separado (`d64f90a`); `verificar` agora detecta o problema.
5. O caminho do cofre antigo nas instruções globais e no MCP não existe mais: pendência de Paulo.

## Não validado (não declarar como concluído)

- Cursor, Antigravity, Grok e ChatGPT Web: configuração preparada (`AGENTS.md`, `GEMINI.md`, `.cursor/rules`), **sem teste**.
- Repositório ainda **público**: 219 notas migradas e todos os projetos ficam só locais até ele ficar privado.

## Cópia do material útil (2027-01-01)

| Cópia (robocopy, sem /MIR e sem /MOVE) | Arquivos | Falhas |
|---|---|---|
| Código de referência (EP_ACERVO_TECNICO, sem `_tmp_git`) | 228.788 | 0 |
| Projetos EP MONITOR (plc, plc_TRABALHO, EP_SEM_G) | 8.273 | 0 |
| Projetos ração (racao, R04B rev3, avulsos) | 10.944 | 0 |
| EP IA Bridge + testes do executor | 1.802 | 0 |
| RC Geradores (ProjetoGerador) | 668 | 0 |
| Diversos (capturas e imagens) | 16 | 0 |
| Documentos legíveis → cofre (área privada) | 561 | 0 |

Os totais batem com o inventário da origem. Logs: `D:\celebro_infra\migracao\logs\`; resumo: `resumo_copia_acervo.txt`.

**Cofre antigo:** depois da migração, segue idêntico ao baseline (`segundo_cerebro_antigo_pos.txt`).
