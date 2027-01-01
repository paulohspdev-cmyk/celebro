---
tipo: hub
area: iot_iiot_telemetria_edge
dominio: "10_IOT_IIOT_TELEMETRIA_EDGE"
status: rascunho
fonte:
  - "estrutura de navegação criada em 2026-12-28 (integração global, tx_20261228_180839_9d9c60); sem conteúdo técnico próprio"
confianca: baixa
criado: 2026-12-28
atualizado: 2026-12-28
tags:
  - central_tecnica
  - hub
  - iot_iiot_telemetria_edge
  - iot
  - mqtt
origem: "Segundo_Cerebro/02_WIKI/20_CENTRAL_TECNICA/10_IOT_IIOT_TELEMETRIA_EDGE/BROKERS_COLETA/HUB_BROKERS_MQTT_COLETA.md"
migrado_em: 2027-01-01
maturidade: a_classificar
---

# Brokers MQTT e coleta de dados

> [!info] Hub de navegação da Central técnica · **rascunho** · criado em 2026-12-28.
> Organiza o assunto e aponta para as notas canônicas. **Não é documentação técnica validada**: fatos técnicos valem só onde houver fonte, nas notas linkadas. Itens marcados *confirmar* ou *a verificar* são inferência do modelo.

**Caminho:** Central técnica › [[HUB_IOT_IIOT_TELEMETRIA_EDGE|IoT, IIoT, telemetria e edge]] › Brokers MQTT e coleta de dados

## Escopo
Brokers MQTT e agentes de coleta. Telegraf é coletor/agente, não broker. Kafka e NATS (streaming) ficam no domínio de dados. Nada instalado.

## Fichas a desenvolver
Texto simples (sem nota própria) até haver fonte ou uso real.

| Tema | Situação | Fonte |
|---|---|---|
| Eclipse Mosquitto | a desenvolver | pendente |
| EMQX | a desenvolver | pendente |
| HiveMQ (edição CE) | a desenvolver | pendente |
| VerneMQ | a desenvolver | pendente |
| Telegraf (coletor) | a desenvolver | pendente |
| pontes e bridges entre brokers | a desenvolver | pendente |

## Roteiro
1. Reunir documentação oficial (normas, especificações, manuais) e registrar na *Fila de ingestão*.
2. Ingerir pelo procedimento INGEST e criar notas canônicas com fonte e confiança.
3. Promover fichas a notas próprias só quando houver conteúdo verificado ou uso real em projeto.

## Relações com outros temas
- [[HUB_MQTT|MQTT]] — protocolo atendido
- [[HUB_STREAMING_MENSAGERIA|Streaming e mensageria (domínio 18)]] — Kafka/NATS para volumes maiores
- [[HUB_INFLUXDB|InfluxDB]] — destino comum do Telegraf

## O que já existe no cofre
- Nada específico ainda.

## Fontes
- **Presentes no cofre:** nenhuma específica.
- **Pendentes:** documentação oficial a fornecer e ingerir. Ver *Fila de ingestão* e *Catálogo de fontes* nos mapas da Central técnica.

## Lacunas
- Sem fonte técnica no cofre; tema organizado para estudo e ingestão futura. Nenhuma instalação ou equipamento real associado.

## Classificação de validação
- Esta página: estrutura de navegação, **sem conteúdo técnico validado** (confiança baixa).
