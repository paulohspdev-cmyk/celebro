---
tipo: ideia
data: 2026-12-21
status: nova
area: automacao
tags:
  - ideia
origem: "Segundo_Cerebro/05_MEMORIA/04_IDEIAS/IDEIA - Biblioteca de drivers Modbus Kinco reutilizáveis.md"
migrado_em: 2027-01-01
maturidade: a_classificar
---

# Biblioteca de drivers Modbus Kinco reutilizáveis

## Ideia
Generalizar o driver mestre multimodelo do [[EP_MONITOR]] num modelo reutilizável:
- tabela de blocos (FC, endereço, quantidade, destino) em Initial Data;
- máquina de estados `MBUSR`/`MBUSW`;
- contadores de diagnóstico.

## Por que vale a pena
Vários projetos leem equipamentos Modbus RTU: relés Pextron, soft starter SSA360, inversor Max500, sensores.

## Próximo passo
Documentar o padrão em [[KINCO - Padrões KincoBuilder e Modbus mestre]] e criar um projeto-modelo.
