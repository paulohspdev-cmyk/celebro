---
tipo: hub
area: telecom_isp
dominio: "02_TELECOM_ISP"
status: rascunho
fonte:
  - "estrutura de navegação criada em 2026-12-28 (integração global, tx_20261228_180839_9d9c60); sem conteúdo técnico próprio"
confianca: baixa
criado: 2026-12-28
atualizado: 2026-12-28
tags:
  - central_tecnica
  - hub
  - telecom_isp
  - iot
  - conectividade
origem: "Segundo_Cerebro/02_WIKI/20_CENTRAL_TECNICA/02_TELECOM_ISP/CONECTIVIDADE_IOT/HUB_CONECTIVIDADE_IOT.md"
migrado_em: 2027-01-01
maturidade: a_classificar
---

# Conectividade IoT (tecnologias de acesso)

> [!info] Hub de navegação da Central técnica · **rascunho** · criado em 2026-12-28.
> Organiza o assunto e aponta para as notas canônicas. **Não é documentação técnica validada**: fatos técnicos valem só onde houver fonte, nas notas linkadas. Itens marcados *confirmar* ou *a verificar* são inferência do modelo.

**Caminho:** Central técnica › [[HUB_ISP_PROVEDORES|Telecom e provedores (ISP)]] › Conectividade IoT (tecnologias de acesso)

## Escopo
Lar canônico das tecnologias de acesso usadas por dispositivos IoT, organizadas por alcance e tipo de rede. Protocolos de aplicação ficam no domínio 04; arquitetura e plataformas no domínio 10.

## Não confundir
Tecnologia de acesso ≠ protocolo de aplicação. Ex.: LoRa (modulação, aqui) × LoRaWAN (protocolo de rede, domínio 04); NB-IoT (acesso, aqui) × MQTT/CoAP (aplicação, domínio 04).

## Subáreas (pastas filhas)
- [[HUB_RADIO_CURTO_ALCANCE|Rádio de curto alcance (BLE, Zigbee, Thread/Matter, Z-Wave, Wi-Fi HaLow, RFID/NFC, UWB)]]
- [[HUB_LPWAN|LPWAN (LoRa, Sigfox, mioty)]]
- [[HUB_CELULAR_IOT|Celular IoT (NB-IoT, LTE-M, 2G–5G, SIM/eSIM/APN)]]
- [[HUB_SATELITE_NTN|Satélite e NTN]]
- [[HUB_POWERLINE_COMUNICACAO|Comunicação pela rede elétrica (power line)]]

## Roteiro
1. Reunir documentação oficial (normas, especificações, manuais) e registrar na *Fila de ingestão*.
2. Ingerir pelo procedimento INGEST e criar notas canônicas com fonte e confiança.
3. Promover fichas a notas próprias só quando houver conteúdo verificado ou uso real em projeto.

## Relações com outros temas
- [[HUB_WIFI_RADIO_ENLACES|Wi-Fi, rádio e enlaces (domínio 01)]] — lar canônico de Wi-Fi LAN/WLAN, enlaces ponto a ponto/ponto-multiponto e mesh Wi-Fi
- [[HUB_ETHERNET_INDUSTRIAL|Ethernet industrial (domínio 03)]] — acesso cabeado (Ethernet, PoE, fibra) em campo
- [[HUB_FIBRA_FTTH_GPON|Fibra, FTTH e GPON]] — acesso óptico de provedor (hub irmão)

## O que já existe no cofre
- Nada específico ainda.

## Fontes
- **Presentes no cofre:** nenhuma específica.
- **Pendentes:** documentação oficial a fornecer e ingerir. Ver *Fila de ingestão* e *Catálogo de fontes* nos mapas da Central técnica.

## Lacunas
- Sem fonte técnica no cofre; tema organizado para estudo e ingestão futura. Nenhuma instalação ou equipamento real associado.

## Classificação de validação
- Esta página: estrutura de navegação, **sem conteúdo técnico validado** (confiança baixa).
