---
tipo: conhecimento
status: ativo
maturidade: testado
atualizado: 2027-01-02
autor: CLAUDE
fontes:
  - "https://reveng.sourceforge.io/crc-catalogue/16.htm (CRC-16/MODBUS, attested; consultado 2027-01-02)"
  - "plc4x (Apache-2.0) e json-scada/genmon (GPL) no acervo local: implementações e vetores de teste"
licenca: "texto e código próprios; de projetos GPL só fatos e vetores"
revisado_por: []
reavaliar_em: 2028-01-02
tags: [modbus, rtu, crc, rs485]
---

# CRC-16 do Modbus RTU

**Caminho:** [[HUB_FRAMING_CRC_ENDIANNESS|Enquadramento, CRC e endianness]] › CRC-16 Modbus RTU · ciclo de aprendizado: [[LAC-20270102-crc16-modbus-rtu]]

> [!info] Maturidade: **testado em laboratório** (simulação em Python + 4 fontes independentes). A especificação oficial do modbus.org não pôde ser acessada; não há teste em equipamento real. Não é `homologado`.

## Parâmetros

| Parâmetro | Valor |
|---|---|
| Polinômio | `0x8005` (refletido: `0xA001` no algoritmo com deslocamento à direita) |
| Valor inicial | `0xFFFF` |
| Reflexão de entrada e saída | sim |
| XOR final | `0x0000` |
| Abrange | endereço do escravo + PDU (função + dados) |
| Ordem no quadro | **byte baixo primeiro** |
| Valor de verificação (`"123456789"`) | `0x4B37` |

## Algoritmo (bit a bit)

```python
crc = 0xFFFF
for b in dados:                 # endereço + PDU
    crc ^= b
    for _ in range(8):
        crc = (crc >> 1) ^ 0xA001 if crc & 1 else crc >> 1
quadro = dados + bytes([crc & 0xFF, crc >> 8])   # baixo, depois alto
```

## Vetores de teste (conferidos)

| Quadro sem CRC | CRC (valor) | Bytes no quadro |
|---|---|---|
| `01 03 00 00 00 0A` (ler 10 holding registers a partir de 0) | `0xCDC5` | `C5 CD` |
| `01 03 14` + 20 × `00` (resposta) | `0x67A3` | `A3 67` |

## Armadilhas

- **Ordem dos bytes:** alguns códigos e testes escrevem o CRC "como aparece no quadro" (ex.: `0xC5CD`) e outros como valor numérico (`0xCDC5`). Ao comparar, confirme a convenção.
- Enviar o byte alto primeiro faz o escravo descartar o quadro em silêncio: parece problema de cabo/RS485.
- O CRC muda com o endereço: um quadro "deslocado" de outro escravo não passa na verificação.

## Evidência

Laboratório `07_EXPERIMENTACAO/Laboratorio/CRC16_Modbus/` — `testar_crc16.py` → `evidencia_testes.txt`: 9/9 OK (2027-01-02).
