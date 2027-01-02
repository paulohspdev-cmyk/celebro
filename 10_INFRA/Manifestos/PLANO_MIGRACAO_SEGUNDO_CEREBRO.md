---
tipo: decisao
status: rascunho
maturidade: pesquisado
atualizado: 2027-01-01
autor: CLAUDE
fontes: []
revisado_por: []
---

# Plano de migração do Segundo Cérebro antigo

**Situação:** o cofre antigo foi movido para `D:\Celebro todo desorganizado cobiar so os relevantes para o celebro\Segundo_Cerebro`. Ele tem Git próprio, HEAD `a448015` e 127 alterações locais não commitadas, que já existiam antes desta sessão. São 4.678 arquivos.

Fica **somente leitura** até Paulo aprovar cada lote. Baseline de integridade: `D:\celebro_infra\baselines\segundo_cerebro_antigo_*.txt`.

## Execução — lote 1 (2027-01-01, CLAUDE, a pedido de Paulo)

- Script: `10_INFRA/Scripts/migrar_segundo_cerebro.py`. Ele copia e nunca altera a origem. Casa as pastas com a taxonomia existente, pulando os níveis `FABRICANTES_*`, `FAMILIA_*` e `PLATAFORMAS_*`, aplicando aliases e Title_Case. Acrescenta `origem`, `migrado_em`, `maturidade: a_classificar` e `privado`.
- Resultado: **505 notas copiadas** (wiki, projetos, decisões, ideias, lições e histórico). 11 índices antigos foram ignorados, porque os substituem [[Início]] e o painel Bases. 4 procedimentos do sistema antigo foram para `11_ARQUIVO/Obsoletos`.
- **Privacidade:** 286 notas técnicas sem dado sensível podem ser publicadas. Ficam **somente locais**, em `.git/info/exclude` ou `.gitignore` e com `privado: true`:
  - 84 notas de projetos ou contexto comercial, ou com IP, e-mail, CNPJ ou telefone;
  - 135 notas técnicas que citam projetos de clientes.

  Isso vale até o repositório ficar privado e as notas serem revisadas.
- Links: `[[INICIO]]` virou [[Início]] e `[[CENTRAL_DAS_IAS]]` virou [[CAPACIDADES_DAS_IAS]]. Os caminhos antigos (`D:\EP_ACERVO_TECNICO`, `D:\Segundo_Cerebro_Repositorios`, `Documents\plc` e `racao`) foram reapontados para `D:\celebro_acervo`. Restavam cerca de 84 links quebrados em notas públicas, que apontavam para sessões e relatórios antigos não migrados. Em 2027-01-02 eles viraram referência explícita ao cofre antigo: 205 → 0 (ver [[HOMOLOGACAO_2027-01-02]], req. 12).
- Manifesto com sha256 de cada origem: `D:\celebro_infra\migracao\manifesto_migracao_2027-01-01.csv` (local, porque contém nomes privados).
- Material volumoso copiado para `D:\celebro_acervo` (ver [[ACERVO_LOCAL]]).
- Próximo: Paulo torna o repositório privado; revisão das notas `a_classificar` por área (painel → "Migradas do Segundo Cérebro").

## Inventário (2027-01-01)

| Pasta antiga | Arquivos | Tamanho | Destino proposto no Celebro | Observação |
|---|---|---|---|---|
| `02_WIKI/05_ENGENHARIA`, `06_AUTOMACAO`, `10_EQUIPAMENTOS` | parte de 461 | 2,1 MB | `03_MEMORIA/<área>/<categoria>/<Fabricante>/` | 1º lote: conhecimento técnico genérico |
| `02_WIKI/07_ERROS_E_SOLUCOES` | — | — | `08_METACOGNICAO/Erros/` | revisar se há dado de cliente |
| `02_WIKI/08_PROCEDIMENTOS` | — | — | `03_MEMORIA/18_PROCEDIMENTOS/` | |
| `02_WIKI/09_FONTES` | — | — | `01_PERCEPCAO/Fontes_Oficiais/` | conferir licenças |
| `02_WIKI/01_PESSOAL…04_FORNECEDORES` | — | — | **não migrar para repo público** | dados pessoais e comerciais |
| `03_PROJETOS` (EP_MONITOR, SISTEMA_DE_RACAO, BIBLIOTECA_KINCO, SC40, orçamentos) | 54 | 333 KB | `06_CRIACAO/Projetos_Ativos/<PROJETO>/` | só depois de o repo ficar **privado**; orçamentos ficam fora |
| `05_MEMORIA` (decisões, lições) | 31 | 63 KB | `05_RACIOCINIO/Decisoes/`, `03_MEMORIA/17_EXPERIENCIAS/` | |
| `06_BIBLIOTECA` (manuais) | 48 | 17 MB | referência + resumo em `Manuais/` do fabricante | binários proprietários fora do Git público |
| `07_INTEGRACAO_IA` (histórico de sessões) | 581 | 25 MB | `11_ARQUIVO/Historico/Segundo_Cerebro/` (só índice) | episódico; migrar resumos, não tudo |
| `04_SAIDA`, `09_SISTEMA` | 3.287 | 159 MB | **não migrar** (gerados, relatórios, scripts antigos) | scripts úteis serão reescritos em `10_INFRA/Scripts` |
| `08_TEMPLATES` | 50 | 145 KB | comparar com `10_INFRA/Modelos` | aproveitar campos úteis |

## Procedimento por lote

1. Paulo aprova o lote (assunto, fabricante, modelo ou projeto).
2. `celebro.py revisao --ia <IA> --nome migracao-<lote>`.
3. Copiar (nunca mover) para o local canônico ([[MAPA_DA_MEMORIA]]). Ajustar frontmatter (`maturidade`, `fontes`, `origem: Segundo_Cerebro/<caminho>`) e links.
4. Manifesto do lote em `10_INFRA/Manifestos/migracao-<lote>.csv`: origem, destino, sha256 da origem.
5. `celebro.py verificar` (links, frontmatter, segredos) → `salvar` → revisão por outra IA → `aprovar`.
6. Conferir o baseline do cofre antigo (deve permanecer idêntico).

**Recuperação:** a origem nunca é alterada, e cada lote é um merge commit que pode ser desfeito com `celebro.py desfazer`.
