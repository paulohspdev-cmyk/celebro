---
tipo: decisao
status: ativo
maturidade: revisado
atualizado: 2027-01-01
autor: CLAUDE
fontes:
  - https://help.obsidian.md/bases
  - https://git-scm.com/docs/githooks
  - https://www.sqlite.org/fts5.html
revisado_por: []
---

# Arquitetura do Celebro

```
          Obsidian (interface de Paulo)                 ChatGPT Web / Codex cloud
                     │                                           │ (pull request)
   D:\celebro  ◄── celebro.py (trava, commit, sync) ──►  GitHub paulohspdev-cmyk/celebro
      ▲   ▲   ▲                                                  ▲
 Claude Codex Cursor/Antigravity/Grok (clones locais, AGENTS.md)  │ Create merge commit
                     │
   D:\celebro_infra (fora do Git): índice FTS5, travas, baselines, testes
```

## Decisões

| # | Decisão | Alternativas avaliadas | Motivo |
|---|---|---|---|
| A1 | Cofre = **raiz do repositório** `D:\celebro` | subpasta como cofre | preserva a estrutura do GitHub; o Obsidian enxerga tudo |
| A2 | Sincronização por **Git nativo + `celebro.py`** | Obsidian Git (plugin), Obsidian Sync, automação agendada | um único caminho igual para todas as IAs e para Paulo. O Obsidian Git faz commits por tempo, que competem com os commits das IAs e geram conflitos e mensagens sem origem. O Sync é pago e seria um segundo canal (desativado). Uma automação agendada faria commits sem revisão |
| A3 | **Sem plugins comunitários** nesta etapa | Dataview, Homepage, Omnisearch, Templater, Obsidian Git | os nativos cobrem a necessidade: Bases substitui Dataview, Favoritos e página inicial substituem Homepage, Pesquisa + FTS5 substituem Omnisearch, Modelos (nativo) substitui Templater. Menos superfície de risco e de manutenção |
| A4 | **Hooks versionados** (`core.hooksPath=10_INFRA/Scripts/hooks`) | só convenção | `pre-commit` bloqueia segredos e `commit-msg` exige a origem (`CLAUDE:`, `CODEX:`…), valendo até para commits feitos fora do script |
| A5 | **Pull somente fast-forward**, integração por rebase com *abort* automático no conflito e publicação em `conflito/<IA>-<data>` | merge automático, `-X ours/theirs`, stash automático | nenhum conhecimento é sobrescrito nem perdido; a resolução é sempre humana ou revisada |
| A6 | **Trava local de escrita** (arquivo JSON, vence em 2 h) | nenhuma; trava no próprio Git | todas as IAs rodam no mesmo PC; a trava evita duas IAs editando o mesmo clone ao mesmo tempo. Fora do PC, a proteção é o Git (push rejeitado → integração) |
| A7 | **Revisão cruzada por ramo** `revisao/<IA>/<assunto>` + `aprovar` (recusa autoaprovação) | revisão só por PR no GitHub | funciona sem o `gh` instalado; o link do PR é gerado para quem preferir revisar no GitHub |
| A8 | **Pesquisa SQLite FTS5** em `D:\celebro_infra\indice` (incremental, ignora acentos, ranqueada por BM25) | só `rg`; índice vetorial; IA local | sem instalar IA; rápido; fora do Git (o índice é regenerável) |
| A9 | Infraestrutura local em `D:\celebro_infra` (fora do Git) | dentro do repositório | travas, índice e testes são estado da máquina, não conhecimento |
| A10 | Recuperação por `git revert` / `git restore --source` | `reset --hard` | preserva o histórico; toda recuperação também vira commit identificado |

## Proteções do repositório

- `.gitignore`: estado pessoal do Obsidian (`workspace.json`), caches, temporários, logs, `.env`, chaves e credenciais.
- `.gitattributes`: finais de linha LF para notas, scripts e hooks.
- Recomendado no GitHub (Paulo): **repositório privado** e *branch protection* na `main` proibindo force push e exclusão.
