---
tipo: hub
area: redes_industriais_ot
dominio: "03_REDES_INDUSTRIAIS_OT"
status: rascunho
fonte:
  - "estrutura de navegação criada em 2026-12-28 (integração global, tx_20261228_180839_9d9c60); sem conteúdo técnico próprio"
confianca: baixa
criado: 2026-12-28
atualizado: 2026-12-28
tags:
  - central_tecnica
  - hub
  - redes_industriais_ot
  - ethernet
origem: "Segundo_Cerebro/02_WIKI/20_CENTRAL_TECNICA/03_REDES_INDUSTRIAIS_OT/ETHERNET_INDUSTRIAL/HUB_ETHERNET_INDUSTRIAL.md"
migrado_em: 2027-01-01
maturidade: a_classificar
---

# Ethernet industrial

> [!info] Hub de navegação da Central técnica · **rascunho** · criado em 2026-12-28.
> Organiza o assunto e aponta para as notas canônicas. **Não é documentação técnica validada**: fatos técnicos valem só onde houver fonte, nas notas linkadas. Itens marcados *confirmar* ou *a verificar* são inferência do modelo.

**Caminho:** Central técnica › [[HUB_REDES_INDUSTRIAIS|Redes industriais (OT)]] › Ethernet industrial

## Escopo
Ethernet aplicada a chão de fábrica: meios físicos e conectores industriais, switches, topologias, redundância e requisitos de tempo real dos protocolos que rodam sobre ela.

## Não confundir
Ethernet industrial é infraestrutura (camadas 1–2); PROFINET, EtherNet/IP e Modbus TCP são protocolos (domínio 04).

## Subáreas (pastas filhas)
- [[HUB_SWITCHES_INDUSTRIAIS_POE|Switches industriais e PoE]]
- [[HUB_REDUNDANCIA_REDES_INDUSTRIAIS|Redundância (MRP, PRP, HSR, RSTP)]]
- [[HUB_TOPOLOGIAS_REDES_INDUSTRIAIS|Topologias (estrela, anel, barramento)]]

## Fichas a desenvolver
Texto simples (sem nota própria) até haver fonte ou uso real.

| Tema | Situação | Fonte |
|---|---|---|
| conectores industriais (M12, RJ45 industrial) | a desenvolver | pendente |
| requisitos de determinismo | a desenvolver | pendente |
| segmentação por VLAN | a desenvolver | pendente |
| PoE em campo | a desenvolver | pendente |

## Roteiro
1. Reunir documentação oficial (normas, especificações, manuais) e registrar na *Fila de ingestão*.
2. Ingerir pelo procedimento INGEST e criar notas canônicas com fonte e confiança.
3. Promover fichas a notas próprias só quando houver conteúdo verificado ou uso real em projeto.

## Relações com outros temas
- [[HUB_ETHERNET_IP|EtherNet/IP]] — protocolo industrial sobre Ethernet
- [[HUB_PROFINET|PROFINET]] — protocolo industrial sobre Ethernet
- [[HUB_SEGMENTACAO_OT|Segmentação de redes OT]] — separação IT/OT começa na rede Ethernet

## O que já existe no cofre
- Nada específico ainda.

## Fontes
- **Presentes no cofre:** nenhuma específica.
- **Pendentes:** documentação oficial a fornecer e ingerir. Ver *Fila de ingestão* e *Catálogo de fontes* nos mapas da Central técnica.

## Lacunas
- Sem fonte técnica no cofre; tema organizado para estudo e ingestão futura. Nenhuma instalação ou equipamento real associado.

## Classificação de validação
- Esta página: estrutura de navegação, **sem conteúdo técnico validado** (confiança baixa).
