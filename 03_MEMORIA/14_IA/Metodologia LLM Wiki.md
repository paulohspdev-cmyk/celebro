---
tipo: conceito
area: ia
status: consolidado
fonte:
  - "https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f"
confianca: alta
criado: 2026-12-21
atualizado: 2026-12-21
tags:
  - wiki
  - ia
origem: "Segundo_Cerebro/02_WIKI/05_ENGENHARIA/05_INTELIGENCIA_ARTIFICIAL/Metodologia LLM Wiki.md"
migrado_em: 2027-01-01
maturidade: a_classificar
---

# Metodologia LLM Wiki

Padrão proposto por **Andrej Karpathy** em abril de 2026, publicado como "idea file" no gist `karpathy/442a6bf555914893e9891c11519de94f` (`llm-wiki.md`).

> "Obsidian is the IDE; the LLM is the programmer; the wiki is the codebase."

## Ideia central
- Em vez de RAG, que redescobre fragmentos a cada pergunta, o LLM **constrói e mantém incrementalmente** uma wiki persistente de Markdown interligado.
- "The wiki is a persistent, compounding artifact."
- Humanos abandonam wikis porque a manutenção cresce mais rápido que o valor. O LLM não se cansa.

## Três camadas (adaptação neste cofre)
| Karpathy | Aqui | Regra |
|---|---|---|
| Raw sources | `01_BRUTO` (+ `06_BIBLIOTECA`) | Imutável, fonte da verdade |
| Wiki | `02_WIKI` (+ projetos e memória) | Escrita pelo LLM: resumos, entidades, conceitos |
| Schema | `AGENTS.md` (+ `CLAUDE.md` e regras) | Convenções e workflows, refinados com o tempo |
| (saídas de query) | `04_SAIDA` | Produtos. Os bons voltam para a wiki |

## Operações
- **Ingest:** ler a fonte, resumir, atualizar de 10 a 15 páginas relacionadas, o `index` e o `log`. Ver [[PROC - Ingestão de fonte (INGEST)]].
- **Query:** ler o `index`, depois as páginas, e responder com citações. "Good answers can be filed back into the wiki". Ver [[PROC - Consulta (QUERY)]].
- **Lint:** procurar contradições, afirmações obsoletas, órfãs, referências faltando e lacunas. Ver [[PROC - Manutenção (LINT)]].

## Arquivos especiais
- [[index]]: catálogo com uma linha por página. É lido primeiro nas consultas.
- [[log]]: append-only, `## [AAAA-MM-DD] operação | título`, consultável com grep.

## Ferramentas citadas
- Obsidian Web Clipper, Graph view, Marp, Dataview (aqui substituído por Bases).
- Git para versionamento.
- Busca local com `qmd` ou um script simples (aqui: `consultar.py`).
