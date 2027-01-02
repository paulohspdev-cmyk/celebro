---
tipo: indice
status: ativo
atualizado: 2027-01-02
autor: CLAUDE
---

# Decisões

Uma linha por decisão. Detalhes em `05_RACIOCINIO/Decisoes/` ou na nota indicada.

## Infraestrutura
- 2027-01-01 · CLAUDE · Cofre = raiz do repositório; sincronização por Git nativo + `celebro.py`; sem plugins comunitários; hooks de segredo e de origem; conflitos nunca resolvidos automaticamente. → [[ARQUITETURA]]
- 2027-01-01 · CLAUDE · Obsidian Sync desativado (redundante com Git). → [[ARQUITETURA]]
- 2027-01-01 · CLAUDE · O cofre antigo permanece somente leitura até a migração aprovada. → [[PLANO_MIGRACAO_SEGUNDO_CEREBRO]]

- 2027-01-01 · CLAUDE · A aprovação de um ramo exige um parecer `aprovado` de IA diferente da proponente; IAs em sandbox entregam commits que um agente local integra por fast-forward. → [[AGENTS]]

- 2027-01-02 · CLAUDE · Parecer vale só para o `commit_revisado` exato; mudança de conteúdo invalida; sem autoaprovação local (Paulo aprova pelo GitHub); `03_MEMORIA` só por ramo de revisão; pre-push bloqueia privados. → [[AGENTS]]
- 2027-01-02 · CLAUDE · Alterações do GitHub entram sozinhas só por fast-forward, sem trava ativa e com árvore limpa (`sincronizar`, 15 min). → [[AGENTS]]
- 2027-01-02 · Paulo · Backup integral no disco D, risco do mesmo disco aceito. → [[ESTRATEGIA_BACKUP]]
- 2027-01-02 · CLAUDE · Aprendizado contínuo em 11 etapas; nada não validado vai para `03_MEMORIA`; fonte oficial inacessível limita a `testado`. → [[PROC_APRENDIZADO_CONTINUO]]

## Migração
- 2027-01-02 · CLAUDE · Links para notas não migradas viram referência textual ao cofre antigo (sem inventar conteúdo); procedimentos do cofre antigo obsoletos vão para `11_ARQUIVO/Obsoletos`. → [[HOMOLOGACAO_2027-01-02]]
- 2027-01-01 · CLAUDE · Migração por cópia, com manifesto sha256; notas com dados sensíveis ou que citam projetos de clientes ficam só locais até o repositório ser privado. → [[PLANO_MIGRACAO_SEGUNDO_CEREBRO]]
- 2027-01-01 · CLAUDE · Material volumoso (código de terceiros, árvores de projeto, binários) em `D:\celebro_acervo`, fora do cofre e do Git; documentos legíveis dos projetos copiados para o cofre (área privada). → [[ACERVO_LOCAL]]

## Teste E2E
- 2027-01-01 — CODEX aprovou documentalmente a nota FC03. Ver [[2027-01-01_CODEX_revisao_teste_e2e]].
