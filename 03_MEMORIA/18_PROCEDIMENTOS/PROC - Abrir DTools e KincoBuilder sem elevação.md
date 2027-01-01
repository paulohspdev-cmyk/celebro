---
tipo: procedimento
area: automacao
versao: 1.0
atualizado: 2026-12-21
fonte:
  - "plc/CEREBRO.md §7"
tags:
  - procedimento
origem: "Segundo_Cerebro/02_WIKI/08_PROCEDIMENTOS/PROC - Abrir DTools e KincoBuilder sem elevação.md"
migrado_em: 2027-01-01
maturidade: a_classificar
---

# PROC - Abrir DTools e KincoBuilder sem elevação

## Objetivo
Permitir que o Windows MCP (e o próprio usuário) interaja com as janelas sem diálogo de UAC. Não altera o UAC.

## Passos (PowerShell)
```powershell
$env:__COMPAT_LAYER = 'RunAsInvoker'
& 'C:\Kinco\Kinco DTools V4.5\Kinco DTools.exe'
```

## Observações
- O KincoBuilder não aceita `.kpr` por linha de comando. Use File > Open.
