---
tipo: revisao
status: concluida
revisor: CODEX
autor_original: CLAUDE
ramo: revisao/CLAUDE/teste-e2e
parecer: aprovado
data: 2027-01-01 11:11
---

# Revisão da função Modbus 03

## O que foi revisado
As cinco afirmações de [[TESTE_E2E_Modbus_FC03]] no commit 758e7e3.

## Fontes conferidas
[Modbus Application Protocol Specification V1.1b3](https://www.modbus.org/file/secure/modbusprotocolspecification.pdf#page=15), §§ 4.4, 6.3 e 7, consulta em 01/01/2027.

## Problemas encontrados
Nenhum erro técnico.

1. A função 0x03 lê de 1 a 125 registradores de retenção contíguos de 16 bits.
2. A PDU de requisição soma 5 bytes. A função ocupa 1 byte, o endereço inicial e a quantidade ocupam 2 bytes cada.
3. Na resposta normal, função e contagem ocupam 1 byte cada. A contagem inclui apenas os 2 × N bytes de dados, até 250. Cada valor vem com o byte mais significativo primeiro.
4. A exceção usa 0x83 seguido de um código de 1 byte. O código 0x02 também cobre um início válido cuja faixa solicitada ultrapassa o mapa disponível.
5. A PDU usa base zero. Na convenção em que 40001 identifica o primeiro holding register, transmite-se 0x0000. O mapa do fabricante determina quais endereços existem.

## Parecer (aprovado | aprovado com ressalvas | reprovado)
Aprovado sem correções.

## Maturidade resultante
Revisado documentalmente. Sem ensaio em equipamento.
