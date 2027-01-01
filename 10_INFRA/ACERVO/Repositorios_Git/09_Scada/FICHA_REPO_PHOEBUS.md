---
tipo: fonte
area: catalogo_git
dominio: "27_CATALOGO_PROJETOS_GIT_BIBLIOTECAS"
dominio_primario: "09_SCADA_IHM_DCS"
status: analisado
fonte:
  - "código-fonte clonado em D:/celebro_acervo/Codigo_Referencia/EP_ACERVO_TECNICO (commit f6f0f3d), lido sem execução em 2026-12-28"
confianca: media
url_oficial: "https://github.com/ControlSystemStudio/phoebus"
licenca: "EPL-1.0"
copiar_codigo_para_ep: "sim, com condições: EPL-1.0 (arquivos EPL modificados continuam EPL com fonte aberta; combinação em produto fechado permitida; cláusula de patentes); stack Java/JavaFX/EPICS pouco aderente, vale mais como referência de arquitetura"
clonado: true
commit: "f6f0f3dc26a70d6ffd8563b2ed7c4a0960ff4c09"
data_commit: 2026-12-23
caminho_local: "D:/celebro_acervo/Codigo_Referencia/EP_ACERVO_TECNICO/02_IHM_DCS/phoebus"
criado: 2026-12-28
atualizado: 2026-12-28
tags:
  - central_tecnica
  - catalogo_git
  - ficha_repositorio
origem: "Segundo_Cerebro/02_WIKI/20_CENTRAL_TECNICA/27_CATALOGO_PROJETOS_GIT_BIBLIOTECAS/09_SCADA/FICHA_REPO_PHOEBUS.md"
migrado_em: 2027-01-01
maturidade: a_classificar
---
# Ficha de repositório — Phoebus (Control System Studio)

**Caminho:** Central técnica › [[HUB_CATALOGO_PROJETOS_GIT|Catálogo de projetos Git e bibliotecas]] › [[ACERVO_TECNICO_EP|Acervo técnico EP]] › Phoebus

> [!info] Código clonado (`git clone --depth 1`) e lido **sem executar**. Pontos marcados *inferência* não foram confirmados.

## Identificação
| Campo | Valor |
|---|---|
| URL oficial | https://github.com/ControlSystemStudio/phoebus (documentação: control-system-studio.readthedocs.io, citada no README) |
| Mantenedor | Comunidade de laboratórios (direitos no `LICENSE`: Michigan State University, Brookhaven, Oak Ridge e European Spallation Source) |
| Commit / data | f6f0f3d, 2026-12-23 (inventário; push 2026-12-22) |
| Estado de manutenção | **Ativo** (commit da semana). Versão `7.0.0-SNAPSHOT` no `pom.xml`; exige JDK 25 |
| Tamanho local | 5.155 arquivos, 89 MB (cerca de 3.040 `.java`, 281 arquivos de teste pelo nome) |
| Licença | EPL-1.0 (`LICENSE` e `docs/LICENSE`) |
| Linguagens e frameworks | Java 25, JavaFX, Maven (ou Ant), Apache Kafka (alarmes), Elasticsearch, Jython, bancos relacionais |
| Documentação | `README.md`, `docs/source` (Sphinx: arquitetura, autorização, persistência, conversores), `services/*/README.md` |

## Arquitetura de software
Framework e conjunto de ferramentas para operar **sistemas de controle de grande escala** (aceleradores de partículas, segundo o `README`). Divisão: `core` (framework, `pv`, `security`, `formula`, `ui`, `types`), `app` (aplicações de operador: display, alarm, databrowser, logbook, save-and-restore, scan, rtplot, pvtable...), `services` (processos de servidor: alarm-server, alarm-logger, archive-engine, scan-server, save-and-restore) e `phoebus-product` (empacotamento). O Phoebus substitui o antigo CSS baseado em Eclipse RCP/SWT por JavaFX. Cliente desktop com abas acopláveis, não web.

## Motor de tags
"PV" (process variable) é o conceito central: `core/pv` define `PV`, `PVPool` com contagem de referências e fábricas por esquema (`ca://`, `pva://`, `mqtt://`, `loc://` local, `sim://`, `sys://`, `=` fórmulas). Tipos `vtype` carregam valor, alarme, tempo e display (qualidade integrada ao valor). PV de fórmula e local permitem tags derivados. Padrão limpo de abstração de fontes.

## Aquisição de dados
Não adquire de dispositivos por conta própria: assume um *control system* (EPICS) que já expõe PVs. Conectores: `core/pv-ca` (Channel Access), `core/pv-pva` e `pv-opva` (pvAccess, apesar do nome; não é OPC UA), `core/pv-mqtt`, `core/pv-tango`.

## Drivers e protocolos
Sem Modbus nem OPC UA nativos (não encontrados nos módulos de `core`). EPICS é a base: para usar na indústria, seria preciso uma camada EPICS/IOC ou ponte MQTT. Isso é limitação forte para a EP.

## Sistema de alarmes
Muito valioso como referência. `services/alarm-server` monitora milhares de PVs e produz alarmes "bem descritos e acionáveis", baseado no livro de gestão de alarmes de Hollifield e Habibi (ISA, 2007), segundo seu `README`. Modelo em árvore (`AlarmTreeItem`), severidades, atrasos (`DelayedAlarmUpdate`), habilitação por data/hora (`EnabledDateTimeFilter`), lógica de disparo (`AlarmLogic`), ações automáticas e anunciadores de áudio (`app/alarm/audio-annunciator`). Estado e configuração trafegam por **Kafka**; `alarm-logger` grava em Elasticsearch. Arquitetura pesada, mas o modelo de estados serve de guia para a EP.

## Historiador
`services/archive-engine` (arquivamento em banco relacional, configuração por XML/XSD) e aplicações `databrowser`, `databrowser-json` e `databrowser-timescale` (TimescaleDB). Exibe séries históricas e em tempo real.

## Editor gráfico e sinópticos
O **Display Builder** (`app/display`: `model`, `editor`, `runtime`, `representation-javafx`) edita e executa telas `.bob` (XML) com dezenas de widgets (LED, tanque, termômetro, medidor, gráfico XY, tabela, botões, símbolo, abas, imagem, polilinha...), propriedades vinculadas a PVs, **regras** (`rules/`), macros, scripts Jython/JavaScript e telas embutidas. Há conversores de telas antigas EDM e MEDM (`convert-edm`, `convert-medm`). É o melhor modelo de editor de sinóptico entre os cinco repositórios, ainda que em JavaFX.

## APIs e integrações
Serviços de servidor (save-and-restore, scan-server, logbook; uso de REST não verificado), Kafka, Elasticsearch, MQTT, e-mail (`app/email`), integração com sistemas de logbook. Clientes web e móveis: não verificado.

## Autenticação e segurança
`core/security`: autorização por arquivo (`FileBasedAuthorization`, `docs/source/authorization.rst`), armazenamento seguro de credenciais (`SecureStore`), tokens com escopo (`ScopedAuthenticationToken`). Controle de quem pode escrever em PVs ou operar telas. Sem trilha de auditoria assinada confirmada (o logbook cumpre papel parecido, *inferência*).

## Testes e exemplos
Cerca de 281 arquivos com "Test" no nome; exemplos de telas `.bob` em `app/display` e `docs`; docker-compose (`services/docker-compose-kafka-elastic-mongodb.yml`). Execução não feita.

## O que a EP pode desenvolver em arquitetura própria
O que **serve** para indústria (ideias): 
1. (Alta) Gestão de alarmes por árvore, severidade, atraso, habilitação temporizada e racionalização (conceito do livro citado; a norma ISA 18.2 não é citada no repositório), no motor de alarmes da EP SCADA.
2. (Alta) Display Builder como modelo para o editor: widgets ligados a tags, regras declarativas, macros, telas embutidas e importação de formatos legados.
3. (Média) Abstração PV com esquemas por fonte, tipos com qualidade/tempo/limites e PV local/fórmula.
4. (Média) Save-and-restore (snapshots de setpoints) para PLCs e controladoras.
5. (Baixa) Autorização por função/arquivo e armazenamento seguro de credenciais.
O que **não serve** diretamente: pilha EPICS, Kafka/Elasticsearch para poucos geradores, JavaFX desktop e requisito JDK 25.

## Limitações, dependências e riscos
Enorme e voltado a físicos de aceleradores; Java 25 e Maven; Kafka e Elasticsearch para alarmes completos; EPICS como camada de dados; curva de aprendizado alta. EPL-1.0: modificações em arquivos copiados precisam seguir EPL; ideias são livres. Dependências de terceiros (JavaFX, Jython, Kafka, Elasticsearch) têm licenças próprias, não conferidas aqui.

## Relacionados
- [[ACERVO_TECNICO_EP]]
- [[HUB_PLATAFORMAS_SCADA_IIOT]]
- [[HUB_SCADA_IHM_DCS]]
- [[HUB_FUNDAMENTOS_SCADA]]
- [[HUB_ALARMES_EVENTOS]]
- [[HUB_TAGS_DRIVERS]]
- [[HUB_SERIES_TEMPORAIS]]
- [[HUB_DASHBOARDS]]
