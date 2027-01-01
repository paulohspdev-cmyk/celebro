---
tipo: hub
area: catalogo_git
dominio: "27_CATALOGO_PROJETOS_GIT_BIBLIOTECAS"
status: rascunho
fonte:
  - "lista de candidatos montada em 2026-12-28 a partir da instrução da tarefa tx_20261228_171711_9b0353 e de conhecimento prévio do modelo; URLs e licenças NÃO verificadas"
confianca: baixa
criado: 2026-12-28
atualizado: 2026-12-28
tags:
  - central_tecnica
  - catalogo_git
  - pendencia
origem: "Segundo_Cerebro/02_WIKI/20_CENTRAL_TECNICA/27_CATALOGO_PROJETOS_GIT_BIBLIOTECAS/CATALOGO_REPOSITORIOS_CANDIDATOS.md"
migrado_em: 2027-01-01
maturidade: a_classificar
---
# Catálogo de repositórios candidatos

> [!success] **2026-12-28 21:38:** 31 repositórios foram verificados na fonte e clonados no acervo `D:/celebro_acervo/Codigo_Referencia/EP_ACERVO_TECNICO`, cada um com ficha. Lista completa, licenças e números: [[ACERVO_TECNICO_EP]]. As linhas abaixo dos itens clonados foram marcadas.

> [!info] **2026-12-31:** manifesto e fila de downloads dos SCADA e ferramentas pedidos (Mosquitto, Grafana, InfluxDB, PostgreSQL, Zabbix, OpenRemote, OpenPLC, OpenSCADA etc.), aguardando autorização → [[ACERVO_SCADA_EXPANSAO_20261231]].

**Caminho:** Central técnica › [[HUB_CATALOGO_PROJETOS_GIT|Catálogo de projetos Git e bibliotecas]] › Candidatos

> [!warning] **Nenhuma URL desta página está confirmada.** Os caminhos são hipóteses (memória do modelo) para orientar a verificação futura. Não clonar nem baixar sem passar pela fila. Os 6 repositórios confirmados têm ficha própria no catálogo.

Total: 106 candidatos em 15 domínios. Alertas de licença marcam casos conhecidos de licença **source-available** ou de mudança de licença; mesmo assim, confirmar no LICENSE da versão.

### 01 · [[HUB_REDES_COMPUTADORES_TI|Redes de computadores (TI)]]

| Projeto | Tipo | Upstream provável (**não verificado**) | Licença / alerta (a verificar) | Estado |
|---|---|---|---|---|
| OpenWrt | sistema para roteadores | git.openwrt.org (oficial; espelho no GitHub) | GPL-2.0 | candidato |
| OPNsense | firewall | github.com/opnsense/core | BSD-2 | candidato |
| pfSense CE | firewall | github.com/pfsense/pfsense | Apache-2.0 (verificar; edição Plus é comercial) | candidato |
| VyOS | roteador de software | github.com/vyos/vyos-1x | GPL (imagens LTS com restrições; verificar) | candidato |
| WireGuard | VPN | git.zx2c4.com (oficial) | GPL-2.0 (kernel) e outras | candidato |
| OpenVPN | VPN | github.com/OpenVPN/openvpn | GPL-2.0 | candidato |

### 03 · [[HUB_REDES_INDUSTRIAIS|Redes industriais (OT)]]

| Projeto | Tipo | Upstream provável (**não verificado**) | Licença / alerta (a verificar) | Estado |
|---|---|---|---|---|
| pySerial | biblioteca Python serial | github.com/pyserial/pyserial | a verificar | candidato |

### 04 · [[HUB_PROTOCOLOS_IT_OT|Protocolos de comunicação IT/OT]]

| Projeto | Tipo | Upstream provável (**não verificado**) | Licença / alerta (a verificar) | Estado |
|---|---|---|---|---|
| PyModbus | biblioteca Python Modbus | github.com/pymodbus-dev/pymodbus | a verificar | candidato |
| libmodbus | biblioteca C Modbus | github.com/stephane/libmodbus | LGPL (verificar) | candidato |
| minimalmodbus | biblioteca Python Modbus RTU | github.com/pyhys/minimalmodbus | a verificar | candidato |
| NModbus | biblioteca .NET Modbus | github.com/NModbus/NModbus | a verificar | candidato |
| modbus-tk | biblioteca Python Modbus | github.com/ljean/modbus-tk | a verificar | candidato |
| open62541 | pilha OPC UA em C | github.com/open62541/open62541 (**confirmado** 2026-12-28) | MPL-2.0 (confirmado) | **clonado** → [[FICHA_REPO_OPEN62541]] |
| asyncua (opcua-asyncio) | biblioteca Python OPC UA | github.com/FreeOpcUa/opcua-asyncio | LGPL (verificar) | candidato |
| Eclipse Paho (Python, C) | clientes MQTT | github.com/eclipse-paho (organização; verificar repositórios) | EPL/EDL (verificar) | candidato |
| Snap7 / python-snap7 | comunicação S7 | snap7: SourceForge; python-snap7: a localizar | LGPL (verificar) | candidato |
| libiec61850 / lib60870 | IEC 61850 e IEC 60870-5 | github.com/mz-automation | dupla licença GPL/comercial (verificar) | candidato |
| OpenDNP3 | pilha DNP3 | a localizar (projeto possivelmente arquivado) | a verificar | candidato |
| BACnet Stack | pilha BACnet em C | github.com/bacnet-stack/bacnet-stack | a verificar | candidato |
| SOEM | mestre EtherCAT aberto | github.com/OpenEtherCATsociety/SOEM | GPL com exceção (verificar) | candidato |
| CANopenNode / python-can | CANopen e CAN | github.com/CANopenNode/CANopenNode ; python-can: a localizar | a verificar | candidato |
| Wireshark | analisador de protocolos | gitlab.com/wireshark/wireshark (oficial; espelho no GitHub) | GPL-2.0 | candidato |

### 07 · [[HUB_AUTOMACAO_CONTROLE|Automação e controle]]

| Projeto | Tipo | Upstream provável (**não verificado**) | Licença / alerta (a verificar) | Estado |
|---|---|---|---|---|
| OpenPLC v3 | CLP aberto IEC 61131-3 | a localizar (organização do projeto mudou; verificar) | a verificar | candidato |
| Beremiz | IDE IEC 61131-3 | a localizar | a verificar | candidato |
| Eclipse 4diac | IEC 61499 | a localizar (projeto Eclipse) | EPL-2.0 (verificar) | candidato |

### 09 · [[HUB_SCADA_IHM_DCS|SCADA, IHM e DCS]]

| Projeto | Tipo | Upstream provável (**não verificado**) | Licença / alerta (a verificar) | Estado |
|---|---|---|---|---|
| Scada-LTS | SCADA aberto (derivado do Mango) | github.com/SCADA-LTS/Scada-LTS (**confirmado** 2026-12-28) | GPL-2.0 (confirmado) | **clonado** → [[FICHA_REPO_SCADA_LTS]] |
| OpenSCADA | SCADA aberto | site oficial oscada.org (fonte fora do GitHub; não baixado em 2026-12-28) | GPL (verificar) | candidato (ver [[ACERVO_TECNICO_EP]]) |

### 10 · [[HUB_IOT_IIOT_TELEMETRIA_EDGE|IoT, IIoT, telemetria e edge]]

| Projeto | Tipo | Upstream provável (**não verificado**) | Licença / alerta (a verificar) | Estado |
|---|---|---|---|---|
| Node-RED | fluxos e integração | github.com/node-red/node-red (**confirmado** 2026-12-28) | Apache-2.0 (confirmado) | **clonado** → [[FICHA_REPO_NODE_RED]] |
| Eclipse Mosquitto | broker MQTT | github.com/eclipse/mosquitto | EPL/EDL | candidato |
| EMQX | broker MQTT | github.com/emqx/emqx | **atenção**: versões recentes sob BSL (source-available) | candidato |
| Telegraf | agente de coleta | github.com/influxdata/telegraf | MIT | candidato |
| ChirpStack | servidor de rede LoRaWAN | github.com/chirpstack/chirpstack | MIT (verificar) | candidato |
| Home Assistant | automação residencial | github.com/home-assistant/core | Apache-2.0 | candidato |
| ESPHome | firmware para ESP | github.com/esphome/esphome | licença mista (verificar) | candidato |
| OpenRemote | plataforma IoT | github.com/openremote/openremote | AGPL (verificar) | candidato |
| Magistrala (ex-Mainflux?) | plataforma IoT | github.com/absmach/magistrala | relação com Mainflux **a confirmar** | candidato |
| EdgeX Foundry | plataforma edge | github.com/edgexfoundry | Apache-2.0 | candidato |
| Eclipse Kura | gateway IoT Java | github.com/eclipse/kura | EPL-2.0 | candidato |

### 11 · [[HUB_OBSERVABILIDADE|Monitoramento e observabilidade]]

| Projeto | Tipo | Upstream provável (**não verificado**) | Licença / alerta (a verificar) | Estado |
|---|---|---|---|---|
| Grafana | painéis | github.com/grafana/grafana | **AGPL-3.0** | candidato |
| Zabbix | monitoração | git.zabbix.com (oficial; espelho no GitHub) | **AGPL-3.0** desde a 7.0 (verificar) | candidato |
| Prometheus | métricas | github.com/prometheus/prometheus | Apache-2.0 | candidato |
| VictoriaMetrics | séries temporais | github.com/VictoriaMetrics/VictoriaMetrics | Apache-2.0 (edição enterprise separada) | candidato |
| Grafana Loki | logs | github.com/grafana/loki | AGPL-3.0 | candidato |
| OpenTelemetry Collector | telemetria | github.com/open-telemetry/opentelemetry-collector | Apache-2.0 | candidato |
| LibreNMS | monitoração de rede | github.com/librenms/librenms | GPL-3.0 | candidato |
| NetBox | inventário de rede (DCIM/IPAM) | github.com/netbox-community/netbox | Apache-2.0 | candidato |
| Uptime Kuma | monitoração de disponibilidade | github.com/louislam/uptime-kuma | MIT | candidato |
| ntopng | análise de tráfego | github.com/ntop/ntopng | GPL (edições comerciais separadas) | candidato |

### 13 · [[HUB_ELETRONICA_EMBARCADOS|Eletrônica e embarcados]]

| Projeto | Tipo | Upstream provável (**não verificado**) | Licença / alerta (a verificar) | Estado |
|---|---|---|---|---|
| Arduino IDE 2 | IDE | github.com/arduino/arduino-ide | AGPL-3.0 (verificar) | candidato |
| ArduinoCore-avr | núcleo de placas AVR | github.com/arduino/ArduinoCore-avr | LGPL (verificar) | candidato |
| arduino-esp32 | núcleo Arduino para ESP32 | github.com/espressif/arduino-esp32 | a verificar | candidato |
| ESP-IDF | SDK oficial Espressif | github.com/espressif/esp-idf | Apache-2.0 | candidato |
| Raspberry Pi Pico SDK | SDK do RP2040/RP2350 | github.com/raspberrypi/pico-sdk | BSD-3 | candidato |
| Raspberry Pi Linux | kernel do Raspberry Pi OS | github.com/raspberrypi/linux | GPL-2.0 | candidato |
| MicroPython | Python para microcontroladores | github.com/micropython/micropython | MIT | candidato |
| CircuitPython | Python para microcontroladores | github.com/adafruit/circuitpython | MIT | candidato |
| PlatformIO Core | ferramenta de build embarcado | github.com/platformio/platformio-core | Apache-2.0 | candidato |
| FreeRTOS-Kernel | RTOS | github.com/FreeRTOS/FreeRTOS-Kernel | MIT | candidato |
| Zephyr | RTOS | github.com/zephyrproject-rtos/zephyr | Apache-2.0 | candidato |
| KiCad | CAD de PCB | gitlab.com/kicad/code/kicad | GPL-3.0 | candidato |

### 14 · [[HUB_INFRAESTRUTURA_TI|Sistemas operacionais e infraestrutura]]

| Projeto | Tipo | Upstream provável (**não verificado**) | Licença / alerta (a verificar) | Estado |
|---|---|---|---|---|
| restic | backup | github.com/restic/restic | BSD-2 | candidato |
| BorgBackup | backup | github.com/borgbackup/borg | BSD-3 | candidato |
| OpenMediaVault | NAS | a localizar | a verificar | candidato |
| TrueNAS | NAS | a localizar | verificar edições | candidato |

### 15 · [[HUB_SERVIDORES_VIRTUALIZACAO|Virtualização, contêineres e homelab]]

| Projeto | Tipo | Upstream provável (**não verificado**) | Licença / alerta (a verificar) | Estado |
|---|---|---|---|---|
| Proxmox VE e Proxmox Backup Server | virtualização e backup | git.proxmox.com (servidor oficial; não usa GitHub como upstream; confirmar) | AGPL-3.0 (verificar) | candidato |
| Moby (Docker Engine) | contêineres | github.com/moby/moby | Apache-2.0 (Docker Desktop é comercial) | candidato |
| Podman | contêineres | github.com/containers/podman | Apache-2.0 | candidato |
| K3s | Kubernetes leve | github.com/k3s-io/k3s | Apache-2.0 | candidato |
| OpenTofu | infraestrutura como código | github.com/opentofu/opentofu | MPL-2.0 (Terraform passou a BSL) | candidato |
| Ansible | automação de configuração | github.com/ansible/ansible | GPL-3.0 | candidato |
| Caddy | servidor web e proxy reverso | github.com/caddyserver/caddy | Apache-2.0 | candidato |
| Traefik | proxy reverso | github.com/traefik/traefik | MIT | candidato |

### 17 · [[HUB_ENGENHARIA_SOFTWARE|Engenharia de software]]

| Projeto | Tipo | Upstream provável (**não verificado**) | Licença / alerta (a verificar) | Estado |
|---|---|---|---|---|
| Forgejo / Gitea | forja Git auto-hospedada | codeberg.org/forgejo/forgejo ; github.com/go-gitea/gitea | GPL-3.0 (Forgejo) / MIT (Gitea) | candidato |

### 18 · [[HUB_BANCOS_DE_DADOS|Dados e bancos de dados]]

| Projeto | Tipo | Upstream provável (**não verificado**) | Licença / alerta (a verificar) | Estado |
|---|---|---|---|---|
| PostgreSQL | banco relacional | git.postgresql.org (oficial; espelho no GitHub) | PostgreSQL License | candidato |
| TimescaleDB | séries temporais | github.com/timescale/timescaledb | **atenção**: partes sob licença Timescale (TSL) | candidato |
| InfluxDB | séries temporais | github.com/influxdata/influxdb | MIT/Apache (varia por versão; verificar) | candidato |
| QuestDB | séries temporais | github.com/questdb/questdb | Apache-2.0 | candidato |
| DuckDB | analítico embarcado | github.com/duckdb/duckdb | MIT | candidato |
| Redis / Valkey | chave-valor | github.com/redis/redis ; github.com/valkey-io/valkey | **atenção**: Redis mudou de licença mais de uma vez; Valkey é BSD | candidato |
| NATS | mensageria | github.com/nats-io/nats-server | Apache-2.0 | candidato |

### 19 · [[HUB_IA_AGENTES|Inteligência artificial]]

| Projeto | Tipo | Upstream provável (**não verificado**) | Licença / alerta (a verificar) | Estado |
|---|---|---|---|---|
| llama.cpp | inferência local | github.com/ggml-org/llama.cpp | MIT | candidato |
| vLLM | inferência em GPU | github.com/vllm-project/vllm | Apache-2.0 | candidato |
| LocalAI | API local compatível | github.com/mudler/LocalAI | MIT | candidato |
| ONNX Runtime | inferência | github.com/microsoft/onnxruntime | MIT | candidato |
| AnythingLLM | interface e RAG | github.com/Mintplex-Labs/anything-llm | MIT | candidato |
| LibreChat | interface de chat | github.com/danny-avila/LibreChat | MIT | candidato |
| n8n | automação de fluxos | github.com/n8n-io/n8n | **atenção**: Sustainable Use License (source-available, não OSI) | candidato |
| Dify | plataforma de apps LLM | github.com/langgenius/dify | **atenção**: licença própria com restrições | candidato |
| Flowise | fluxos LLM | github.com/FlowiseAI/Flowise | Apache-2.0 (verificar) | candidato |
| LangGraph / LangChain | orquestração | github.com/langchain-ai | MIT | candidato |
| LlamaIndex | RAG | github.com/run-llama/llama_index | MIT | candidato |
| Haystack | RAG | github.com/deepset-ai/haystack | Apache-2.0 | candidato |
| CrewAI / AutoGen / OpenHands | agentes | a localizar (verificar cada um) | a verificar | candidato |
| Qdrant / Chroma / pgvector / FAISS / Milvus / Weaviate | bancos vetoriais | a localizar (verificar cada um) | a verificar | candidato |
| Tesseract / PaddleOCR | OCR | github.com/tesseract-ocr/tesseract ; PaddleOCR: a localizar | Apache-2.0 | candidato |
| OpenCV / PyTorch | visão e aprendizado | github.com/opencv/opencv ; github.com/pytorch/pytorch | Apache-2.0 / BSD | candidato |

### 20 · [[HUB_CIBERSEGURANCA|Cibersegurança defensiva TI/OT]]

| Projeto | Tipo | Upstream provável (**não verificado**) | Licença / alerta (a verificar) | Estado |
|---|---|---|---|---|
| Suricata / Zeek / Wazuh | monitoração defensiva | a localizar (verificar cada um) | a verificar | candidato |

### 24 · [[HUB_ENGENHARIA_CAD_SIMULACAO|Engenharia, CAD e simulação]]

| Projeto | Tipo | Upstream provável (**não verificado**) | Licença / alerta (a verificar) | Estado |
|---|---|---|---|---|
| QElectroTech | CAD elétrico | a localizar | GPL (verificar) | candidato |
| FreeCAD | CAD 3D | github.com/FreeCAD/FreeCAD | LGPL | candidato |
| OpenModelica | simulação | github.com/OpenModelica/OpenModelica | OSMC-PL/GPL (verificar) | candidato |
| OpenDSS | simulação de distribuição | SourceForge (oficial EPRI; confirmar) | a verificar | candidato |
| pandapower | análise de redes elétricas | github.com/e2nIEE/pandapower | BSD-3 | candidato |
| GridLAB-D / MATPOWER | simulação de energia | a localizar | a verificar | candidato |
| SimulIDE | simulação de eletrônica | a localizar | a verificar | candidato |
| GNS3 / Mininet | simulação de redes | github.com/GNS3 ; github.com/mininet/mininet | a verificar | candidato |
| diagrams.net / Mermaid / PlantUML | diagramas | github.com/jgraph/drawio ; github.com/mermaid-js/mermaid ; github.com/plantuml/plantuml | Apache-2.0 / MIT / GPL (verificar) | candidato |

## Candidatos acrescentados em 2026-12-28 (integração global IoT/comunicação)
Conferido contra as 106 entradas acima: nenhum destes estava listado. **Upstream não informado de propósito** (nem como hipótese); localizar e verificar na fila antes de qualquer uso. Nada clonado, baixado ou instalado.

| Projeto | Tipo | Domínio | Upstream | Licença | Estado |
|---|---|---|---|---|---|
| HiveMQ Community Edition | broker MQTT | 10 | a localizar | a verificar | candidato |
| VerneMQ | broker MQTT | 10 | a localizar | a verificar | candidato |
| Kaa | plataforma IoT | 10 | a localizar | a verificar | candidato |
| FIWARE (componentes) | plataforma IoT | 10 | a localizar | a verificar | candidato |
| Eclipse Ditto | digital twins | 10 | a localizar | a verificar | candidato |
| The Things Stack | servidor de rede LoRaWAN | 10 | a localizar | a verificar (edições) | candidato |
| Zigbee2MQTT | ponte Zigbee–MQTT | 02/10 | a localizar | a verificar | candidato |
| Eclipse Tahu | referência Sparkplug B | 04 | github.com/eclipse-tahu/tahu (**confirmado**) | EPL-2.0 (confirmado) | **clonado** → [[FICHA_REPO_ECLIPSE_TAHU]] |

Total do catálogo após este acréscimo: 114 candidatos (106 + 8). Fichas confirmadas continuam 6.

## Comerciais (só referência a material licenciado)
CODESYS, TIA Portal, Studio 5000, EcoStruxure, TwinCAT, Ignition, AVEVA/Wonderware, WinCC, Elipse E3/Power, FactoryTalk View, PcVue, VTScada, EPLAN, AutoCAD Electrical, VMware, LM Studio: sem repositório; registrar apenas documentação licenciada fornecida pelo Paulo.
