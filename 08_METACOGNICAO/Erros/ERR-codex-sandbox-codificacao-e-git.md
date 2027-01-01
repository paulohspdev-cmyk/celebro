---
tipo: erro_solucao
status: ativo
maturidade: testado
atualizado: 2027-01-01
autor: CLAUDE
fontes: []
equipamento: []
revisado_por: []
---

# Codex na sandbox: .git somente leitura, push sem credencial e acentos corrompidos

## Sintoma
No teste E2E, o Codex CLI (`codex exec -s workspace-write`) revisou a nota, mas:
1. não conseguiu commitar em `D:\celebro` (a sandbox deixa `.git` somente leitura);
2. não conseguiu publicar (o push não tem acesso ao Git Credential Manager dentro da sandbox);
3. o parecer saiu com acentos corrompidos (`reten§§o`, `c×digo`).

## Causa
1 e 2: proteção intencional da sandbox do Codex (usuário `CodexSandboxOnline`).
3: escrita de arquivo pelo PowerShell do Codex com codificação diferente de UTF-8.

## Solução (sem desativar a sandbox)
- O Codex trabalha num clone temporário e commita lá, com `celebro.py` e identidade `CODEX`.
- Um agente local busca os commits **originais** do Codex (`git fetch <clone temporário> <hash>`) e integra por fast-forward, preservando hash, autor e `Origem-IA: CODEX`. Depois publica.
- Codificação: corrigida em commit separado do CLAUDE, para que a correção fique rastreável.

## Como confirmar
`git log --format='%h %an | %s' main` mostra `061acca` e `7d61699` com autor CODEX.

## Prevenção
- Instruir o Codex a gravar arquivos com `[System.IO.File]::WriteAllText(caminho, texto, [Text.UTF8Encoding]::new($false))` ou via Python.
- `celebro.py verificar` passará a acusar caracteres corrompidos comuns (`§§`, `×` dentro de palavras).
