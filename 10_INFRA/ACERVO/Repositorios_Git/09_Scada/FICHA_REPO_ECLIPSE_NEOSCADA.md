---
tipo: fonte
area: catalogo_git
dominio: "27_CATALOGO_PROJETOS_GIT_BIBLIOTECAS"
dominio_primario: "09_SCADA_IHM_DCS"
status: analisado
fonte:
  - "código-fonte clonado em D:/celebro_acervo/Codigo_Referencia/EP_ACERVO_TECNICO (commit cb9fcb5), lido sem execução em 2026-12-28"
confianca: media
url_oficial: "https://github.com/eclipse-archived/neoscada"
licenca: "EPL-1.0"
copiar_codigo_para_ep: "sim, com condições: EPL-1.0 é copyleft fraco (arquivos EPL modificados continuam EPL e devem ter fonte disponível; combinar em produto fechado é permitido; cláusula de patentes); código arquivado e pouco útil para copiar"
clonado: true
commit: "cb9fcb543d96853e9a02d94fff1fc44e94e468eb"
data_commit: 2019-04-11
caminho_local: "D:/celebro_acervo/Codigo_Referencia/EP_ACERVO_TECNICO/01_SCADA_COMPLETOS/neoscada"
criado: 2026-12-28
atualizado: 2026-12-28
tags:
  - central_tecnica
  - catalogo_git
  - ficha_repositorio
origem: "Segundo_Cerebro/02_WIKI/20_CENTRAL_TECNICA/27_CATALOGO_PROJETOS_GIT_BIBLIOTECAS/09_SCADA/FICHA_REPO_ECLIPSE_NEOSCADA.md"
migrado_em: 2027-01-01
maturidade: a_classificar
---
# Ficha de repositório — Eclipse NeoSCADA

**Caminho:** Central técnica › [[HUB_CATALOGO_PROJETOS_GIT|Catálogo de projetos Git e bibliotecas]] › [[ACERVO_TECNICO_EP|Acervo técnico EP]] › Eclipse NeoSCADA

> [!info] Código clonado (`git clone --depth 1`) e lido **sem executar**. Pontos marcados *inferência* não foram confirmados.

## Identificação
| Campo | Valor |
|---|---|
| URL oficial | https://github.com/eclipse-archived/neoscada |
| Mantenedor | Projeto Eclipse NeoSCADA (organização `eclipse-archived`); o antigo Eclipse SCADA/OpenSCADA |
| Commit / data | cb9fcb5 (hash completo no frontmatter), 2019-04-11 |
| Estado de manutenção | **Arquivado**; último commit em 2019-04-11. Versão dos módulos `0.5.0-SNAPSHOT` (`core/org.eclipse.scada.core-parent/pom.xml`) |
| Tamanho local | 13.748 arquivos, 63 MB |
| Licença | EPL-1.0 (`LICENSE`). Uso comercial permitido; ver restrições no frontmatter |
| Linguagens e frameworks | Java (ambiente declarado JavaSE-1.8), OSGi/Equinox, Eclipse RCP/SWT, EMF (modelos Ecore), Maven/Tycho, Apache MINA. Cerca de 6.375 arquivos `.java` (contagem local) |
| Documentação | `README.md` é mínimo; há módulos `*.doc.isv` (`core`, `hmi`, `base`, `protocols`, `utils`) e `ide/org.eclipse.scada.configuration.doc`. Wiki externa não verificada |

## Arquitetura de software
Plataforma modular em OSGi, organizada em pastas: `base`, `core` (servidor DA/AE/CA/HD, segurança), `protocols`, `hmi` (clientes RCP e editor visual), `ide` (configuração/geração por modelos EMF), `chart`, `deploy`, `utils`, `external`. O núcleo separa quatro serviços lógicos: **DA** (Data Access, itens de dados), **AE** (Alarms and Events), **CA** (Configuration Administrator) e **HD** (Historical Data), todos com protocolo de rede próprio **NGP** (`protocols/org.eclipse.scada.protocol.ngp.*`, com gerador a partir de modelo) e módulos `*.exporter.*` para expor serviços. Estudo histórico útil de arquitetura em camadas.

## Motor de tags
Itens DA e "datasources" encadeáveis em `core/org.eclipse.scada.da.datasource.*`: `average`, `movingaverage`, `delta`, `sum`, `totalizer`, `changecounter`, `constant`, `formula`, `script`, `memory`, `proxy`. A camada `da.master.*` (analyzer, mapper, block, manual, negate, round, scale, sum, marker) aplica transformações e marca qualidade/estado. É a parte mais instrutiva: tag derivado como cadeia de handlers.

## Aquisição de dados
Drivers do lado servidor em `core/*da.server.*` (ver abaixo) alimentam itens; a configuração é feita por modelos no `ide/` (por exemplo `configuration.modbus`, `configuration.iec60870`) que geram a configuração do servidor.

## Drivers e protocolos
Confirmado por nomes de módulos: Modbus (`protocol.modbus`, `da.server.osgi.modbus`, exportador Modbus), IEC 60870-5-104 (`protocols/...iec60870*`, `da.server.iec60870`), OPC UA (`da.server.iec62541`, nome do módulo; profundidade não verificada), Siemens S7 via libnodave (`protocol.dave`), Arduino, JDBC, `exec` (processos externos), sysinfo, simulação, exportadores REST e MQTT (marcado "Incubation" no `MANIFEST.MF`). Qualidade dos drivers: *não verificado*.

## Sistema de alarmes
Subsistema AE completo e separável: monitores (`ae.monitor.*`: bit, boolean, nível/lista, script), eventos, filtros, armazenamento em memória/JDBC/PostgreSQL, handlers de ação (e-mail, script), syslog e reconhecimento (`ae.server.akn.proxy`). Modelo de estados em `ae.monitor.common` (`State.java`, `AbstractStateMonitor`). Bom material de referência para o motor de alarmes da EP.

## Historiador
HD/HDS: `hd.server.storage.hds` e variantes master/slave. Armazenamento próprio em arquivos (HDS). Interface de consulta e cliente `hd.ui`. Desempenho e formato: *não verificado*.

## Editor gráfico e sinópticos
Módulo "VI" (Visual Interface) em `hmi/org.eclipse.scada.vi.*`: modelo EMF com Symbol, Rectangle, Text, Line, Polygon, Ellipse, Image, Connection, GridContainer, TimeTrigger e outros, renderizado com Draw2D (`vi.ui.draw2d`) e editor de modelo. Cliente desktop (RCP/SWT), não web. Conceito de símbolos reutilizáveis e animação por script.

## APIs e integrações
Exportadores REST, MQTT, Modbus e IEC 60870 sobre o servidor DA; cliente NGP próprio. Não há API web moderna.

## Autenticação e segurança
Módulo `sec` com provedores de autenticação (plain properties, JDBC, script, CA), auditoria (`sec.audit.log.ae`, `sec.audit.log.slf4j`) e **autorização por assinatura** (`sec.authz.signature`, com X509). A ideia de comandos assinados e trilha de auditoria ligada ao AE é a mais valiosa do ponto de vista de rastreabilidade.

## Testes e exemplos
Cerca de 809 arquivos Java em pastas de teste (contagem local aproximada; execução não feita). Há `*.sample` (por exemplo `chart.swt.sample`).

## O que a EP pode desenvolver em arquitetura própria
1. (Alta) Cadeia de transformação de tags com qualidade (modelo master/analyzer), reimplementada em Python/Go a partir do conceito, sem copiar código.
2. (Alta) Auditoria de comando com assinatura e vínculo ao evento de alarme.
3. (Média) Separação DA/AE/HD/CA como serviços independentes na EP SCADA.
4. (Média) Modelo declarativo de sinóptico (container/figura/conexão/trigger de tempo) como esquema JSON do editor SVG.
5. (Baixa) Gerar configuração de drivers a partir de modelo, em vez de formulários.

## Limitações, dependências e riscos
Arquivado e preso a Java 8, Eclipse RCP/SWT e OSGi; reaproveitar código é impraticável. EPL-1.0: se algum arquivo EPL for copiado e alterado, as alterações precisam ser publicadas sob EPL; copiar ideias e arquitetura é livre. Há bundles de terceiros em `external/` com licenças próprias, não verificadas. Sem interface web, sem comunidade ativa.

## Relacionados
- [[ACERVO_TECNICO_EP]]
- [[HUB_PLATAFORMAS_SCADA_IIOT]]
- [[HUB_SCADA_IHM_DCS]]
- [[HUB_FUNDAMENTOS_SCADA]]
- [[HUB_ALARMES_EVENTOS]]
- [[HUB_TAGS_DRIVERS]]
- [[HUB_SERIES_TEMPORAIS]]
- [[HUB_MODBUS]]
- [[HUB_OPC_UA]]
