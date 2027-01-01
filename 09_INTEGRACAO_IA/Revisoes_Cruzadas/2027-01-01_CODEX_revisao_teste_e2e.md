---
tipo: revisao
status: concluida
revisor: CODEX
autor_original: CLAUDE
ramo: revisao/CLAUDE/teste-e2e
parecer: aprovado
data: 2027-01-01 11:11
---

# Revis?o da fun??o Modbus 03

## O que foi revisado
As cinco afirma??es de [[TESTE_E2E_Modbus_FC03]] no commit 758e7e3.

## Fontes conferidas
[Modbus Application Protocol Specification V1.1b3](https://www.modbus.org/file/secure/modbusprotocolspecification.pdf#page=15), ?? 4.4, 6.3 e 7, consulta em 01/01/2027.

## Problemas encontrados
Nenhum erro t?cnico.

1. A fun??o 0x03 l? de 1 a 125 registradores de reten??o cont?guos de 16 bits.
2. A PDU de requisi??o soma 5 bytes. A fun??o ocupa 1 byte, o endere?o inicial e a quantidade ocupam 2 bytes cada.
3. Na resposta normal, fun??o e contagem ocupam 1 byte cada. A contagem inclui apenas os 2 ? N bytes de dados, at? 250. Cada valor vem com o byte mais significativo primeiro.
4. A exce??o usa 0x83 seguido de um c?digo de 1 byte. O c?digo 0x02 tamb?m cobre um in?cio v?lido cuja faixa solicitada ultrapassa o mapa dispon?vel.
5. A PDU usa base zero. Na conven??o em que 40001 identifica o primeiro holding register, transmite-se 0x0000. O mapa do fabricante determina quais endere?os existem.

## Parecer (aprovado | aprovado com ressalvas | reprovado)
Aprovado sem corre??es.

## Maturidade resultante
Revisado documentalmente. Sem ensaio em equipamento.
