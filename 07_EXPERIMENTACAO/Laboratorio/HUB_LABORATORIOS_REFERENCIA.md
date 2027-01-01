---
tipo: hub
area: laboratorios
dominio: "28_LABORATORIOS_PROJETOS_REFERENCIA"
status: rascunho
fonte:
  - "estrutura de navegação criada em 2026-12-28 (reestruturação em 28 domínios, tx_20261228_171711_9b0353); sem conteúdo técnico próprio"
confianca: baixa
criado: 2026-12-28
atualizado: 2026-12-28
tags:
  - central_tecnica
  - hub
  - laboratorios
  - laboratorio
origem: "Segundo_Cerebro/02_WIKI/20_CENTRAL_TECNICA/28_LABORATORIOS_PROJETOS_REFERENCIA/HUB_LABORATORIOS_REFERENCIA.md"
migrado_em: 2027-01-01
maturidade: a_classificar
---
# Laboratórios e projetos de referência

> [!info] Hub de navegação da Central técnica · **rascunho** · criado em 2026-12-28.
> Organiza o assunto e aponta para as notas canônicas. **Não é documentação técnica validada**: fatos técnicos valem só onde houver fonte, nas notas linkadas.

**Caminho:** [[CENTRAL_TECNICA|Central técnica]] › Laboratórios e projetos de referência

## Escopo
Laboratórios e projetos de referência **planejados**, para teste offline e isolado. Nada foi montado ou executado. Experimento não é homologação.

## Subáreas (pastas filhas)
- [[HUB_LAB_IOT_COMUNICACAO|Laboratório IoT e comunicação (planejado)]] *(criado em 2026-12-28, integração global)*

## Subtemas a desenvolver
- redes TI/OT
- SCADA com simulador Modbus
- IA local e RAG
- telemetria de geradores e elevatórias

## Cobertura planejada (super lista de 2026-12-28)
Lista de assuntos a organizar neste domínio. Texto simples, sem links, para não inflar o grafo; vira hub só quando houver fonte ou uso real.
- Laboratórios planejados (nada executado): redes TI/OT, SCADA, Modbus/OPC/MQTT/serial, CLP simulado, Arduino/Raspberry/ESP32, IA local e RAG, virtualização, telemetria de geradores e elevatórias, dashboards, sensores, bancada de testes, simulação e teste offline.

## Laboratórios planejados (nenhum montado)
| Laboratório | Domínios | Pré-requisitos |
|---|---|---|
| Redes TI/OT segmentadas | 01, 03, 20 | simulador (GNS3/EVE-NG) ou bancada isolada |
| Serial e Modbus RTU/TCP com simulador | 03, 04 | conversor USB/RS485, simulador Modbus |
| OPC UA e MQTT | 04, 10 | broker local, servidor OPC UA de teste |
| SCADA aberto (Rapid SCADA ou FUXA) | 09 | VM ou contêiner isolado |
| CLP simulado (OpenPLC ou CODESYS) | 07 | máquina isolada |
| Arduino, ESP32 e Raspberry Pi | 13 | placas físicas |
| IA local com RAG (Ollama e Open WebUI) | 19, 15 | host com GPU/CPU suficiente |
| Virtualização (Proxmox) | 15 | hardware dedicado |
| Telemetria de geradores e elevatórias | 06, 10, 22 | dados de teste, sem dados de cliente |
| Dashboards e séries temporais | 11, 18 | banco de séries temporais local |

Cada laboratório exige aprovação do Paulo para rede local, download e instalação; sempre isolado, sem equipamento de campo.

## Relações com outros temas
- [[HUB_ENGENHARIA_CAD_SIMULACAO|Engenharia, CAD e simulação]]
- Relações entre domínios: ver *Mapa de relações entre domínios* (Central técnica).

## O que já existe no cofre
- Nada específico ainda.

## Fontes
- **Presentes no cofre:** nenhuma específica.
- **Pendentes:** documentação oficial a fornecer e ingerir. Ver *Fila de ingestão* e *Catálogo de fontes* nos mapas da Central técnica.

## Lacunas
- Nenhum laboratório existe. Cada um precisa de aprovação do Paulo antes de rede, download ou instalação.

## Classificação de validação
- Esta página: estrutura de navegação, **sem conteúdo técnico validado** (confiança baixa).
