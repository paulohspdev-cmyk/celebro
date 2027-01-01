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
  - serial
  - embarcados
origem: "Segundo_Cerebro/02_WIKI/20_CENTRAL_TECNICA/03_REDES_INDUSTRIAIS_OT/INTERFACES_FISICAS_SERIAIS/UART_TTL/HUB_UART_TTL.md"
migrado_em: 2027-01-01
maturidade: a_classificar
---

# UART e serial TTL

> [!info] Hub de navegação da Central técnica · **rascunho** · criado em 2026-12-28.
> Organiza o assunto e aponta para as notas canônicas. **Não é documentação técnica validada**: fatos técnicos valem só onde houver fonte, nas notas linkadas. Itens marcados *confirmar* ou *a verificar* são inferência do modelo.

**Caminho:** Central técnica › [[HUB_INTERFACES_FISICAS_SERIAIS|Interfaces físicas seriais]] › UART e serial TTL

## Escopo
Serial assíncrona em nível lógico de placas e microcontroladores. Assuntos: níveis de tensão lógicos, adaptadores de nível, conversão para RS232/RS485 e uso em módulos de comunicação (rádio, celular, GPS).

## Não confundir
TTL aqui é nível lógico, não um protocolo; ligar direto a RS232/RS485 exige transceptor.

## Fichas a desenvolver
Texto simples (sem nota própria) até haver fonte ou uso real.

| Tema | Situação | Fonte |
|---|---|---|
| níveis lógicos e adaptadores de nível | a desenvolver | pendente |
| UART para RS485 (transceptores) | a desenvolver | pendente |
| UART em módulos de rádio e celular | a desenvolver | pendente |
| depuração por console serial | a desenvolver | pendente |

## Roteiro
1. Reunir documentação oficial (normas, especificações, manuais) e registrar na *Fila de ingestão*.
2. Ingerir pelo procedimento INGEST e criar notas canônicas com fonte e confiança.
3. Promover fichas a notas próprias só quando houver conteúdo verificado ou uso real em projeto.

## Relações com outros temas
- [[HUB_MICROCONTROLADORES|Microcontroladores]] — UART é periférico nativo dos microcontroladores
- [[HUB_ESP32|ESP32]] — placa citada no cofre como alvo de laboratório; usa UART para módulos externos
- [[HUB_ARDUINO|Arduino]] — console serial e módulos externos via UART

## O que já existe no cofre
- Nada específico ainda.

## Fontes
- **Presentes no cofre:** nenhuma específica.
- **Pendentes:** documentação oficial a fornecer e ingerir. Ver *Fila de ingestão* e *Catálogo de fontes* nos mapas da Central técnica.

## Lacunas
- Sem fonte técnica no cofre; tema organizado para estudo e ingestão futura. Nenhuma instalação ou equipamento real associado.

## Classificação de validação
- Esta página: estrutura de navegação, **sem conteúdo técnico validado** (confiança baixa).
