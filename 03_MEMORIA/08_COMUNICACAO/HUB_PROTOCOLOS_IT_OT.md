---
tipo: hub
area: protocolos
dominio: "04_PROTOCOLOS"
migrado_de: "02_PROTOCOLOS_IT_OT"
status: rascunho
fonte:
  - "estrutura de navegação criada em 2026-12-28; sem conteúdo técnico próprio"
confianca: baixa
criado: 2026-12-28
atualizado: 2026-12-28
tags:
  - central_tecnica
  - hub
  - protocolos
  - protocolos_it_ot
origem: "Segundo_Cerebro/02_WIKI/20_CENTRAL_TECNICA/04_PROTOCOLOS/HUB_PROTOCOLOS_IT_OT.md"
migrado_em: 2027-01-01
maturidade: a_classificar
---

# Protocolos e redes IT/OT

> [!info] Hub de navegação da Central técnica · **rascunho** · criado em 2026-12-28.
> Organiza o assunto e aponta para as notas canônicas. **Não é documentação técnica validada**: fatos técnicos valem só onde houver fonte, nas notas linkadas.

**Caminho:** [[CENTRAL_TECNICA|Central técnica]] › Protocolos e redes IT/OT

## Escopo
Protocolos de comunicação industriais e de TI usados em automação, energia, saneamento e supervisão: camada física, mapas de dados, diagnóstico e integração.

## Subáreas (pastas filhas)
- [[HUB_MODBUS|Modbus (visão geral)]]
- [[HUB_MQTT|MQTT]]
- [[HUB_OPC_UA|OPC UA]]
- [[HUB_PROFINET|PROFINET]]
- [[HUB_PROFIBUS|PROFIBUS]]
- [[HUB_ETHERNET_IP|EtherNet/IP]]
- [[HUB_ETHERCAT|EtherCAT]]
- [[HUB_CAN_CANOPEN|CAN, CANopen e J1939]]
- [[HUB_BACNET|BACnet]]
- [[HUB_DNP3|DNP3]]
- [[HUB_IEC_60870_5_104|IEC 60870-5-104]]
- [[HUB_IEC_61850|IEC 61850]]
- [[HUB_SNMP|SNMP]]
- [[HUB_TCP_IP|TCP/IP]]
- [[HUB_LORAWAN|LoRaWAN]]

### Famílias e fundamentos (criados em 2026-12-28, integração global)
Agrupam os hubs acima por natureza e guardam as fichas a desenvolver; o pai físico de cada hub acima continua sendo esta página.
- [[HUB_FAMILIA_CAMADA_FISICA_E_ACESSO|Família: camada física e tecnologia de acesso (não são protocolos)]]
- [[HUB_FAMILIA_PROTOCOLOS_INDUSTRIAIS|Família: protocolos industriais]]
- [[HUB_FAMILIA_PROTOCOLOS_ENERGIA|Família: energia e utilidades]]
- [[HUB_FAMILIA_PROTOCOLOS_PREDIAIS|Família: predial]]
- [[HUB_FAMILIA_PROTOCOLOS_IOT_APLICACAO|Família: IoT e aplicação (CoAP, LwM2M, HTTP/REST, WebSocket, AMQP, DDS, gRPC)]]
- [[HUB_FAMILIA_PROTOCOLOS_LPWAN_RADIO|Família: LPWAN e pilhas de rádio]]
- [[HUB_FAMILIA_REDES_IP_SERVICOS|Família: redes IP e serviços (NTP/PTP)]]
- [[HUB_FUNDAMENTOS_COMUNICACAO|Fundamentos: framing, CRC, endianness, mapas, codecs, conversão, bibliotecas, testes offline]]

## Subtemas a desenvolver
- camada física e cabeamento
- mapas de registros/objetos
- diagnóstico de comunicação
- gateways e conversão de protocolos

## Cobertura planejada (super lista de 2026-12-28)
Lista de assuntos a organizar neste domínio. Texto simples, sem links, para não inflar o grafo; vira hub só quando houver fonte ou uso real.
- Industriais: Modbus RTU/ASCII/TCP e mapas de registros, OPC UA/DA, PROFINET, PROFIBUS, EtherNet/IP (CIP), EtherCAT, CANopen, J1939, DeviceNet, IO-Link, HART, CC-Link, AS-i, S7, FINS.
- Energia e utilidades: DNP3, IEC 60870-5-101/104, IEC 61850, DLMS/COSEM.
- Predial e IoT: BACnet, KNX, LoRaWAN, Zigbee, BLE, CoAP, MQTT e Sparkplug B.
- TI: TCP/UDP, HTTP/REST, WebSocket, gRPC, SNMP, NTP/PTP, AMQP, DDS.
- Fundamentos transversais: enquadramento (framing), CRC, endianness e ordem de palavras.

## Relações com outros temas
- Relações entre domínios: ver *Mapa de relações entre domínios* (Central técnica).

## O que já existe no cofre
- Nada específico ainda.

## Fontes
- **Presentes no cofre:** nenhuma específica.
- **Pendentes:** documentação oficial (manuais, normas, notas de versão) a fornecer e ingerir. Ver *Fila de ingestão* e *Catálogo de fontes* nos mapas da Central técnica.

## Lacunas
- Sem fonte técnica no cofre; tema organizado para estudo e ingestão futura.

## Classificação de validação
- Esta página: estrutura de navegação, **sem conteúdo técnico validado** (confiança baixa).
