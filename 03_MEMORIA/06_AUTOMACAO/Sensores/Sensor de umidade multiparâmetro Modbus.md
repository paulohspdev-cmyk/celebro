---
tipo: equipamento
area: automacao
status: consolidado
fabricante: n/d
modelo: Soil Multi-parameter Sensor V2.2
categoria: sensor
fonte:
  - "racao/documentos/modbus sensor umidade.pdf"
confianca: alta
criado: 2026-12-21
atualizado: 2026-12-21
tags:
  - wiki
  - automacao
origem: "Segundo_Cerebro/02_WIKI/10_EQUIPAMENTOS/Sensor de umidade multiparâmetro Modbus.md"
migrado_em: 2027-01-01
maturidade: a_classificar
---

# Sensor de umidade multiparâmetro Modbus

Sensor de **solo**: temperatura, umidade, EC, NPK e pH. Modbus RTU RS485, endereço padrão **0x02**, 9600 8N1.

| Reg | Dado |
|---|---|
| 0x0000 | Temperatura (/10, complemento de 2) |
| 0x0001 | **Umidade** (/10: 0x0164 = 35,6%) |
| 0x0002 | Condutividade (µS/cm) |
| 0x0007 | pH (/10) |
| 0x0080 | Endereço do dispositivo |
| 0x0081 | Baud rate |

- Exatidão de ±3% na faixa de 10–40% (loam, 25 °C).

> [!warning] Validação
> É um manual de sensor de solo. O uso em ração depende de calibração. Fonte: `racao/Kit_Racao/SINAIS.md`.

- **Usado em:** [[SISTEMA_DE_RACAO]].
