---
tipo: indice
status: ativo
maturidade: revisado
atualizado: 2027-01-01
autor: CLAUDE
fontes: []
revisado_por: []
---

# Mapa da memória

Onde cada tipo de memória vive no Celebro. A estrutura de pastas do GitHub é preservada; este mapa só atribui um papel a cada pasta existente.

## Tipos de memória

| Memória | O que guarda | Local canônico | Modelo |
|---|---|---|---|
| **Semântica** | conhecimento técnico (conceitos, protocolos, tecnologias) | `03_MEMORIA/<área>/...` (01–21) | `TPL_Conhecimento` |
| **Equipamentos reais** | o que existe de fato: CLPs, IHMs, geradores, redes, servidores | `03_MEMORIA/19_AMBIENTE_REAL/<categoria>/` | `TPL_Equipamento` |
| **Procedural** | como fazer: procedimentos e soluções passo a passo | `03_MEMORIA/18_PROCEDIMENTOS/` | `TPL_Procedimento` |
| **Episódica** | o que aconteceu: experiências de campo, testes, incidentes | `03_MEMORIA/17_EXPERIENCIAS/` e `09_INTEGRACAO_IA/<IA>/Historico/` | `TPL_Experiencia`, `TPL_Sessao_IA` |
| **Erros e soluções** | falha → causa → solução → evidência | `08_METACOGNICAO/Erros/` | `TPL_Erro_Solucao` |
| **Decisões** | escolha, alternativas, motivo, quem decidiu | `05_RACIOCINIO/Decisoes/` + linha em [[DECISOES]] | `TPL_Decisao` |
| **De trabalho** | tarefa atual, contexto, pendências | `09_INTEGRACAO_IA/Contexto/` ([[ULTIMA_SESSAO]], [[ESTADO_ATUAL]], [[PENDENCIAS]]) e `06_CRIACAO/Projetos_Ativos/` | — |
| **Fontes** | resumo de manual, artigo ou site, com licença e data | `01_PERCEPCAO/<tipo>/` | `TPL_Fonte` |
| **Lacunas** | o que não sabemos e precisamos pesquisar | `02_ATENCAO/Lacunas/` | `TPL_Lacuna` |

## Ciclo de aprendizado contínuo

```
01_PERCEPCAO (fonte) → 02_ATENCAO (triagem, licença, lacuna) → 04_APRENDIZADO (estudo, revisão)
      → 03_MEMORIA (consolidado) → 07_EXPERIMENTACAO (teste com evidência) → 08_METACOGNICAO (homologação, qualidade)
      → 04_APRENDIZADO/Obsolescencia → 11_ARQUIVO/Obsoletos
```

- **Revisão cruzada:** a IA autora abre um ramo `revisao/...`; outra IA revisa e registra o parecer em `09_INTEGRACAO_IA/Revisoes_Cruzadas/` (ver [[AGENTS]] §3).
- **Consolidação:** só entra na `main` de `03_MEMORIA` o que passou por revisão.
- **Desatualização:** a nota leva `atualizado`, e o painel mostra notas com mais de 365 dias. Notas substituídas vão para `11_ARQUIVO/Obsoletos`, com link para a substituta.

## Maturidade (pesquisado ≠ testado ≠ homologado)

| `maturidade` | Significa | Exige |
|---|---|---|
| `bruto` | material recebido, não analisado | — |
| `pesquisado` | resumo a partir de fontes | `fontes` com URL/documento e data |
| `revisado` | outra IA ou Paulo conferiu as fontes e o texto | `revisado_por` |
| `testado` | funcionou em bancada ou simulador | link para evidência em `07_EXPERIMENTACAO/Evidencias/` |
| `homologado` | validado em equipamento real e aprovado por Paulo | evidência e aprovação de Paulo em `08_METACOGNICAO/Homologacao/` |

Uma IA **nunca** marca `testado` ou `homologado` sem evidência.

## Procedência, versões e licenças

- `fontes`: lista de URL ou documento, com data de acesso. Dê preferência a fontes oficiais do fabricante.
- `licenca`: licença do material de origem. Manuais proprietários ficam **fora do Git público**: registre só a referência e o resumo.
- `versao_aplicavel`: firmware ou software a que o conteúdo se aplica, quando houver.
- O histórico de versões é o próprio Git: `celebro.py historico <arquivo>`.

## Localização canônica de fabricante e modelo

Padrão já existente no repositório (ex.: `03_MEMORIA/06_AUTOMACAO/CLP/Kinco/`):

```
03_MEMORIA/<área>/<categoria>/<Fabricante>/
  _<Fabricante>.md         ← nota-índice do fabricante (criar só quando houver conteúdo)
  Modelos/<Modelo>/<Modelo>.md  ← nota canônica do modelo (TPL_Equipamento)
  Manuais/  Software/  Programacao/  Comunicacao/  Conexoes/  Configuracao/
  Instalacao/  Diagnostico/  Exemplos/  Imagens/  Projetos/  Testes/
```

Onde colocar cada material pedido:

| Material | Subpasta |
|---|---|
| Manuais, datasheets, fontes oficiais | `Manuais/` (binário só se a licença permitir; senão, a referência) |
| Diagramas elétricos, conexões, pinagens | `Conexoes/` |
| Protocolos, tabelas Modbus, mapas de registradores | `Comunicacao/` |
| Firmwares e softwares (versões, download oficial) | `Software/` |
| Códigos reutilizáveis | `Programacao/` |
| Configurações | `Configuracao/` |
| Exemplos | `Exemplos/` |
| Diagnósticos e falhas conhecidas | `Diagnostico/` (e link para `08_METACOGNICAO/Erros/`) |
| Testes | `Testes/` (evidência em `07_EXPERIMENTACAO/Evidencias/`) |
| Experiências práticas | `03_MEMORIA/17_EXPERIENCIAS/`, com link para o modelo |
| Boas práticas | seção na nota do modelo; as gerais vão em `08_METACOGNICAO/Boas_Praticas/` |
| Vulnerabilidades e correções | `03_MEMORIA/15_CIBERSEGURANCA_DEFENSIVA/CVE/`, com link no modelo |
| Unidade real instalada (nº de série, local, projeto) | `03_MEMORIA/19_AMBIENTE_REAL/<categoria>/`, com link para o modelo |

**Sem duplicação:** o conhecimento do *modelo* fica uma vez só, na pasta do fabricante. Projetos, experiências e equipamentos reais **apontam** para ele com `[[link]]`.

## Cores do gráfico

Configurado em `.obsidian/graph.json` (a primeira regra que casar define a cor). O filtro do gráfico exclui `10_INFRA/Modelos`, `10_INFRA/Manifestos` e `11_ARQUIVO`, oculta notas órfãs e links sem destino.

| Cor | Grupo | Pastas |
|---|---|---|
| `#E8590C` | CLP, IHM e SCADA | `03_MEMORIA/06_AUTOMACAO/CLP`, `03_MEMORIA/06_AUTOMACAO/IHM`, `03_MEMORIA/06_AUTOMACAO/SCADA`, `03_MEMORIA/06_AUTOMACAO/DCS` |
| `#FCC419` | Automação industrial | `03_MEMORIA/06_AUTOMACAO`, `03_MEMORIA/08_COMUNICACAO`, `03_MEMORIA/10_MECANICA`, `03_MEMORIA/11_MAQUINAS`, `03_MEMORIA/16_ENGENHARIA` |
| `#FFF3BF` | Geração de energia | `03_MEMORIA/07_GERACAO` |
| `#94D82D` | Eletrônica e elétrica | `03_MEMORIA/03_ELETRONICA`, `03_MEMORIA/05_ELETRICA` |
| `#2F9E44` | Arduino, Raspberry Pi e embarcados | `03_MEMORIA/04_EMBARCADOS`, `03_MEMORIA/19_IOT` |
| `#339AF0` | Programação | `03_MEMORIA/02_PROGRAMACAO`, `03_MEMORIA/13_DADOS` |
| `#22B8CF` | Redes e telecomunicações | `03_MEMORIA/09_REDES_TELECOM` |
| `#5C7CFA` | Servidores e virtualização | `03_MEMORIA/12_COMPUTACAO` |
| `#E03131` | Segurança da informação | `03_MEMORIA/15_CIBERSEGURANCA_DEFENSIVA` |
| `#BE4BDB` | Inteligência artificial | `03_MEMORIA/14_IA`, `03_MEMORIA/20_TECNOLOGIAS_EMERGENTES` |
| `#F06595` | Projetos | `06_CRIACAO`, `03_MEMORIA/17_EXPERIENCIAS`, `03_MEMORIA/19_AMBIENTE_REAL` |
| `#A47148` | Aprendizado contínuo | `01_PERCEPCAO`, `02_ATENCAO`, `04_APRENDIZADO`, `05_RACIOCINIO`, `07_EXPERIMENTACAO`, `03_MEMORIA/01_FUNDAMENTOS`, `03_MEMORIA/18_PROCEDIMENTOS` |
| `#868E96` | Sistema do Celebro (IAs, infra, metacognição) | `00_INICIO`, `08_METACOGNICAO`, `09_INTEGRACAO_IA`, `10_INFRA`, `03_MEMORIA/22_MEMORIA_COGNITIVA`, `03_MEMORIA/21_INTERACAO_HUMANO_COMPUTADOR` |
