---
tipo: indice
area: catalogo_git
dominio: "27_CATALOGO_PROJETOS_GIT_BIBLIOTECAS"
status: rascunho
fonte:
  - "D:/celebro_acervo/Codigo_Referencia/EP_ACERVO_TECNICO (31 clones; HEAD conferido com git rev-parse em 2026-12-31; LICENSE lido localmente nos 8 itens pedidos)"
  - "INVENTARIO_ACERVO.tsv (API do GitHub, 2026-12-28)"
  - "git ls-remote do Mosquitto (2026-12-31 07:34)"
  - "itens novos: conhecimento prévio do modelo, NÃO verificado (rede bloqueada pela guarda)"
confianca: baixa
criado: 2026-12-31
atualizado: 2026-12-31
tags:
  - central_tecnica
  - catalogo_git
  - acervo
  - pendencia
origem: "Segundo_Cerebro/02_WIKI/20_CENTRAL_TECNICA/27_CATALOGO_PROJETOS_GIT_BIBLIOTECAS/ACERVO_SCADA_EXPANSAO_20261231.md"
migrado_em: 2027-01-01
maturidade: a_classificar
---
# Expansão do acervo SCADA (2026-12-31)

**Caminho:** Central técnica › [[HUB_CATALOGO_PROJETOS_GIT|Catálogo de projetos Git e bibliotecas]] › [[ACERVO_TECNICO_EP|Acervo técnico EP]] › Expansão 2026-12-31

Pedido do Paulo (via ChatGPT, tarefa `tx_20261231_073356_df5359`): acrescentar ao acervo os SCADA e as ferramentas citados na conversa, priorizando código-fonte público oficial, sem duplicar clones.

> [!warning] **Nada foi baixado nesta tarefa.** Faltaram a autorização local de rede e o escopo de escrita em `D:/celebro_acervo/Codigo_Referencia/EP_ACERVO_TECNICO`. O manifesto, a fila e o script estão prontos em `04_SAIDA/EP_ACERVO_SCADA_EXPANSAO_20261231/` (veja o LEIA_ME_AUTORIZACAO_E_EXECUCAO (cofre antigo, não migrado: `04_SAIDA/EP_ACERVO_SCADA_EXPANSAO_20261231/LEIA_ME_AUTORIZACAO_E_EXECUCAO.md`), que traz a instrução exata de autorização).

## O que já estava no acervo (não duplicar)
Os 31 clones de 2026-12-28 continuam íntegros: HEAD igual ao inventário, sem `index.lock` e sem processo git ativo. Dos itens pedidos, **8 já existem**, e a licença foi conferida no arquivo LICENSE do commit local:

| Item | Licença no commit local | Commit | Observação |
|---|---|---|---|
| Rapid SCADA v6 | Apache-2.0 | e5abc30 | [[FICHA_REPO_RAPIDSCADA_SCADA_V6]] |
| FUXA | MIT | 2f37892 | [[FICHA_REPO_FUXA]] |
| ThingsBoard | **BUSL-1.1 a partir da 4.4.0**; antes, Apache-2.0 (inferido do LICENSE) | 1f9a714 | o grátis comercial vai só até 100 dispositivos e 1 servidor, com atribuição e chave de licença; vira Apache-2.0 após 4 anos por versão · [[FICHA_REPO_THINGSBOARD]] |
| genmon | GPL-2.0 | 379bfbc | dependência `bleson` vem direto de repositório Git · [[FICHA_REPO_GENMON]] |
| Scada-LTS | GPL-2.0 | f1cf088 | [[FICHA_REPO_SCADA_LTS]] |
| Eclipse NeoSCADA | EPL-1.0 | cb9fcb5 | arquivado desde 2019 · [[FICHA_REPO_ECLIPSE_NEOSCADA]] |
| Node-RED | Apache-2.0 | 3d7a7c4 | [[FICHA_REPO_NODE_RED]] |
| ThingsBoard Gateway | Apache-2.0 | f9d8ccd | submódulo `tb_mqtt_client` **não** baixado (fila Q12) · [[FICHA_REPO_THINGSBOARD_GATEWAY]] |

## Fila proposta, por classe (URL e licença **a verificar**)
| Classe | Itens (id da fila) |
|---|---|
| SCADA completos | OpenSCADA de oscada.org (Q07, **URL a localizar**), Rapid SCADA v5 legado (Q08), Rapid SCADA community (Q09); pendentes sem fonte confirmada: ScadaBR, ProviewR |
| Toolkits SCADA/DCS | Tango cppTango (Q20), EPICS Base (Q21) |
| Plataformas IoT | OpenRemote (Q06, AGPL), ThingsBoard última Apache-2.0 por tag < 4.4.0 (Q03), Apache StreamPipes (Q19) |
| Gateways e coleta | ThingsBoard Python SDK (Q12), Telegraf (Q13), Eclipse Kura (Q16), EdgeX (Q17), Neuron (Q18, só com licença aberta confirmada); pendente: OpenMUC |
| Broker MQTT | **Mosquitto (Q01, URL confirmada)**; EMQX fora da fila (BSL) |
| Historiadores e bancos | InfluxDB (Q05), PostgreSQL (Q10), TimescaleDB (Q24, pasta `tsl/` não reutilizável), QuestDB (Q25) |
| Visualização | Grafana (Q04, AGPL desde a 8.0; até a 7.5, Apache), ECharts (Q26), uPlot (Q27) |
| Monitoração de TI | Zabbix (Q11, AGPL desde a 7.0; até a 6.4, GPL-2.0) |
| Simuladores e laboratório | OpenPLC v3 (Q02), OpenPLC Editor (Q14), pymodbus (Q15), 4diac FORTE (Q22), Beremiz (Q23) |

## Comerciais: só documentação pública oficial
Ignition (inclui os exemplos públicos do SDK, com licença a verificar), Siemens WinCC (Classic, Unified e WinCC OA são produtos diferentes), Elipse E3/Power, AVEVA, FactoryTalk View, PcVue e VTScada. Não há crawler: só PDFs públicos escolhidos ou fornecidos pelo Paulo, em `D:/celebro_acervo/Codigo_Referencia/EP_ACERVO_TECNICO\10_DOCUMENTACAO\COMERCIAIS\<fabricante>`. **Código proprietário vazado não é buscado.**
**ARTX:** identidade pendente (DP-09). Nenhuma busca até o Paulo confirmar → [[HUB_ARTX]].

## OpenSCADA: projetos homônimos
| Nome | O que é | No acervo |
|---|---|---|
| **OpenSCADA** (oscada.org) | SCADA em C++/Qt de Roman Savochenko; GPL (a confirmar) | não; fila Q07, fonte oficial a localizar no site |
| openSCADA (openscada.org, Java) | projeto da IBH/inavare que virou Eclipse SCADA e depois **Eclipse NeoSCADA** | sim, como `neoscada` (arquivado) |
| open_scada_dms | DMS/SCADA elétrico do robidev, sem relação com os outros | sim |
| repositórios "openscada" de terceiros no GitHub | não oficiais | não usar |

## Pendências
- [ ] Paulo: autorizar rede e escrita em `D:/celebro_acervo/Codigo_Referencia/EP_ACERVO_TECNICO` (ou rodar o script localmente).
- [ ] Rodar a verificação com `-ConsultarApi` e atualizar o manifesto com licença, tamanho, commit e manutenção reais.
- [ ] Localizar a fonte oficial do OpenSCADA (oscada.org) e definir a tag da última versão Apache do ThingsBoard.
- [ ] Depois dos clones, escrever uma ficha por repositório (só fichas e índices no cofre; o código fica fora).
- [ ] Paulo: confirmar a identidade do ARTX.

## Relacionados
[[ACERVO_TECNICO_EP]] · [[CATALOGO_REPOSITORIOS_CANDIDATOS]] · [[HUB_PLATAFORMAS_SCADA_IIOT]] · [[HUB_OPENSCADA]] · [[HUB_GRAFANA]] · [[HUB_INFLUXDB]] · [[HUB_POSTGRESQL]] · [[HUB_ZABBIX]] · [[HUB_IGNITION]] · [[HUB_MQTT]]
