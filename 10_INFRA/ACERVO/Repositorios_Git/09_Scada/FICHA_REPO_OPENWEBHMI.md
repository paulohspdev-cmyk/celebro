---
tipo: fonte
area: catalogo_git
dominio: "27_CATALOGO_PROJETOS_GIT_BIBLIOTECAS"
dominio_primario: "09_SCADA_IHM_DCS"
status: analisado
fonte:
  - "código-fonte clonado em D:/celebro_acervo/Codigo_Referencia/EP_ACERVO_TECNICO (commit 3aacfdc), lido sem execução em 2026-12-28"
confianca: media
url_oficial: "https://github.com/sergiogallegos/OpenWebHMI"
licenca: "AGPL-3.0"
copiar_codigo_para_ep: "não (núcleo AGPL-3.0-only); sim, com condições (MPL-2.0 em crates/protocol e packages/protocol-ts, copyleft por arquivo)"
clonado: true
commit: "3aacfdce264ab4f87ea2a11358cf8ccb79538587"
data_commit: 2026-12-28
caminho_local: "D:/celebro_acervo/Codigo_Referencia/EP_ACERVO_TECNICO/01_SCADA_COMPLETOS/OpenWebHMI"
criado: 2026-12-28
atualizado: 2026-12-28
tags:
  - central_tecnica
  - catalogo_git
  - ficha_repositorio
origem: "Segundo_Cerebro/02_WIKI/20_CENTRAL_TECNICA/27_CATALOGO_PROJETOS_GIT_BIBLIOTECAS/09_SCADA/FICHA_REPO_OPENWEBHMI.md"
migrado_em: 2027-01-01
maturidade: a_classificar
---
# Ficha de repositório — OpenWebHMI

**Caminho:** Central técnica › [[HUB_CATALOGO_PROJETOS_GIT|Catálogo de projetos Git e bibliotecas]] › [[ACERVO_TECNICO_EP|Acervo técnico EP]] › OpenWebHMI

> [!info] Código clonado (`git clone --depth 1`) e lido **sem executar**. Pontos marcados *inferência* não foram confirmados.

## Identificação
| Campo | Valor |
|---|---|
| URL oficial | https://github.com/sergiogallegos/OpenWebHMI |
| Mantenedor | conta sergiogallegos no GitHub (nome real: inferência pela URL) |
| Commit / data | 3aacfdce264ab4f87ea2a11358cf8ccb79538587 / 2026-12-28 |
| Estado de manutenção | muito ativo, mas **pré-alpha** declarado no README ("não implante em lugar que importe") |
| Tamanho local | 987 arquivos, 63 MB |
| Licença | AGPL-3.0-only no núcleo; MPL-2.0 em `crates/protocol/**` e `packages/protocol-ts/**`; documentação CC BY 4.0; marcas em TRADEMARKS.md. Mudou de MIT para AGPL/MPL em 2026-09-01 (docs/license-transition.md; revisões anteriores seguem MIT). Licença comercial alternativa: nenhuma oferecida. **Copiar código: não** para o núcleo |
| Linguagens e frameworks | Rust (workspace com 17 crates, cerca de 50 mil linhas de `.rs` contadas), TypeScript/React (Designer e runtime web), Tauri (desktop pós-1.0), Python 3.11+ (scripts) |
| Documentação | README, VISION.md, `docs/` extensa (arquitetura, feature-matrix, roadmap, historian, planejamento), AGENTS.md por área, `wiki/` |

## Arquitetura de software
Um **gateway Rust** único com tokio detém projeto, tags, drivers, historiador, alarmes, scripts e autenticação; clientes de navegador para operação. Crates: `tag-engine`, `alarm-engine`, `historian`, `auth`, `audit-log`, `backup`, `project-store`, `scripting`, `driver-api`, `driver-modbus/opcua/mqtt/rockwell/ads`, `cli`, `gateway`, `protocol`. Projeto como arquivos versionáveis, voltado a agentes de IA ("describe your machine, generate your HMI"). Limites de projeto: gateway único, até 50 mil tags e 50 clientes como **meta**, não validada.

## Motor de tags
Crate `tag-engine` (cerca de 430 linhas, ainda pequeno), com qualidade Good/Bad/Uncertain/Stale como meta de v1 (docs/feature-matrix.md). A frescura é renovada mesmo se a lógica do CLP parou: conceito interessante.

## Aquisição de dados
Drivers assíncronos via `driver-api`; simuladores offline para demos sem CLP; comissionamento em hardware começa pela Rockwell, depois OPC UA (README).

## Drivers e protocolos
Cinco declarados: EtherNet/IP Rockwell (dependência rust-ethernet-ip, MIT), OPC UA, Modbus TCP/RTU (tokio-modbus), MQTT com Sparkplug B, Beckhoff TwinCAT ADS. Sem protocolos de energia.

## Sistema de alarmes
`alarm-engine` (cerca de 2 mil linhas): máquina ativo/reconhecido/normalizado, IDs de ocorrência duráveis, diário de alarmes, reconhecimento com nota, entrada inválida mantém o alarme, persistência em SQLite (docs/architecture.md).

## Historiador
`crates/historian` sobre um único **SQLite** (`tag_history(tag_id, ts_ms, value, quality)`); o próprio docs/historian.md admite que 2.500 amostras/s por 30 dias **não está validado** com a gravação por transação por amostra.

## Editor gráfico e sinópticos
Designer web (`apps/designer`) com edição por formulário e prévia, catálogo de componentes, 13 paletas, design system, componentes TSX compartilhados (`packages/component-library`); telas de demonstração em `apps/runtime-web` (célula, bomba, CNC, PackML). Editor livre de SVG/unifilar: não encontrado.

## APIs e integrações
CLI `owhmi` (planejar, inicializar, validar e prévia de projetos a partir de requisitos JSON), métricas Prometheus e logs JSON, scripts Python em subprocessos via JSON-RPC (`crates/scripting`), relatórios Python.

## Autenticação e segurança
`crates/auth`: usuários em SQLite, papéis e permissões, ACL por visão, sessões JWT; `audit-log` com mapeamento documentado para 21 CFR Part 11 (docs/audit-log-cfr21-mapping.md, não validado por nós). Proposta forte para uma plataforma nova.

## Testes e exemplos
Cerca de 390 marcações de teste em Rust (`#[test]`), exemplos em `examples/`, demos offline, relatório de capacidades em `output/`. Não executado.

## O que a EP pode desenvolver em arquitetura própria
1. **Avaliação franca de maturidade: promissor como inspiração, não como base.** Pré-alpha, mantenedor individual, licença mudou uma vez em 2026-09.
2. Ideias: projeto como arquivos versionados + CLI de validação (bom para IA gerar telas), alarme com ocorrência durável, auditoria alinhada a regulação, qualidade que expira (Stale).
3. Camada `protocol` (MPL-2.0) reutilizável **por arquivo**, com condições (manter MPL nos arquivos usados); avaliar com cuidado, pois sua utilidade para a EP é incerta.
4. Acompanhar a evolução do historiador e do tag-engine antes de qualquer decisão.

## Limitações, dependências e riscos
- Pré-alpha, capacidades declaradas como metas; driver Rockwell sem validação em hardware comprovada.
- AGPL-3.0 no núcleo; sem licença comercial.
- SQLite como historiador limita escala.
- Sem IEC 104, DNP3 ou 61850.
- Projeto jovem: risco de quebra de API.

## Relacionados
- [[ACERVO_TECNICO_EP]]
- [[HUB_PLATAFORMAS_SCADA_IIOT]]
- [[HUB_SCADA_IHM_DCS]]
- [[HUB_ALARMES_EVENTOS]]
- [[HUB_TAGS_DRIVERS]]
- [[HUB_MODBUS]]
- [[HUB_OPC_UA]]
- [[HUB_MQTT]]
