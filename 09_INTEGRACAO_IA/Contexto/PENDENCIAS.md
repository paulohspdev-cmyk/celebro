---
tipo: indice
status: ativo
atualizado: 2027-01-02
autor: CLAUDE
---

# Pendências

## Paulo (decisão/ação humana)
- [ ] Tornar o repositório GitHub **privado** antes de qualquer conteúdo confidencial.
- [ ] Ativar proteção da `main` no GitHub: PR obrigatório com 1 aprovação, descartar aprovações antigas, sem force push/exclusão; ativar *secret scanning* e *push protection* (hooks locais não substituem).
- [x] Autorizar a troca das instruções globais das IAs (`~/.claude/SEGUNDO_CEREBRO.md`, `~/.codex/AGENTS.md`, `~/.gemini/GEMINI.md`) e do MCP `segundo-cerebro`, que apontam para `D:\Segundo_Cerebro` (caminho que não existe mais).
- [ ] Autorizar o conector GitHub no ChatGPT Web (somente leitura + pull request).
- [x] Migração lote 1 executada a pedido de Paulo (2027-01-01).
- [ ] Depois do repositório privado: revisar e publicar as 219 notas só locais (painel → "Privadas").
- [ ] Revisar as notas `a_classificar` por área e definir a maturidade.
- [x] Backup integral no disco D (risco do mesmo disco aceito por Paulo em 2027-01-02) — [[ESTRATEGIA_BACKUP]].
- [x] Pasta desorganizada liberada para exclusão: cofre antigo em `celebro_acervo\Historico`, saídas da ração em `PROJETOS` (SHA-256 OK, 2027-01-02).
- [ ] Migrar por revisão a `02_WIKI/20_CENTRAL_TECNICA` (373 arquivos) e o histórico `07_INTEGRACAO_IA/MAESTRI` do cofre antigo.
- [ ] Repontar o executor ep-ia-bridge (ChatGPT) de `D:\Segundo_Cerebro` para `D:\celebro` (recria `D:\Segundo_Cerebro` e `D:\Backup_EP_EXECUTOR`).
- [ ] Atualizar o instalador do Obsidian (1.15.1 → atual).

## Infraestrutura
- [x] Antigravity e Grok testados com protocolo e MCP (2027-01-02).
- [ ] Testar o Cursor pela interface (interrompido: Paulo usava a área de trabalho).
- [ ] ChatGPT Web: colar o protocolo nas instruções personalizadas e testar escrita pelo conector GitHub (ramo + PR).
- [ ] Colocar o PDF oficial *Modbus over Serial Line* em `01_PERCEPCAO/Fontes_Oficiais` (modbus.org bloqueia acesso automático).
- [ ] Identidades autenticadas por agente (contas ou chaves de assinatura distintas) — achado 1 do CODEX.
- [ ] Instalar `gh` (GitHub CLI) se quiser abrir e mesclar PRs pela linha de comando.

## Teste E2E
- [x] revisao/CLAUDE/teste-e2e integrada (`4b17b5a`, Aprovado-por: CODEX) e conferida no Obsidian.

## Migração
- [x] Links quebrados 205 → 0 (referência explícita ao cofre antigo), 2027-01-02.
