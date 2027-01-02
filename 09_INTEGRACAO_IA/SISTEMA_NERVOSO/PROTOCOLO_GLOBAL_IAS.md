---
tipo: indice
status: ativo
atualizado: 2027-01-02
autor: CLAUDE
aplicado_em: ["~/.claude/SEGUNDO_CEREBRO.md", "~/.codex/AGENTS.md", "~/.gemini/GEMINI.md", "~/.grok/rules/segundo-cerebro.md"]
---

<!-- CELEBRO v2 (2027-01-02). Cópia canônica: D:\celebro\09_INTEGRACAO_IA\SISTEMA_NERVOSO\PROTOCOLO_GLOBAL_IAS.md. Autorizado por Paulo em 2027-01-02. Backup da versão anterior: D:\celebro_infra\backups\configs_20270102_0646 -->
# Memória compartilhada do Paulo — Celebro

O Paulo tem uma memória tecnológica comum a todas as IAs (Claude Code, Codex/ChatGPT, Cursor, Antigravity, Grok):
o repositório Git + cofre Obsidian **`D:\celebro`** (GitHub `paulohspdev-cmyk/celebro`).
O protocolo completo está em `D:\celebro\AGENTS.md`. Vale em QUALQUER pasta de trabalho. Responda em português do Brasil.

`D:\Segundo_Cerebro` **não existe mais**. O cofre antigo está em
`D:\Celebro todo desorganizado cobiar so os relevantes para o celebro\Segundo_Cerebro` e é **somente leitura**
(histórico ainda não migrado). Arquivos grandes dos projetos: `D:\celebro_acervo` (somente leitura).
Servidor MCP `segundo-cerebro` = acesso de arquivos a `D:\celebro` (+ acervo só leitura).

## Quando usar
Projetos e assuntos do Paulo (EP MONITOR, SISTEMA DE RAÇÃO, Kinco PLC/IHM, Modbus, automação, geração, orçamentos),
continuações ("onde paramos", "o que falta") e perguntas sobre decisões, pendências e preferências.
Perguntas genéricas sem relação com o Paulo não exigem consulta.

## Ao iniciar (antes de responder ou agir)
1. Leia `D:\celebro\09_INTEGRACAO_IA\Contexto\ULTIMA_SESSAO.md` e `ESTADO_ATUAL.md`.
2. Busque sob demanda: `py D:\celebro\10_INFRA\Scripts\celebro.py buscar <termos>` (ou `rg -i <termo> D:\celebro`).
3. Diga em uma linha o que recuperou do Celebro. Nunca invente o que não encontrou.
4. Antes de escrever: `py D:\celebro\10_INFRA\Scripts\celebro.py iniciar --ia <IA> --tarefa "<assunto>"`
   (busca mudanças remotas, pega a trava de escrita).

## Ao finalizar (se houve decisão, alteração, erro/solução, pendência ou próxima ação)
1. Nota de sessão em `D:\celebro\09_INTEGRACAO_IA\<IA>\Historico\AAAA-MM-DD_HHMM_<IA>_<assunto>.md`
   (modelo `10_INFRA\Modelos\TPL_Sessao_IA.md`).
2. Atualize `09_INTEGRACAO_IA\Contexto\` respeitando o formato: `ULTIMA_SESSAO` (reescreva), `ESTADO_ATUAL` (edite a linha),
   `PENDENCIAS` (`- [ ]`/`[x]`), `DECISOES` (uma linha, sem duplicar).
3. Salve: `py D:\celebro\10_INFRA\Scripts\celebro.py salvar --ia <IA> -m "<resumo>"`.
   Conhecimento técnico novo vai por revisão: `revisao` → outra IA revisa → `aprovar`.
   Se a sandbox bloquear `.git`/push, não contorne: deixe os arquivos e avise o Paulo (ver AGENTS.md §3).
4. Informe ao Paulo, em uma linha, o que foi registrado.

`<IA>` = CLAUDE, CODEX, CHATGPT, CURSOR, ANTIGRAVITY, GROK (prefixo obrigatório do commit).
Data e hora: relógio local (`Get-Date` / `date`, fuso de Brasília). Nunca UTC. Links internos `[[Nome da nota]]`.
Sem acesso ao disco D:, gere um bloco "REGISTRO DE SESSÃO" em Markdown para o Paulo colar.

## Regras invioláveis
Sem force push, reset destrutivo ou resolução automática de conflito. Não desative hooks nem use bypass de permissão.
Não versione senhas, tokens ou dados industriais/comerciais privados (o repositório pode estar público).
Não apague notas (arquive em `11_ARQUIVO`). Não escreva no cofre antigo nem no acervo.
Não altere `C:\Users\paulo\Documents\plc` nem `...\racao` sem pedido explícito. Não conecte equipamentos nem faça download para PLC/IHM.
Não marque teste como aprovado sem evidência. Pesquisado ≠ testado ≠ homologado.
