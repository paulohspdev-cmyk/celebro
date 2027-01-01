---
tipo: fonte
area: catalogo_git
dominio: "27_CATALOGO_PROJETOS_GIT_BIBLIOTECAS"
dominio_primario: "09_SCADA_IHM_DCS"
status: analisado
fonte:
  - "código-fonte clonado em D:/celebro_acervo/Codigo_Referencia/EP_ACERVO_TECNICO (commit 8e2fc49), lido sem execução em 2026-12-28"
confianca: media
url_oficial: "https://github.com/pyscada/PyScada"
licenca: "AGPL-3.0"
copiar_codigo_para_ep: "não"
clonado: true
commit: "8e2fc499b7f216fc3c0c0407842d9e18838f71cb"
data_commit: 2026-04-03
caminho_local: "D:/celebro_acervo/Codigo_Referencia/EP_ACERVO_TECNICO/01_SCADA_COMPLETOS/PyScada"
criado: 2026-12-28
atualizado: 2026-12-28
tags:
  - central_tecnica
  - catalogo_git
  - ficha_repositorio
origem: "Segundo_Cerebro/02_WIKI/20_CENTRAL_TECNICA/27_CATALOGO_PROJETOS_GIT_BIBLIOTECAS/09_SCADA/FICHA_REPO_PYSCADA.md"
migrado_em: 2027-01-01
maturidade: a_classificar
---
# Ficha de repositório — PyScada

**Caminho:** Central técnica › [[HUB_CATALOGO_PROJETOS_GIT|Catálogo de projetos Git e bibliotecas]] › [[ACERVO_TECNICO_EP|Acervo técnico EP]] › PyScada

> [!info] Código clonado (`git clone --depth 1`) e lido **sem executar**. Pontos marcados *inferência* não foram confirmados.

## Identificação
| Campo | Valor |
|---|---|
| URL oficial | https://github.com/pyscada/PyScada (docs em pyscada.rtfd.io) |
| Mantenedor | Martin Schröder e Camille Lavayssiere (AUTHORS, pyproject.toml) |
| Commit / data | 8e2fc499b7f216fc3c0c0407842d9e18838f71cb / 2026-04-03 |
| Estado de manutenção | ativo em ritmo moderado (último commit 2026-04-03); classificador "Beta" no pyproject |
| Tamanho local | 540 arquivos, 15 MB |
| Licença | AGPL-3.0 (LICENSE e pyproject). **Copiar código: não** (e a AGPL alcança uso em rede) |
| Linguagens e frameworks | Python, Django 5.2, NumPy, SciPy, h5py, JavaScript (Flot, jQuery, Dexie, Bootstrap) |
| Documentação | README.rst, `docs/` (Sphinx: backend, frontend, instalação, Docker, Nginx, Grafana, protocolos, Raspberry Pi), CHANGELOG.txt |

## Arquitetura de software
Núcleo Django com processos *daemon* de aquisição (`pyscada/device.py`, `utils/scheduler.py`, BackgroundProcess no modelo) e workers por módulo (`event/worker.py`, `export/worker.py`, `mail`). Os **drivers de protocolo são pacotes separados** (PyScada-Modbus, OPC-UA, BACnet etc., repositórios à parte): **não estão neste clone**. Isso limita a análise aos módulos core, HMI, evento, exportação e e-mail. Há *templates* de projeto em `tests/`.

## Motor de tags
`pyscada/models.py`: `Variable` (variável/tag), `Device`, `DeviceProtocol`, `DeviceHandler`, `Scaling`, `Unit`, `Dictionary`, `VariableProperty`, `DataSource`; tarefas `DeviceReadTask` e `DeviceWriteTask`. Escalonamento, tipos inteiros de 32/64 bits e ordem de bytes (CHANGELOG). Qualidade detalhada: não verificado.

## Aquisição de dados
Dispositivos lidos por daemons com agendador próprio; escrita por fila de tarefas; cache em Redis/Channels opcional (`models.py` avisa quando o Redis não está disponível, *inferência*: uso para tempo real no HMI).

## Drivers e protocolos
Conforme README (módulos externos): Modbus TCP/RTU/ASCII (pyModbus), OPC UA (opcua-asyncio, "needs more tests"), BACnet/IP (em desenvolvimento), M-Bus (em desenvolvimento), 1-Wire, VISA, SMBus, GPIO, SML (medidores inteligentes), serial, webservice, Phant, PT104, sistema (SystemStat), EMS. Nenhum driver de energia de subestação (104/DNP3/61850).

## Sistema de alarmes
`Event` e `ComplexEvent` (com níveis, entradas e saídas), `RecordedEvent`, notificação por e-mail (`Mail`). Reconhecimento e ciclo ativo/normal: não verificado em detalhe.

## Historiador
Dados de variável gravados em banco Django (SQL), exportação CSV/HDF5 (`export/`), integração com Grafana (docs). Sem banco de séries temporais dedicado confirmado.

## Editor gráfico e sinópticos
HMI HTML5 montada no admin Django: Widgets, Page, View, `ControlPanel`, `Chart`, `Pie`, `CustomHTMLPanel`, **`ProcessFlowDiagram`** (hmi/models.py), temas e permissões por grupo (`GroupDisplayPermission`). Sem editor SVG livre confirmado.

## APIs e integrações
Django views, Grafana, exportação, e-mail, módulo de scripting (externo). API REST dedicada: não verificado.

## Autenticação e segurança
Autenticação e grupos do Django, permissões de visualização por grupo (hmi). Auditoria específica: não verificado.

## Testes e exemplos
`tests/` traz apenas scripts shell e *project templates* (zips), e um `tests.py` pequeno; cobertura baixa. Não executado.

## O que a EP pode desenvolver em arquitetura própria
1. Ideia de **modelo de configuração via admin** (Device/Variable/Scaling) para o cadastro de tags e drivers da EP SCADA.
2. Eventos complexos com entradas/saídas/níveis: conceito para regras compostas de alarme.
3. Exportação CSV/HDF5 e integração Grafana como requisito mínimo de historiador.
4. Uso de Django admin como protótipo de backoffice é rápido, mas a EP usa FastAPI: apenas inspiração.
Nada de código (AGPL).

## Limitações, dependências e riscos
- AGPL-3.0 (copyleft de rede).
- Drivers em repositórios externos, com maturidade variável (README admite OPC UA/BACnet/M-Bus pouco testados).
- Baixa cobertura de testes; Django 5.2 fixo; escala modesta (*inferência*).
- Sem protocolos de energia.

## Relacionados
- [[ACERVO_TECNICO_EP]]
- [[HUB_PLATAFORMAS_SCADA_IIOT]]
- [[HUB_SCADA_IHM_DCS]]
- [[HUB_ALARMES_EVENTOS]]
- [[HUB_TAGS_DRIVERS]]
- [[HUB_MODBUS]]
- [[HUB_OPC_UA]]
