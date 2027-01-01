---
tipo: hub
area: redes_industriais_ot
dominio: "03_REDES_INDUSTRIAIS_OT"
status: rascunho
fonte:
  - "estrutura de navegação criada em 2026-12-28 (reestruturação em 28 domínios, tx_20261228_171711_9b0353); sem conteúdo técnico próprio"
confianca: baixa
criado: 2026-12-28
atualizado: 2026-12-28
tags:
  - central_tecnica
  - hub
  - redes_industriais_ot
  - interface_fisica
origem: "Segundo_Cerebro/02_WIKI/20_CENTRAL_TECNICA/03_REDES_INDUSTRIAIS_OT/INTERFACES_FISICAS_SERIAIS/HUB_INTERFACES_FISICAS_SERIAIS.md"
migrado_em: 2027-01-01
maturidade: a_classificar
---
# Interfaces físicas seriais (RS232, RS422, RS485, UART/TTL)

> [!info] Hub de navegação da Central técnica · **rascunho** · criado em 2026-12-28.
> Organiza o assunto e aponta para as notas canônicas. **Não é documentação técnica validada**: fatos técnicos valem só onde houver fonte, nas notas linkadas.

**Caminho:** Central técnica › [[HUB_REDES_INDUSTRIAIS|Redes industriais (OT)]] › Interfaces físicas seriais (RS232, RS422, RS485, UART/TTL)

## Escopo
Camada física dos enlaces seriais, separada dos protocolos que trafegam sobre ela (ex.: Modbus RTU sobre RS485). Compara RS232 (ponto a ponto, referência ao terra), RS422 (diferencial, um transmissor), RS485 a 2 e 4 fios (diferencial, multiponto) e UART/TTL (nível lógico de placa). Os fatos técnicos dependem de fonte ainda não ingerida.

## Subáreas (pastas filhas)
- [[HUB_RS485_SERIAL|RS485 e comunicação serial]]
- [[HUB_RS232|RS232]] *(criado em 2026-12-28, integração global)*
- [[HUB_RS422|RS422 e RS485 a 4 fios]]
- [[HUB_UART_TTL|UART e serial TTL]]
- [[HUB_USB_SERIAL|Conversores USB–serial]]

## Subtemas a desenvolver
- RS232: pinagem, DTE/DCE, cabos
- RS422 e RS485 a 4 fios
- RS485 a 2 fios: ver hub filho
- UART/TTL e adaptadores de nível
- conversores USB-serial, isoladores e repetidores
- gateways serial–Ethernet

## Relações com outros temas
- [[HUB_MODBUS_RTU|Modbus RTU]]
- [[HUB_IO_INTERFACES|Interfaces de I/O]]
- [[HUB_MICROCONTROLADORES|Microcontroladores e embarcados]]

## O que já existe no cofre
- [[Eletrônica]]
- [[Modbus]]

## Fontes
- **Presentes no cofre:** nenhuma específica.
- **Pendentes:** documentação oficial a fornecer e ingerir. Ver *Fila de ingestão* e *Catálogo de fontes* nos mapas da Central técnica.

## Lacunas
- Nenhuma norma ou manual de conversor no cofre. RS232/RS422/UART ainda sem hub próprio, por decisão de não criar notas vazias.

## Classificação de validação
- Esta página: estrutura de navegação, **sem conteúdo técnico validado** (confiança baixa).
