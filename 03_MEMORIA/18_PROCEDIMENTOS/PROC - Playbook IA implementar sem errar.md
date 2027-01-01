---
tipo: procedimento
status: vigente
area: segundo_cerebro
versao: 1.0
atualizado: 2026-12-28
fonte:
  - "AGENTS.md (regras do cofre)"
  - "erros registrados em 02_WIKI/07_ERROS_E_SOLUCOES"
confianca: media
tags:
  - procedimento
  - playbook
  - todas_as_ias
origem: "Segundo_Cerebro/02_WIKI/08_PROCEDIMENTOS/PROC - Playbook IA implementar sem errar.md"
migrado_em: 2027-01-01
maturidade: a_classificar
---

# PROC - Playbook IA: implementar sem errar

> [!important] Vale para **todas as IAs** (Claude, Codex, ChatGPT, Antigravity/agy, Cursor, Grok).
> Leia antes de configurar equipamento, escrever programa ou gerar script para o Paulo.
> O objetivo é usar **receitas prontas e testadas** do cofre, em vez de improvisar.

## 1. Antes de começar: procure o que já existe
1. Abra o catálogo [[HUB_RECEITAS]]. Se houver receita para a tarefa, **use a receita** e veja o nível de maturidade dela.
2. Procure erros já conhecidos: `py 09_SISTEMA/SCRIPTS/consultar.py <assunto> erro` e a pasta `02_WIKI/07_ERROS_E_SOLUCOES`. **Erro registrado não se repete.**
3. Leia a fonte oficial citada na receita (pasta em `01_BRUTO/02_MANUAIS/...`). Confira se a **versão** do firmware/software da fonte é a do equipamento real.
4. Se não houver receita, siga a seção 5 (criar receita nova) e diga isso ao Paulo.

## 2. Regras de ouro
| Regra | Por quê |
|---|---|
| Nunca invente comando, parâmetro ou registro | Comando que "parece certo" é a principal fonte de erro. Exemplo real: `address=` em vez de `available-from=` no RouterOS 7.26, pego pela conferência na fonte em 2026-12-28 |
| Cada comando tem fonte (página/manual + versão) | Permite que outra IA confira |
| Fato sem fonte é marcado **inferência** | Regra do cofre |
| Parâmetros do cliente entram como perguntas, não como suposição | IP, VLAN, usuário, portas mudam em cada instalação |
| Senha, chave e token **nunca** vão para o cofre nem para scripts salvos | Regra inviolável; use marcador `<defina no equipamento>` |
| Equipamento real só com o Paulo presente e autorizando | Regra inviolável; sem download para PLC/IHM |
| Compilar ou gerar sem erro **não é** testar | Teste é executar e verificar o resultado esperado |

## 3. Durante a implementação
1. **Confirme os parâmetros** com o Paulo numa tabela antes de gerar qualquer coisa.
2. **Valide os parâmetros** (faixas de IP coerentes, nomes válidos, sem conflito). Os geradores em `09_SISTEMA/SCRIPTS/` já recusam entradas inválidas.
3. **Mostre o plano de reversão** antes de aplicar: backup/exportação prévia, modo seguro (ex.: Safe Mode no RouterOS), como voltar.
4. **Aplique em ambiente de teste primeiro** (laboratório: CHR para MikroTik, simulação para Kinco).
5. **Verifique cada passo** com o comando de conferência da receita (ex.: `print`, ping, lease DHCP). Anote a saída como evidência.

## 4. Depois
1. Resultado com evidência na seção *Testes* da receita (data, ambiente, versão, saída). Sem evidência, o nível de maturidade **não sobe**.
2. Erro novo → nota `ERR - ...` em `02_WIKI/07_ERROS_E_SOLUCOES` (sintoma, causa, solução, como evitar) e link na receita.
3. Melhoria descoberta → proponha a alteração da receita (não altere receita `aprovada` sem o Paulo).
4. Registre a sessão conforme o `AGENTS.md`.

## 5. Criar receita nova
1. Baixe a fonte oficial para `01_BRUTO/02_MANUAIS/<FABRICANTE_PRODUTO_VERSAO>/` com `MANIFESTO_SHA256.txt` e crie a `FONTE - ...` em `02_WIKI/09_FONTES`.
2. Use o modelo `08_TEMPLATES/SC40/TPL_SC40_RECEITA.md`.
3. Comece em `maturidade: 1_rascunho`. Ninguém promove a própria receita acima de `3_testada_lab`; a revisão (`4`) é de outra IA e a aprovação (`5`) é do Paulo.
4. Inclua o catálogo: linha nova em [[HUB_RECEITAS]].

## 6. Níveis de maturidade (campo `maturidade`)
| Nível | Significa | Quem promove |
|---|---|---|
| `1_rascunho` | escrita, comandos conferidos na fonte | autor |
| `2_gerador` | parâmetros validados por script, testes do gerador passam | autor, com saída dos testes |
| `3_testada_lab` | aplicada em laboratório e verificada | autor, com evidência |
| `4_revisada` | outra IA revisou sem achado grave aberto | outra IA ([[PROC - Rodada de revisão multi-IA]]) |
| `5_aprovada` | o Paulo aprovou para uso real | Paulo |

## Relacionados
- [[HUB_RECEITAS]] · [[PROC - Rodada de revisão multi-IA]] · [[PROC - Ingestão de fonte (INGEST)]]
