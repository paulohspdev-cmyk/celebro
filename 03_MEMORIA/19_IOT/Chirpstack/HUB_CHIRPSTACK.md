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
  - lorawan
origem: "Segundo_Cerebro/02_WIKI/20_CENTRAL_TECNICA/10_IOT_IIOT_TELEMETRIA_EDGE/PLATAFORMAS_IOT/CHIRPSTACK/HUB_CHIRPSTACK.md"
migrado_em: 2027-01-01
maturidade: a_classificar
---

# ChirpStack

> [!info] Hub de navegação da Central técnica · **rascunho** · criado em 2026-12-28.
> Organiza o assunto e aponta para as notas canônicas. **Não é documentação técnica validada**: fatos técnicos valem só onde houver fonte, nas notas linkadas. Itens marcados *confirmar* ou *a verificar* são inferência do modelo.

**Caminho:** Central técnica › [[HUB_PLATAFORMAS_IOT|Plataformas IoT]] › ChirpStack

## Escopo
Servidor de rede LoRaWAN de código aberto: cadastro de gateways e dispositivos, decodificação de payload e integração (ex.: MQTT) com plataformas. Candidato no catálogo; nada instalado.

## Fichas a desenvolver
Texto simples (sem nota própria) até haver fonte ou uso real.

| Tema | Situação | Fonte |
|---|---|---|
| gateways e bridge | a desenvolver | pendente |
| perfis de dispositivo | a desenvolver | pendente |
| integração MQTT com plataformas | a desenvolver | pendente |
| decodificadores de payload | a desenvolver | pendente |

## Roteiro
1. Reunir documentação oficial (normas, especificações, manuais) e registrar na *Fila de ingestão*.
2. Ingerir pelo procedimento INGEST e criar notas canônicas com fonte e confiança.
3. Promover fichas a notas próprias só quando houver conteúdo verificado ou uso real em projeto.

## Relações com outros temas
- [[HUB_LORAWAN|LoRaWAN]] — protocolo atendido pelo servidor de rede
- [[HUB_BROKERS_MQTT_COLETA|Brokers MQTT]] — integração típica de saída
- [[HUB_THINGSBOARD|ThingsBoard]] — plataforma que pode receber dados do ChirpStack (integração a verificar)

## O que já existe no cofre
- Nada específico ainda.

## Fontes
- **Presentes no cofre:** nenhuma específica.
- **Pendentes:** documentação oficial a fornecer e ingerir. Ver *Fila de ingestão* e *Catálogo de fontes* nos mapas da Central técnica.

## Lacunas
- Sem fonte técnica no cofre; tema organizado para estudo e ingestão futura. Nenhuma instalação ou equipamento real associado.

## Classificação de validação
- Esta página: estrutura de navegação, **sem conteúdo técnico validado** (confiança baixa).
