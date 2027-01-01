---
tipo: hub
area: laboratorios
dominio: "28_LABORATORIOS_PROJETOS_REFERENCIA"
status: rascunho
fonte:
  - "estrutura de navegação criada em 2026-12-28 (integração global, tx_20261228_180839_9d9c60); sem conteúdo técnico próprio"
confianca: baixa
criado: 2026-12-28
atualizado: 2026-12-28
tags:
  - central_tecnica
  - hub
  - laboratorios
  - laboratorio
origem: "Segundo_Cerebro/02_WIKI/20_CENTRAL_TECNICA/28_LABORATORIOS_PROJETOS_REFERENCIA/LAB_IOT_COMUNICACAO/HUB_LAB_IOT_COMUNICACAO.md"
migrado_em: 2027-01-01
maturidade: a_classificar
---

# Laboratório IoT e comunicação (planejado)

> [!info] Hub de navegação da Central técnica · **rascunho** · criado em 2026-12-28.
> Organiza o assunto e aponta para as notas canônicas. **Não é documentação técnica validada**: fatos técnicos valem só onde houver fonte, nas notas linkadas. Itens marcados *confirmar* ou *a verificar* são inferência do modelo.

**Caminho:** Central técnica › [[HUB_LABORATORIOS_REFERENCIA|Laboratórios e projetos de referência]] › Laboratório IoT e comunicação (planejado)

## Escopo
Roteiros de laboratório planejados, nada montado: serial/Modbus com simulador, cadeia LoRaWAN → servidor de rede → MQTT → plataforma → banco → painel, e coleta OT → SCADA. Exige aprovação do Paulo para rede, download e instalação; sempre isolado, sem equipamento de campo.

## Fichas a desenvolver
Texto simples (sem nota própria) até haver fonte ou uso real.

| Tema | Situação | Fonte |
|---|---|---|
| simulador serial e Modbus (offline) | a desenvolver | pendente |
| cadeia LoRaWAN → ChirpStack → MQTT → ThingsBoard → banco → Grafana | a desenvolver | pendente |
| gateway Modbus → MQTT | a desenvolver | pendente |
| captura de tráfego OT | a desenvolver | pendente |

## Roteiro
1. Reunir documentação oficial (normas, especificações, manuais) e registrar na *Fila de ingestão*.
2. Ingerir pelo procedimento INGEST e criar notas canônicas com fonte e confiança.
3. Promover fichas a notas próprias só quando houver conteúdo verificado ou uso real em projeto.

## Relações com outros temas
- [[MAPA_FLUXOS_COMUNICACAO_IOT_OT|Mapa de fluxos IoT/OT]] — fluxos que os laboratórios exercitariam
- [[HUB_TESTES_OFFLINE_PROTOCOLOS|Testes offline de protocolos]] — métodos de teste usados

## O que já existe no cofre
- Nada específico ainda.

## Fontes
- **Presentes no cofre:** nenhuma específica.
- **Pendentes:** documentação oficial a fornecer e ingerir. Ver *Fila de ingestão* e *Catálogo de fontes* nos mapas da Central técnica.

## Lacunas
- Sem fonte técnica no cofre; tema organizado para estudo e ingestão futura. Nenhuma instalação ou equipamento real associado.

## Classificação de validação
- Esta página: estrutura de navegação, **sem conteúdo técnico validado** (confiança baixa).
