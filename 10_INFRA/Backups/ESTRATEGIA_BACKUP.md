---
tipo: procedimento
status: ativo
maturidade: testado
atualizado: 2027-01-02
autor: CLAUDE
fontes: ["restauração de teste 2027-01-02 07:18 (0 falhas)"]
---

# Estratégia de backup e recuperação do Celebro

Decisão do Paulo (2027-01-02): backup integral **no disco D**, aceitando o risco residual do mesmo disco físico (sem HD externo). O GitHub é uma segunda cópia **só do conteúdo público versionado**.

## O que entra

| Item | Onde no backup | Como |
|---|---|---|
| Repositório e **histórico Git completo** (todos os ramos) | `repo.bundle` | `git bundle create --all` + `git bundle verify` |
| Conteúdo privado não versionado (projetos de clientes, notas locais, `.git/info/exclude`) | `privado.zip` | `git ls-files --others` (inclui ignorados) |
| Infraestrutura `D:\celebro_infra` (índice, manifestos, evidências, logs) | `infra.zip` | sem sandbox de teste |
| Configurações das IAs e do MCP | `configs.zip` | instruções globais, `config.toml`, `mcp.json`, scripts MCP — **sem** a chave do túnel (`segredo/`) |
| Acervo técnico `D:\celebro_acervo` (~8 GB, 250 mil arquivos) | `D:\celebro_backups\acervo_espelho` | robocopy **aditivo** (sem `/PURGE`: apagar na origem não apaga no espelho) |
| Manifesto | `MANIFESTO.sha256` | SHA-256 de cada arquivo (inclusive dentro dos zips) |

## Agenda e retenção
- Tarefa do Windows **`Celebro_Backup_Diario`**, 21:10 (substitui a `SegundoCerebro_Backup_Diario`, desativada porque apontava para um script que não existe mais).
- Mantém os **14** backups datados mais recentes em `D:\celebro_backups\AAAAMMDD_HHMMSS`. O espelho do acervo nunca é apagado.
- Scripts: `10_INFRA/Backups/backup_celebro.py` e `restaurar_teste.py` (a tarefa roda a cópia em `D:\celebro_infra\backup`).

## Restauração
```
py D:\celebro_infra\backup\restaurar_teste.py D:\celebro_backups\<data> [destino_isolado]
```
Clona o bundle, roda `git fsck --full`, extrai os zips conferindo SHA-256 contra o manifesto, compara o privado com o cofre atual e confere o espelho do acervo (todos os arquivos presentes + amostra de 3 000 por SHA-256). Restauração real = mesmos passos, copiando de volta para `D:\celebro` **só depois** de conferir.

## Evidência (2027-01-02)
Backup `20270102_070652` → restauração em `D:\celebro_restore_teste\20270102_071801`: **0 falhas**. `fsck` OK, 786 + 100 + 18 arquivos idênticos ao manifesto, 784 privados idênticos ao cofre (1 alterado depois do backup: `workspace.json` do Obsidian), espelho com os 250 492 arquivos do acervo e amostra de 3 000 sem divergência.
A primeira execução acusou 2 falsas falhas (caminhos > 260 caracteres sem o prefixo `\\?\`, e o `workspace.json`); o script foi corrigido e a restauração refeita.

## Integridade das cópias do acervo (SHA-256)
`10_INFRA/Validadores/verificar_sha256_acervo.py` — 16 cópias, **250 191 arquivos, 0 divergências, 0 faltando** (relatório em `D:\celebro_infra\migracao\sha256\RESUMO.txt`).
