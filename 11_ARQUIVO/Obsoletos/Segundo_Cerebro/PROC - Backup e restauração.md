---
tipo: procedimento
area: segundo_cerebro
versao: 1.0
atualizado: 2026-12-21
fonte:
  - "Segundo Cérebro"
tags:
  - procedimento
origem: "Segundo_Cerebro/02_WIKI/08_PROCEDIMENTOS/PROC - Backup e restauração.md"
migrado_em: 2027-01-01
maturidade: a_classificar
---

# PROC - Backup e restauração

## Backup automático
- **Agendamento:** tarefa do Windows `SegundoCerebro_Backup_Diario`, diária às 21:00. Se o PC estiver desligado no horário, roda assim que possível.
- **Script:** `09_SISTEMA/SCRIPTS/backup_segundo_cerebro.ps1`. Etapas:
  1. Lint e exportação de contexto.
  2. `git commit` local.
  3. Snapshot ZIP em `D:\Backup_Segundo_Cerebro\SNAPSHOTS`.
  4. Bundle Git em `D:\Backup_Segundo_Cerebro\GIT`.
  5. Log em `D:\Backup_Segundo_Cerebro\LOGS`.
- **Retenção:** 120 snapshots e 30 bundles. Os mais antigos dos backups gerados pelo script são removidos. As notas nunca são removidas.
- **Execução manual:** `powershell -ExecutionPolicy Bypass -File D:\Segundo_Cerebro\09_SISTEMA\SCRIPTS\backup_segundo_cerebro.ps1`

## Restaurar uma nota
```powershell
D:\Segundo_Cerebro\09_SISTEMA\SCRIPTS\restaurar_nota.ps1 -Nota "00_PAINEL/INICIO.md"
```
- A cópia sai em `D:\Backup_Segundo_Cerebro\RESTAURACOES\<data>\`. O original não é sobrescrito sem `-Sobrescrever`.
- **Pelo Git:** `git -C D:/Segundo_Cerebro log -- <nota>` e depois `git -C D:/Segundo_Cerebro show <hash>:<nota>`.
- **Pelo bundle**, para recuperação total: `git clone D:\Backup_Segundo_Cerebro\GIT\<bundle> D:\Restaurado`.
- **No Obsidian:** a Recuperação de arquivos (núcleo) guarda snapshots a cada 5 min por 30 dias.
