---
tipo: procedimento
status: obsoleto
arquivado_em: 2027-01-02
substituido_por: "AGENTS.md §3 (revisão cruzada por ramo + parecer vinculado ao hash)"
area: segundo_cerebro
versao: 1.0
atualizado: 2026-12-28
fonte:
  - "SC40_PROTOCOLO_MULTIAGENTES_E_AUDITORIA (projeto mestre SC40)"
  - "aprovação do Paulo em 2026-12-28 para a rodada 1"
confianca: media
tags:
  - procedimento
  - auditoria
  - todas_as_ias
origem: "Segundo_Cerebro/02_WIKI/08_PROCEDIMENTOS/PROC - Rodada de revisão multi-IA.md"
migrado_em: 2027-01-01
maturidade: a_classificar
---

> [!warning] Arquivado em 2027-01-02 (CLAUDE, revisão da migração)
> Procedimento do cofre antigo (`D:\Segundo_Cerebro`, pastas `07_INTEGRACAO_IA/09_AUDITORIAS`). No Celebro a revisão cruzada segue [[AGENTS]] §3. Mantido para histórico.

# PROC - Rodada de revisão multi-IA

Uma rodada é o ciclo em que **várias IAs revisam o mesmo trabalho, de forma independente**, para achar erros, bugs, lacunas e esquecimentos. É assim que o cofre "aprende": o achado confirmado vira correção, erro registrado ou receita melhor.

## Papéis
| Papel | IA (padrão) | Foco |
|---|---|---|
| Executor (único que escreve no cofre) | Claude | aplica só o aprovado, com backup e teste |
| Revisor técnico | Codex | bugs em scripts, Bases, JSON/YAML, comandos, casos não testados |
| Revisor de lacunas e fontes | Antigravity (agy) | o que falta, o que está sem fonte, contradições com o cofre |
| Revisor de uso e arquitetura | Cursor (ou Grok) | navegação, duplicidade, nomes, o que ficou confuso |
| Coordenador (opcional) | ChatGPT | consolida achados |
| Aprovação | Paulo | decide o que entra |

## Passo a passo
1. **Recorte:** o executor cria `07_INTEGRACAO_IA/09_AUDITORIAS/SC40_AAAA-MM-DD_RODADA_NN/` com `LEIA_PRIMEIRO.md`, um `BRIEF_<IA>.md` por revisor e o `MANIFESTO_RECORTE_SHA256.txt` (arquivos revisados e hash).
2. **Revisão independente:** cada revisor lê só o recorte e as regras, e grava **apenas** `RELATORIO_<IA>.md` na pasta da rodada. Não lê o relatório dos outros antes de entregar o seu.
3. **Formato do achado** (tabela): ID, arquivo e linha, tipo (`bug`, `lacuna`, `sem_fonte`, `contradicao`, `seguranca`, `usabilidade`), gravidade (`critica`, `alta`, `media`, `baixa`), evidência (o que viu), correção sugerida.
4. **Consolidação:** o executor junta os relatórios em `CONSOLIDACAO.md`. Achado visto por 2 ou mais revisores é **forte**; achado de 1 só é conferido pelo executor antes de propor.
5. **Aprovação:** o Paulo aprova ou recusa cada correção. Só então o executor aplica, com backup.
6. **Fechamento:** erros viram `ERR - ...`, receitas sobem de nível quando cabível, linha em AUDITORIAS (cofre antigo, não migrado: `07_INTEGRACAO_IA/09_AUDITORIAS/AUDITORIAS.md`), sessão registrada.

## Regras de segurança dos revisores
- Só leitura no cofre, exceto o próprio relatório.
- Proibido ler credenciais, `.env`, configurações da EP-IA-BRIDGE/túnel. Se encontrar segredo no cofre: **pare e reporte o caminho, sem copiar o conteúdo**.
- Sem rede, sem equipamentos, sem executar scripts que escrevam. Rodar testes só leitura é permitido se o brief disser.
- Não declarar "aprovado" o que não foi executado.

## Como acionar cada IA
- **Manual (padrão):** o Paulo abre a IA na pasta `D:\Segundo_Cerebro` e cola: `Leia 07_INTEGRACAO_IA/09_AUDITORIAS/<rodada>/BRIEF_<IA>.md e execute.`
- **Automático:** só com autorização explícita do Paulo para aquela rodada, e depois de testar que o modo só leitura da ferramenta impede escrita.

## Métricas por rodada
Achados por gravidade; achados fortes (2+ revisores); corrigidos e aprovados; recusados; erros repetidos (meta: zero).

## Relacionados
[[PROC - Playbook IA implementar sem errar]] · AUDITORIAS (cofre antigo, não migrado: `07_INTEGRACAO_IA/09_AUDITORIAS/AUDITORIAS.md`) · [[HUB_RECEITAS]]
