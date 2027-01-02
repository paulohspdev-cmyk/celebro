---
tipo: procedimento
status: ativo
maturidade: revisado
atualizado: 2027-01-02
autor: CLAUDE
fontes: ["missão SC40 fase 2 (Paulo, 2027-01-02)"]
revisado_por: []
---

# Aprendizado contínuo controlado

Como qualquer IA transforma uma **lacuna** em conhecimento consolidado **sem publicar nada não validado**.
Exemplo real completo: [[LAC-20270102-crc16-modbus-rtu]].

## Regra de ouro

Nada entra em `03_MEMORIA` sem passar pela revisão cruzada (o hook `pre-commit` bloqueia `03_MEMORIA` direto na `main`). Tudo antes disso vive em `04_APRENDIZADO`, `02_ATENCAO` e `07_EXPERIMENTACAO`, com `maturidade` honesta: **pesquisado ≠ testado ≠ homologado**.

## Prioridade

Primeiro as tecnologias dos projetos reais do Paulo: Kinco (CLP/IHM), Modbus RTU/TCP, RS485, ração (pesagem, dosagem), EP Monitor, geradores (ComAp, DSE), MikroTik. A lacuna diz `projeto:` e `prioridade: alta|media|baixa`; `celebro.py lacunas` ordena por prioridade.

## As 11 etapas (propriedade `etapa` da lacuna)

| # | Etapa (`etapa:`) | Onde fica | Critério para avançar |
|---|---|---|---|
| 1 | `lacuna` — identificar | `04_APRENDIZADO/Lacunas/LAC-AAAAMMDD-assunto.md` (modelo `TPL_Lacuna`) | pergunta objetiva + por que importa + projeto |
| 2 | `fonte_oficial` — pesquisar fontes oficiais | seção *Fontes* da lacuna; cópias em `01_PERCEPCAO/Fontes_Oficiais` | fabricante/norma/entidade; **se inacessível, registrar o bloqueio** |
| 3 | `repositorios` — estudar soluções existentes | acervo `D:\celebro_acervo\Codigo_Referencia` ou GitHub | caminho/URL exato de cada implementação |
| 4 | `licencas` — verificar licenças | seção *Licenças*; dúvidas em `02_ATENCAO/Licencas` | só fatos e vetores de teste podem ser reaproveitados de código GPL; código próprio é escrito do zero |
| 5 | `extracao` — extrair o útil | lacuna / `04_APRENDIZADO/Extracao` | parâmetros, exemplos, vetores de teste, armadilhas |
| 6 | `comparacao` — comparar | seção *Comparação* | divergências registradas, nunca escondidas (`04_APRENDIZADO/Contradicoes`) |
| 7 | `laboratorio` — reproduzir | `07_EXPERIMENTACAO/Laboratorio/<Assunto>/` | código + script de teste versionados |
| 8 | `teste` — testar | `evidencia_testes.txt` no laboratório | saída real, com data local; falhas ficam registradas |
| 9 | `revisao` — revisão independente | ramo `revisao/<IA>/<assunto>` + parecer de **outra** IA | `parecer: aprovado` vinculado ao hash |
| 10 | `consolidado` — consolidar | nota em `03_MEMORIA` (merge por `celebro.py aprovar`) | `maturidade: testado` (laboratório) ou `homologado` (equipamento real + Paulo) |
| 11 | `reavaliacao` — reavaliar periodicamente | propriedade `reavaliar_em:` na nota consolidada | `celebro.py reavaliar` lista vencidas e notas > 365 dias sem revisão |

## Comandos

```
py 10_INFRA/Scripts/celebro.py lacunas            # lacunas abertas por prioridade e etapa
py 10_INFRA/Scripts/celebro.py reavaliar [--dias 365]   # conhecimento que precisa ser reavaliado
```
Painel: [[Painel do Conhecimento.base]] → vista **Aprendizado (lacunas por etapa)**.

## Limites

- Fonte oficial inacessível → a nota pode chegar a `testado` (laboratório + fontes independentes), nunca a `homologado`.
- `homologado` exige teste no equipamento real e registro de Paulo. IA não conecta equipamento nem faz download para CLP/IHM.
- IA local: não instalar até a homologação completa do SC40.
