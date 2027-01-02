---
tipo: procedimento
area: segundo_cerebro
versao: 1.0
atualizado: 2026-12-21
fonte:
  - "Segundo Cérebro"
tags:
  - procedimento
origem: "Segundo_Cerebro/02_WIKI/08_PROCEDIMENTOS/PROC - Manutenção (LINT).md"
migrado_em: 2027-01-01
maturidade: a_classificar
---

# PROC - Manutenção (LINT)

1. `py 09_SISTEMA/SCRIPTS/manutencao_wiki.py`. O relatório sai em `09_SISTEMA/RELATORIOS/LINT_AAAA-MM-DD.md`.
2. Trate:
   - links quebrados: crie a página ou corrija o link;
   - órfãs: ligue-as a um hub ou ao [[index]];
   - duplicidades: funda as notas e arquive a sobra em `10_ARQUIVO`;
   - contradições: vá até CONFLITOS (cofre antigo, não migrado: `07_INTEGRACAO_IA/11_CONFLITOS/CONFLITOS.md`);
   - páginas sem fonte: busque a fonte ou marque como inferência.
3. Registre no [[log]]: `## [AAAA-MM-DD] lint | <resumo>`.

O backup diário roda o lint automaticamente.
