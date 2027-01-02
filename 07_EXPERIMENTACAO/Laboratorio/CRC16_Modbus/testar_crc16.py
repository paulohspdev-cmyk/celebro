"""Testes de laboratorio do CRC-16/MODBUS. Uso: py testar_crc16.py  (sai com 1 se algo falhar)."""
import os, random, sys, datetime as dt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from crc16_modbus import crc16_bitwise, crc16_tabela, anexar_crc, crc_ok
falhas = 0
def caso(nome, cond):
    global falhas
    falhas += not cond
    print(("OK    " if cond else "FALHA ") + nome)
print(f"Teste CRC-16/MODBUS - {dt.datetime.now():%Y-%m-%d %H:%M:%S} (horario local)")
# V1: 01 03 00 00 00 0A -> quadro termina em C5 CD
#     fontes: genmon tests/test_mymodbus.py (GPL-2.0), plc4x plc4net MessageCodecTests.cs e plc4go StaticHelper_test.go (Apache-2.0)
q = anexar_crc(bytes.fromhex("01030000000A"))
caso(f"V1 quadro 01 03 00 00 00 0A -> {q.hex(' ').upper()} (esperado final C5 CD)", q[-2:] == bytes([0xC5, 0xCD]))
caso("V1 valor numerico do CRC = 0xCDC5 (plc4go escreve 0xC5CD = bytes na ordem do quadro)", crc16_tabela(bytes.fromhex("01030000000A")) == 0xCDC5)
# V2: resposta 01 03 14 + 20 bytes zero -> plc4go 'want 0xA367' (ordem do quadro) => bytes A3 67
q2 = anexar_crc(bytes([1, 3, 20]) + bytes(20))
caso(f"V2 resposta 01 03 14 + 20x00 -> final {q2[-2:].hex(' ').upper()} (esperado A3 67)", q2[-2:] == bytes([0xA3, 0x67]))
# V3: vetor de verificacao do catalogo de CRCs: "123456789" -> 0x4B37 (CRC-16/MODBUS)
caso("V3 check '123456789' = 0x4B37", crc16_tabela(b"123456789") == 0x4B37)
# V4: o CRC cobre o endereco (plc4go TestRtuCrcCheckCoversTheAddress)
caso("V4 endereco 1 x 2 geram CRCs diferentes", crc16_tabela(bytes.fromhex("01030000000A")) != crc16_tabela(bytes.fromhex("02030000000A")))
# P1: bitwise == tabela em 10 000 entradas aleatorias
rnd = random.Random(2027)
iguais = all(crc16_bitwise(d) == crc16_tabela(d) for d in (bytes(rnd.randrange(256) for _ in range(rnd.randrange(1, 64))) for _ in range(10000)))
caso("P1 implementacao bit a bit == por tabela (10 000 entradas aleatorias)", iguais)
# P2: verificacao de quadro e deteccao de erro de 1 bit
caso("P2 crc_ok aceita quadro valido", crc_ok(q))
ruim = bytearray(q); ruim[3] ^= 0x01
caso("P2 crc_ok rejeita quadro com 1 bit trocado", not crc_ok(bytes(ruim)))
caso("P2 crc_ok rejeita CRC com bytes invertidos (alto primeiro)", not crc_ok(q[:-2] + q[-2:][::-1]))
print(f"falhas: {falhas}")
sys.exit(1 if falhas else 0)
