---
tipo: lacuna
status: consolidado
etapa: consolidado
maturidade: testado
atualizado: 2027-01-02
autor: CLAUDE
projeto: ["SISTEMA_DE_RACAO", "EP_MONITOR", "BIBLIOTECA_KINCO"]
prioridade: alta
fontes:
  - "https://reveng.sourceforge.io/crc-catalogue/16.htm (consultado 2027-01-02)"
  - "plc4x (Apache-2.0): plc4go/protocols/modbus/readwrite/model/StaticHelper_test.go; plc4net/test/modbus-test/MessageCodecTests.cs"
  - "json-scada (GPL-3.0): src/modbus-go/internal/mbcore/rtu.go"
  - "genmon (GPL-2.0): tests/test_mymodbus.py"
licenca: "código do laboratório escrito do zero pelo CLAUDE; de projetos GPL só fatos e vetores de teste"
revisado_por: [CODEX]
reavaliar_em: 2028-01-02
---

# LAC — Cálculo e ordem de bytes do CRC-16 no Modbus RTU

## 1. O que não sabíamos
O hub [[HUB_FRAMING_CRC_ENDIANNESS]] marcava "CRC, LRC e checksum — a desenvolver". Faltava, com evidência: parâmetros exatos do CRC-16 do Modbus RTU, ordem dos bytes no quadro e vetores de teste confiáveis.

## Por que importa
Os projetos de ração, EP Monitor e a biblioteca Kinco falam Modbus RTU por RS485. CRC errado ou com bytes invertidos = escravo que não responde, e o sintoma parece "cabo ruim".

## 2. Fonte oficial — BLOQUEADA
`modbus.org` (especificação *Modbus over Serial Line V1.02*) respondeu **HTTP 404/403** ao acesso automático em 2027-01-02 07:19. A especificação oficial **não foi consultada**. Consequência: esta lacuna não pode chegar a `homologado` por pesquisa; Paulo pode anexar o PDF oficial em `01_PERCEPCAO/Fontes_Oficiais` para fechar o item.
Fonte independente consultada: catálogo reveng — `width=16 poly=0x8005 init=0xffff refin=true refout=true xorout=0x0000 check=0x4b37 residue=0x0000 name="CRC-16/MODBUS"`, classificado como *attested*, "CRC presented low byte first".

## 3. Repositórios estudados (acervo local)
- `json-scada/src/modbus-go/internal/mbcore/rtu.go` — tabela, `0xFFFF`, "appends the CRC low byte first".
- `plc4x/plc4net/.../ModbusFrames.cs` — implementação bit a bit (`0xA001`, `0xFFFF`), byte baixo primeiro.
- `plc4x/plc4go/.../StaticHelper_test.go` e `genmon/tests/test_mymodbus.py` — vetores de teste.

## 4. Licenças
plc4x: Apache-2.0. json-scada: GPL-3.0. genmon: GPL-2.0. Nenhum código foi copiado: o laboratório foi escrito do zero; dos projetos GPL usamos apenas fatos (parâmetros) e vetores de teste.

## 5. Extraído
- Polinômio 0x8005 refletido (= 0xA001 no deslocamento à direita), valor inicial 0xFFFF, sem XOR final.
- O CRC cobre **endereço + PDU**.
- No quadro: **byte baixo primeiro**.
- Vetores: `01 03 00 00 00 0A` → quadro termina em `C5 CD`; resposta `01 03 14` + 20×`00` → termina em `A3 67`; `"123456789"` → `0x4B37`.

## 6. Comparação — divergência encontrada
O plc4go escreve o esperado como `0xC5CD` (bytes **na ordem do quadro**), enquanto o valor numérico do CRC é `0xCDC5`. Não é erro do plc4go, é convenção: quem comparar valores sem saber disso "acha" um CRC invertido. Registrado aqui para não confundir.

## 7–8. Laboratório e teste
Código: `07_EXPERIMENTACAO/Laboratorio/CRC16_Modbus/crc16_modbus.py` (bit a bit e por tabela).
Testes: `testar_crc16.py` → `evidencia_testes.txt`: **9/9 OK** (vetores V1–V4; bit a bit = tabela em 10 000 entradas aleatórias; rejeita 1 bit trocado e bytes invertidos).
Não testado: equipamento real (Kinco, balança, controlador) — fica para homologação com Paulo.

## 9. Revisão independente
Ramo `revisao/CLAUDE/crc16-modbus-rtu`. CODEX recalculou com código próprio (`0xCDC5`, `0x67A3`, `0x4B37`, byte baixo primeiro), conferiu o acervo e rodou o laboratório (9/9): **aprovado** — [[2027-01-02_CODEX_revisao_crc16_modbus_rtu]]. Merge `87bc3ec` (Commit-revisado `d6c26c1`).

## 10–11. Consolidação e reavaliação
Consolidado em 2027-01-02: nota em `03_MEMORIA/08_COMUNICACAO/Fundamentos_Comunicacao/Framing_CRC_Endianness/`, `maturidade: testado`, `reavaliar_em: 2028-01-02`.
