---
tipo: fonte
area: catalogo_git
dominio: "27_CATALOGO_PROJETOS_GIT_BIBLIOTECAS"
dominio_primario: "09_SCADA_IHM_DCS"
status: analisado
fonte:
  - "código-fonte clonado em D:/celebro_acervo/Codigo_Referencia/EP_ACERVO_TECNICO (commit 7daa31e), lido sem execução em 2026-12-28"
confianca: media
url_oficial: "https://github.com/riclolsen/scadavis"
licenca: "GPL-3.0"
copiar_codigo_para_ep: "não: GPL-3.0 obriga a abrir todo o código derivado ou linkado; incompatível com produto comercial fechado. Servir apenas de estudo de ideias e arquitetura"
clonado: true
commit: "7daa31e2270fdbd2dfe1e7ccb169e38aa8699832"
data_commit: 2023-11-24
caminho_local: "D:/celebro_acervo/Codigo_Referencia/EP_ACERVO_TECNICO/06_EDITORES_SINOPTICOS_SVG/scadavis"
criado: 2026-12-28
atualizado: 2026-12-28
tags:
  - central_tecnica
  - catalogo_git
  - ficha_repositorio
origem: "Segundo_Cerebro/02_WIKI/20_CENTRAL_TECNICA/27_CATALOGO_PROJETOS_GIT_BIBLIOTECAS/09_SCADA/FICHA_REPO_SCADAVIS.md"
migrado_em: 2027-01-01
maturidade: a_classificar
---
# Ficha de repositório — SCADAvis.io (scadavis)

**Caminho:** Central técnica › [[HUB_CATALOGO_PROJETOS_GIT|Catálogo de projetos Git e bibliotecas]] › [[ACERVO_TECNICO_EP|Acervo técnico EP]] › SCADAvis.io

> [!info] Código clonado (`git clone --depth 1`) e lido **sem executar**. Pontos marcados *inferência* não foram confirmados.

> [!warning] O que este repositório é, com franqueza
> Contém o **motor de execução (runtime)** que anima SVG com dados e a API JavaScript para incorporar o sinóptico em páginas. **Não contém o editor gráfico.** O README diz que os displays são criados com "um editor Inkscape customizado" do serviço scadavis.io, e esse editor não está no repositório. Não é apenas exemplo: o runtime é código real (`websage.js` com cerca de 93 KB), mas o motor depende de arquivos SVG já preparados pelo editor externo.

## Identificação
| Campo | Valor |
|---|---|
| URL oficial | https://github.com/riclolsen/scadavis (site: https://scadavis.io) |
| Mantenedor | Ricardo L. Olsen / DSC Systems (cabeçalhos dos arquivos JS) |
| Commit / data | 7daa31e2270fdbd2dfe1e7ccb169e38aa8699832 / 2023-11-24 |
| Estado de manutenção | Pouco ativo: último commit em 2023-11-24 ("Delete legacy_options.js"); clone raso, histórico não lido |
| Tamanho local | 21 arquivos, 6 MB (a maior parte são bibliotecas minificadas e mapas em `cdn/`) |
| Licença | GPL-3.0 (`LICENSE` com texto da GPL v3; cabeçalhos dos JS reforçam GPL v3). Restrição: não copiar para produto fechado |
| Linguagens e frameworks | JavaScript, HTML, SVG; jQuery 3.6.1, Snap.svg, D3 v7, chroma.js, Vega e Vega-Lite 5 (em `cdn/`) |
| Documentação | Só o `README.md` (curto) e comentários JSDoc em `synopticapi.js`; documentação de uso no site externo (não lido) |

## Arquitetura de software
Quatro peças no repositório. (1) `synoptic.html`: página visualizadora executada dentro de um iframe. (2) `websage.js`: motor que lê o SVG, interpreta rótulos do Inkscape (`inkscape:label`) como definições de animação ("SAGE/XSAC", comentário no código) e atualiza propriedades visuais. (3) `vega_websage.js`: integração com Vega para gráficos. (4) `synopticapi.js`: classe `scadavis(container, iframeparams, svgurl)` que cria o iframe e conversa com ele por `postMessage`. `getjsondata.js` traz um exemplo de coleta via Ajax. `config_viewers_default.js` é configuração padrão.

## Motor de tags
Modelo simples: cada objeto do SVG referencia uma tag por nome; o programa hospedeiro envia valores com `storeValue(tag, valor)` e aplica com `updateValues()`; `getValue` lê de volta. Arrays globais (`V` para valores, `T` para tempos de alarme) em `websage.js`. Sem qualidade formal de tag além do que o dado trouxer (não verificado).

## Aquisição de dados
O repositório não adquire dados de campo. O hospedeiro faz a coleta e injeta valores; o exemplo `getjsondata.js` chama um endpoint PHP de simulação (`jsondatasimul.php`, não incluído). Fica claro que a ponte com a fonte real é responsabilidade de quem integra.

## Drivers e protocolos
Não se aplica: sem drivers. Há bloco comentado de cabeçalho de autorização Bearer no exemplo Ajax, não ativo.

## Sistema de alarmes
Existem sinais no motor: lista de objetos piscantes digitais e analógicos (`g_blinkList`, `g_blinkListAna`), período de pisca de 1 s e flag de alarme sonoro (`HAS_ALARMS`). É sinalização visual, não um motor de alarmes (sem ack, sem histórico).

## Historiador
Não se aplica. `vega_websage.js` permite gráficos Vega ligados a dados, sem armazenamento.

## Editor gráfico e sinópticos
Só o **runtime** de sinóptico: animações por atributos de visibilidade, preenchimento, opacidade, posição, rotação e escala (contagens em `websage.js`; lista exata de comandos não verificada), zoom e pan (`zoomTo`, ícones em `images/`). O editor é externo e não está aqui, o que impede avaliar como se criam as telas.

## APIs e integrações
API JS: `scadavis()`, `storeValue`, `updateValues`, `getValue`, `zoomTo`, `getIframe`, e `scadavisInit` (versão com promessa). Comunicação com o iframe via `postMessage`. Atenção: por padrão, `synopticapi.js` aponta `self` para `http://scadavis.io/synoptic/synoptic.html` (linhas ~152, 173, 214), isto é, usa o visualizador **hospedado** em serviço externo, salvo se o integrador passar outro endereço (inferência a confirmar). Em uso offline é preciso hospedar `synoptic.html` localmente.

## Autenticação e segurança
Nada próprio. Mensagens `postMessage` usam `domain` como origem de destino (verificar se há validação de origem na recepção: não confirmado). Uso do visualizador remoto implica enviar dados de processo a um terceiro, o que a EP deve evitar em dados de clientes.

## Testes e exemplos
Sem pasta de testes. Há um exemplo de uso no `README.md` e um link para simulação de subestação em CodePen (externo). `.github/FUNDING.yml` apenas.

## O que a EP pode desenvolver em arquitetura própria
1. **Aprender o modelo, sem copiar:** a ideia "SVG anotado + tag + animação declarativa + `postMessage` para isolar o visualizador" é a mais próxima do editor de sinópticos planejado para o EP SCADA (prioridade alta como referência).
2. Definir um **esquema próprio** de anotação de SVG (por exemplo atributos `data-ep-*`) e escrever o runtime do zero; usar Inkscape como editor inicial.
3. Estudar como `websage.js` trata piscar e zoom para listar requisitos, escrevendo código novo.
4. Qualquer cópia de código dele contaminaria o produto com GPL-3.0: não fazer.

## Limitações, dependências e riscos
- GPL-3.0: inutilizável como base de produto fechado. Só estudo.
- Editor ausente; o ciclo completo depende do serviço scadavis.io.
- Última atividade em 2023; jQuery 3.6.1 e libs antigas.
- Código monolítico (arquivos de dezenas de KB com variáveis globais): difícil de manter.
- Dependência do visualizador hospedado por padrão (privacidade e disponibilidade).

## Relacionados
- [[ACERVO_TECNICO_EP]]
- [[HUB_SCADA_IHM_DCS]]
- [[HUB_DASHBOARDS]]
