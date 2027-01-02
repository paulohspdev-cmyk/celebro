"""CRC-16/MODBUS - implementacao propria do Celebro (CLAUDE, 2027-01-02), so biblioteca padrao.
Laboratorio do ciclo de aprendizado LAC-20270102-crc16-modbus-rtu. Nao copiada de terceiros;
vetores de teste tirados de projetos de codigo aberto (ver testar_crc16.py).
Parametros: polinomio 0x8005 refletido (0xA001), valor inicial 0xFFFF, sem XOR final, entrada/saida refletidas.
No quadro RTU o CRC vai com o BYTE BAIXO PRIMEIRO."""


def crc16_bitwise(data: bytes) -> int:
    crc = 0xFFFF
    for b in data:
        crc ^= b
        for _ in range(8):
            crc = (crc >> 1) ^ 0xA001 if crc & 1 else crc >> 1
    return crc




def _tabela():
    t = []
    for i in range(256):
        c = i
        for _ in range(8):
            c = (c >> 1) ^ 0xA001 if c & 1 else c >> 1
        t.append(c)
    return t


_TABELA = _tabela()


def crc16_tabela(data: bytes) -> int:
    crc = 0xFFFF
    for b in data:
        crc = (crc >> 8) ^ _TABELA[(crc ^ b) & 0xFF]
    return crc


def anexar_crc(frame: bytes) -> bytes:
    c = crc16_tabela(frame)
    return frame + bytes([c & 0xFF, c >> 8])  # byte baixo primeiro


def crc_ok(frame: bytes) -> bool:
    return len(frame) >= 3 and crc16_tabela(frame[:-2]) == frame[-2] | (frame[-1] << 8)
