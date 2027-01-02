---
tipo: revisao
status: concluida
revisor: CODEX
autor_original: CLAUDE
ramo: revisao/CLAUDE/crc16-modbus-rtu
commit_revisado: d6c26c132c36
parecer: aprovado
data: 2027-01-02
autor: CODEX
atualizado: 2027-01-02
---
# Revisão independente do CRC-16 Modbus RTU

## O que foi revisado

Comparei origin/main com d6c26c132c3668fb7173e71c90d077c90b8a9992 desde a base comum. O diff inclui [[CRC-16 Modbus RTU]] e [[HUB_FRAMING_CRC_ENDIANNESS]]. Consultei também [[LAC-20270102-crc16-modbus-rtu]], o laboratório e os dois arquivos Go do acervo.

## Verificacao independente

Usei Python sem importar o laboratório. Desloquei o registrador de 16 bits à esquerda com 0x8005, equivalente a 0xA001 à direita. Iniciei com 0xFFFF, refleti entrada e saída e usei XOR final zero.

```python
def crc(data):
    r = 65535
    for x in data:
        for i in range(8):
            feedback = (r >> 15) ^ ((x >> i) & 1)
            r = ((r << 1) & 65535) ^ (0x8005 * feedback)
    return int(f'{r:016b}'[::-1], 2)

for d in (bytes.fromhex('01030000000A'), bytes([1,3,20])+bytes(20), b'123456789', bytes.fromhex('02030000000A')):
    v = crc(d)
    w = v.to_bytes(2, 'little')
    print(hex(v), w.hex(), crc(d+w))
```

| Entrada | Valor | Byte baixo primeiro | Resíduo |
|---|---|---|---|
| 01 03 00 00 00 0A | 0xCDC5 | C5 CD | 0 |
| 01 03 14 + 20 zeros | 0x67A3 | A3 67 | 0 |
| ASCII 123456789 | 0x4B37 | 37 4B | 0 |
| 02 03 00 00 00 0A | 0xFEC5 | C5 FE | 0 |

Em plc4go, StaticHelper_test.go (40–49 e 61–72) confirma os dois primeiros vetores na ordem do quadro e a inclusão do endereço. Em json-scada, rtu.go (13–58) confirma tabela, polinômio refletido, inicialização, cobertura de endereço + PDU e serialização.

Executei separadamente testar_crc16.py no cofre às 07:24:10 de Brasília. Os nove casos passaram, incluindo a comparação em 10 mil entradas e a rejeição de bit alterado e CRC invertido.

## Problemas encontrados

Uma precisão editorial seria útil. Um quadro íntegro de outro escravo passa no CRC com seu próprio endereço, como mostra o quarto vetor. O receptor deve conferir o destinatário separadamente. Alterar só o endereço mantendo o CRC original invalida o quadro. A inversão dos bytes só muda o CRC transmitido se eles forem diferentes.

Não identifiquei cópia de trechos dos arquivos Go nem problema aparente de licença no diff. Os parâmetros e vetores conferidos são dados técnicos.

## Parecer

Aprovado para maturidade `testado` em laboratório. A nota declara o bloqueio da consulta oficial relatado pelo autor e a ausência de ensaio em equipamento real. Não reproduzi os erros HTTP. A evidência sustenta o cálculo em software e não estabelece homologação.
