---
tipo: hub
area: catalogo_git
dominio: "27_CATALOGO_PROJETOS_GIT_BIBLIOTECAS"
status: rascunho
fonte:
  - "estrutura de navegação criada em 2026-12-28 (reestruturação em 28 domínios, tx_20261228_171711_9b0353); sem conteúdo técnico próprio"
confianca: baixa
criado: 2026-12-28
atualizado: 2026-12-28
tags:
  - central_tecnica
  - hub
  - catalogo_git
  - catalogo
origem: "Segundo_Cerebro/02_WIKI/20_CENTRAL_TECNICA/27_CATALOGO_PROJETOS_GIT_BIBLIOTECAS/HUB_CATALOGO_PROJETOS_GIT.md"
migrado_em: 2027-01-01
maturidade: a_classificar
---
# Catálogo de projetos Git e bibliotecas

> [!info] Hub de navegação da Central técnica · **rascunho** · criado em 2026-12-28.
> Organiza o assunto e aponta para as notas canônicas. **Não é documentação técnica validada**: fatos técnicos valem só onde houver fonte, nas notas linkadas.

**Caminho:** [[CENTRAL_TECNICA|Central técnica]] › Catálogo de projetos Git e bibliotecas

## Escopo
Fichas de repositórios e bibliotecas por domínio. O cofre guarda **só fichas e notas derivadas**; código, binários, `.git` aninhado, node_modules, modelos GGUF e VMs ficam fora do cofre, do Git e da indexação. A biblioteca técnica externa é **futura**: só existirá quando o Paulo autorizar e cadastrar o local.

## Subtemas a desenvolver
- fichas confirmadas (abaixo)
- candidatos a verificar
- pipeline de entrada (ver fila de ingestão)

## Cobertura planejada (super lista de 2026-12-28)
Lista de assuntos a organizar neste domínio. Texto simples, sem links, para não inflar o grafo; vira hub só quando houver fonte ou uso real.
- Fichas por domínio: upstream oficial, espelho, fork, exemplos, projetos próprios, bibliotecas, drivers, simuladores, releases.
- Repositórios, binários, `.git` aninhado, node_modules, modelos GGUF e VMs ficam **fora** do cofre, do Git e da indexação.

## Acervo técnico EP (2026-12-28)
31 repositórios verificados, clonados fora do cofre e com ficha completa: **[[ACERVO_TECNICO_EP]]**. As 4 primeiras fichas abaixo foram reescritas com o código clonado (estado: analisado).

## Fichas confirmadas (6 URLs confirmadas pelo ChatGPT em 2026-12-28)
| Ficha | Domínio | URL confirmada | Estado |
|---|---|---|---|
| [[FICHA_REPO_RAPIDSCADA_SCADA_V6]] | 09 · SCADA, IHM e DCS | https://github.com/RapidScada/scada-v6 | **analisado (clonado em 2026-12-28)** |
| [[FICHA_REPO_FUXA]] | 09 · SCADA, IHM e DCS | https://github.com/frangoteam/FUXA | **analisado (clonado em 2026-12-28)** |
| [[FICHA_REPO_THINGSBOARD]] | 10 · IoT, IIoT, telemetria e edge | https://github.com/thingsboard/thingsboard | **analisado (clonado em 2026-12-28)** |
| [[FICHA_REPO_THINGSBOARD_GATEWAY]] | 10 · IoT, IIoT, telemetria e edge | https://github.com/thingsboard/thingsboard-gateway | **analisado (clonado em 2026-12-28)** |
| [[FICHA_REPO_OLLAMA]] | 19 · Inteligência artificial | https://github.com/ollama/ollama | catalogado (não clonado) |
| [[FICHA_REPO_OPEN_WEBUI]] | 19 · Inteligência artificial | https://github.com/open-webui/open-webui | catalogado (não clonado) |

## Candidatos
- [[CATALOGO_REPOSITORIOS_CANDIDATOS]]: 106 projetos por domínio, com URL **não verificada** e licença a confirmar.
- ARTX: identidade pendente, **sem URL** (ver hub ARTX no domínio 09).

## Estados de uma ficha
`catalogado` → `upstream_verificado` → `licenca_verificada` → `aprovado_para_download` (Paulo) → `importado_isolado` (hash/commit registrados) → `analisado_sem_executar` → `testado_offline` → `homologado` (com evidência).

## Regras
- Open source × source-available: conferir o arquivo LICENSE **da versão/tag** usada; licenças mudam entre versões.
- Commit, tag e SHA256 só entram na ficha depois de verificados.
- Código, binários, `.git` aninhado, node_modules, GGUF e VMs: **fora** do cofre. A biblioteca técnica externa ainda não existe; ela depende de autorização e cadastro do Paulo.
- Modelo de ficha: ver [[ARQUITETURA_CENTRAL_TECNICA]].

## Relações com outros temas
- [[FILA_DE_INGESTAO]]
- [[HUB_GIT_CICD|Git e CI/CD]]
- Relações entre domínios: ver *Mapa de relações entre domínios* (Central técnica).

## O que já existe no cofre
- Nada específico ainda.

## Fontes
- **Presentes no cofre:** nenhuma específica.
- **Pendentes:** documentação oficial a fornecer e ingerir. Ver *Fila de ingestão* e *Catálogo de fontes* nos mapas da Central técnica.

## Lacunas
- Nenhum repositório foi clonado ou baixado. Licença, release e commit de todos: pendentes.

## Classificação de validação
- Esta página: estrutura de navegação, **sem conteúdo técnico validado** (confiança baixa).
