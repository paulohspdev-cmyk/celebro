---
tipo: hub
area: protocolos
dominio: "04_PROTOCOLOS"
status: rascunho
fonte:
  - "estrutura de navegação criada em 2026-12-28 (integração global, tx_20261228_180839_9d9c60); sem conteúdo técnico próprio"
confianca: baixa
criado: 2026-12-28
atualizado: 2026-12-28
tags:
  - central_tecnica
  - hub
  - protocolos
  - fundamentos
origem: "Segundo_Cerebro/02_WIKI/20_CENTRAL_TECNICA/04_PROTOCOLOS/FUNDAMENTOS_COMUNICACAO/FRAMING_CRC_ENDIANNESS/HUB_FRAMING_CRC_ENDIANNESS.md"
migrado_em: 2027-01-01
maturidade: a_classificar
---

# Enquadramento, CRC e endianness

> [!info] Hub de navegação da Central técnica · **rascunho** · criado em 2026-12-28.
> Organiza o assunto e aponta para as notas canônicas. **Não é documentação técnica validada**: fatos técnicos valem só onde houver fonte, nas notas linkadas. Itens marcados *confirmar* ou *a verificar* são inferência do modelo.

**Caminho:** Central técnica › [[HUB_FUNDAMENTOS_COMUNICACAO|Fundamentos de comunicação]] › Enquadramento, CRC e endianness

## Escopo
Como quadros são delimitados, como erros são detectados (CRC, LRC, checksum) e como valores multibyte são ordenados (ordem de bytes e de palavras).

## Fichas a desenvolver
Texto simples (sem nota própria) até haver fonte ou uso real.

| Tema | Situação | Fonte |
|---|---|---|
| delimitação de quadro | a desenvolver | pendente |
| CRC, LRC e checksum | [[CRC-16 Modbus RTU]] (CRC-16/MODBUS; LRC e checksum ainda a desenvolver) | parcial — testado em laboratório |
| ordem de bytes e de palavras (float/int32 em registradores) | a desenvolver | pendente |

## Roteiro
1. Reunir documentação oficial (normas, especificações, manuais) e registrar na *Fila de ingestão*.
2. Ingerir pelo procedimento INGEST e criar notas canônicas com fonte e confiança.
3. Promover fichas a notas próprias só quando houver conteúdo verificado ou uso real em projeto.

## Relações com outros temas
- [[HUB_MODBUS_RTU|Modbus RTU]] — caso prático: CRC e ordem de palavras em registradores

## O que já existe no cofre
- Nada específico ainda.

## Fontes
- **Presentes no cofre:** nenhuma específica.
- **Pendentes:** documentação oficial a fornecer e ingerir. Ver *Fila de ingestão* e *Catálogo de fontes* nos mapas da Central técnica.

## Lacunas
- Sem fonte técnica no cofre; tema organizado para estudo e ingestão futura. Nenhuma instalação ou equipamento real associado.

## Classificação de validação
- Esta página: estrutura de navegação, **sem conteúdo técnico validado** (confiança baixa).
