---
tipo: hub
area: automacao
status: consolidado
fonte:
  - "conhecimento geral (inferência)"
confianca: media
criado: 2026-12-21
atualizado: 2026-12-21
tags:
  - wiki
  - automacao
origem: "Segundo_Cerebro/02_WIKI/06_AUTOMACAO/01_PLC/PLC.md"
migrado_em: 2027-01-01
maturidade: a_classificar
---

# PLC

Controlador lógico programável.

## No contexto do Paulo
- PLCs **Kinco** integrados à IHM: MK043E-27DT (4,3") e MK070E-33DT (7"). Ver [[Kinco MK043E-27DT]] e [[Kinco MK070E-33DT]].
- Programação em IL com o KincoBuilder V8.5.0.13. Ver [[KINCO - Padrões KincoBuilder e Modbus mestre]].
- Memória V (`%VW`, `%VD`, `%VR`, `%VB`), faixa permanente K3, Initial Data, SM (bits de sistema, por exemplo SM0.7 = bateria baixa).

## Boas práticas registradas
- Compilar 0/0 não é homologar.
- Comandos físicos só mudam com validação de engenharia.
- Nunca fazer download sem autorização.
