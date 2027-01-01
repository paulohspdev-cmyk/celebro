---
tipo: fonte
area: catalogo_git
dominio: "27_CATALOGO_PROJETOS_GIT_BIBLIOTECAS"
dominio_primario: "09_SCADA_IHM_DCS"
status: analisado
fonte:
  - "código-fonte clonado em D:/celebro_acervo/Codigo_Referencia/EP_ACERVO_TECNICO (commit f1cf088), lido sem execução em 2026-12-28"
confianca: media
url_oficial: "https://github.com/SCADA-LTS/Scada-LTS"
licenca: "GPL-2.0"
copiar_codigo_para_ep: "não"
clonado: true
commit: "f1cf088585cabd6f5a457698a764e0fc07cf98ee"
data_commit: 2026-07-22
caminho_local: "D:/celebro_acervo/Codigo_Referencia/EP_ACERVO_TECNICO/01_SCADA_COMPLETOS/Scada-LTS"
criado: 2026-12-28
atualizado: 2026-12-28
tags:
  - central_tecnica
  - catalogo_git
  - ficha_repositorio
origem: "Segundo_Cerebro/02_WIKI/20_CENTRAL_TECNICA/27_CATALOGO_PROJETOS_GIT_BIBLIOTECAS/09_SCADA/FICHA_REPO_SCADA_LTS.md"
migrado_em: 2027-01-01
maturidade: a_classificar
---
# Ficha de repositório — Scada-LTS

**Caminho:** Central técnica › [[HUB_CATALOGO_PROJETOS_GIT|Catálogo de projetos Git e bibliotecas]] › [[ACERVO_TECNICO_EP|Acervo técnico EP]] › Scada-LTS

> [!info] Código clonado (`git clone --depth 1`) e lido **sem executar**. Pontos marcados *inferência* não foram confirmados.

## Identificação
| Campo | Valor |
|---|---|
| URL oficial | https://github.com/SCADA-LTS/Scada-LTS (site scada-lts.org) |
| Mantenedor | Comunidade/equipe Scada-LTS (wiki "The Team"; suporte comercial oferecido no site, segundo o README) |
| Commit / data | f1cf088585cabd6f5a457698a764e0fc07cf98ee / 2026-07-22 |
| Estado de manutenção | ativo (commit de 2026-07-22), com testes e Docker |
| Tamanho local | 6828 arquivos, 257 MB |
| Licença | GPL-2.0 (LICENSE é a GPL versão 2). **Copiar código para a EP fechada: não** |
| Linguagens e frameworks | Java (servlets/JSP, Spring, DWR, Gradle, Tomcat 9), front-end legado JSP/JS e novo `scadalts-ui` em Vue; banco relacional (MySQL, *inferência* pelos DAOs) |
| Documentação | README.md, wiki do GitHub (externa), `doc/` com especificações OpenAPI (RESTAPI, EventsAPI.yaml), vídeos no YouTube |

## Arquitetura de software
Aplicação web monolítica Java em Tomcat. Os pacotes `com.serotonin.mango.*` indicam origem no projeto Mango (Serotonin): *inferência* pela nomenclatura. Camadas: runtime (`rt/dataSource`, `rt/event`), VO/DAO e serviços em `org.scada_lts.*`, API REST em `org.scada_lts.web.mvc.api` (DataPointAPI, DataSourceAPI, EventsAPI, ReportsAPI, ScriptsAPI, UsersAPI, ViewAPI etc.), UI Vue em `scadalts-ui`. Deploy por Docker (`docker-compose.yml`).

## Motor de tags
Modelo Mango: *data sources* contendo *data points* com *point locator* específico do protocolo (`PointLocatorVO`/`PointLocatorRT`), hierarquia de pontos (PointHierarchyAPI), propriedades por ponto, valores virtuais, meta-pontos calculados (`dataSource/meta`) e script (`org.scada_lts.scripting`). Qualidade existe como "unreliable" (`DataPointUnreliableUtils`). Modelo menos rico que json-scada em qualidade e origem.

## Aquisição de dados
Fontes por polling (`PollingDataSource`) ou por evento (`EventDataSource`), com ativação/reativação por fonte (ReactivationDsAPI). Links entre pontos (`PointLinkDAO`) e publicadores (`PublisherDAO`).

## Drivers e protocolos
Diretórios em `src/com/serotonin/mango/rt/dataSource`: **Modbus** (serial e IP), **BACnet**, **SNMP**, **M-Bus**, **OneWire**, **NMEA**, **HTTP**, **POP3**, **SQL**, **JMX**, **vmstat**, **Galil**, **Ebro**, **Viconics**, **OpenV4J**, **Pachube**, **Persistent** (publicação TCP), virtual e interno. Há suíte de testes de OPC UA no `build.gradle` (suporte OPC UA: parcialmente verificado). **Não encontrei IEC 60870-5-104, DNP3 nem IEC 61850** no código. Para energia, cobertura fraca.

## Sistema de alarmes
Detectores de evento de ponto (`rt/event/detectors`): limite alto/baixo analítico, estado binário/multiestado/alfanumérico, mudança, sem atualização, sem mudança, timeout, diferença, contagem de mudanças de estado, CUSUM positivo/negativo e atrasos por tempo. Níveis de alarme (`AlarmLevels.java`), manipuladores de evento (e-mail, listas de e-mail), eventos compostos, agendados e manutenção. API de alarmes (`web/mvc/api/alarms`). Sem SOE com carimbo da fonte comprovado aqui.

## Historiador
Valores de ponto em banco relacional via `org.scada_lts.dao.pointvalues` (PointValueDAO e anotações), relatórios (ReportsAPI) e gráficos amCharts na UI nova (`scadalts-ui/src/components/amcharts`). Agregações por API (AggregateSettings). Sem recurso de séries temporais especializado verificado.

## Editor gráfico e sinópticos
Visões gráficas (`GraphicalView`), editor de painéis, painel sinóptico Vue (`scadalts-ui/src/components/SynopticPanel`, com SvgOperationsMixin) e imagens SVG (`WebContent/svg`, `org/scada_lts/svg`). Editor por componentes arrastáveis, sem foco em unifilar de subestação (*inferência*).

## APIs e integrações
REST documentada em OpenAPI, WebSocket (`web-socket.js` na UI), importação/exportação de configuração (ExportConfigAPI), scripts, e-mail/SMS, publicadores.

## Autenticação e segurança
Usuários, perfis de usuário e permissões por ponto/visão (`org.scada_lts.permissions`, `login`, UsersAPI, AuthenticationAPI); SECURITY.md na raiz. Detalhes de hashing e LDAP: não verificado.

## Testes e exemplos
Pasta `test/` com mais de 270 arquivos de teste Java, JMeter (`jmeter/`), BackstopJS (`backstop/`), exemplos de visão em `WebContent`. Não executado.

## O que a EP pode desenvolver em arquitetura própria
Apenas por ideias (GPL-2.0, sem cópia):
1. Catálogo de **detectores de evento** como regras configuráveis por tag no motor de alarmes (CUSUM, sem atualização, contagem de transições): bom para geradores (partidas excessivas, sensor congelado).
2. Fonte de dados com ciclo de ativação/reativação e supervisão por fonte.
3. Meta-pontos calculados e scripts por tag.
4. OpenAPI desde o início na EP SCADA.
5. Estudar o painel sinótico como UX de referência, não como código.

## Limitações, dependências e riscos
- GPL-2.0 incompatível com redistribuição fechada.
- Stack legada (JSP, DWR, Struts-like) e monólito Java: pesado para edge.
- Sem protocolos de energia (104/DNP3/61850).
- Qualidade e SOE inferiores a json-scada.

## Relacionados
- [[ACERVO_TECNICO_EP]]
- [[HUB_PLATAFORMAS_SCADA_IIOT]]
- [[HUB_SCADA_IHM_DCS]]
- [[HUB_ALARMES_EVENTOS]]
- [[HUB_TAGS_DRIVERS]]
- [[HUB_MODBUS]]
- [[HUB_OPC_UA]]
