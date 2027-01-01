---
tipo: fonte
area: catalogo_git
dominio: "27_CATALOGO_PROJETOS_GIT_BIBLIOTECAS"
dominio_primario: "09_SCADA_IHM_DCS"
status: analisado
fonte:
  - "código-fonte clonado em D:/celebro_acervo/Codigo_Referencia/EP_ACERVO_TECNICO (commit 5721667), lido sem execução em 2026-12-28"
confianca: media
url_oficial: "https://github.com/riclolsen/OSHMI"
licenca: "GPL-3.0"
copiar_codigo_para_ep: "não"
clonado: true
commit: "5721667068d1be8613a339b31e4ef81e310edb55"
data_commit: 2026-05-02
caminho_local: "D:/celebro_acervo/Codigo_Referencia/EP_ACERVO_TECNICO/01_SCADA_COMPLETOS/OSHMI"
criado: 2026-12-28
atualizado: 2026-12-28
tags:
  - central_tecnica
  - catalogo_git
  - ficha_repositorio
origem: "Segundo_Cerebro/02_WIKI/20_CENTRAL_TECNICA/27_CATALOGO_PROJETOS_GIT_BIBLIOTECAS/09_SCADA/FICHA_REPO_OSHMI.md"
migrado_em: 2027-01-01
maturidade: a_classificar
---
# Ficha de repositório — OSHMI (Open Substation HMI)

**Caminho:** Central técnica › [[HUB_CATALOGO_PROJETOS_GIT|Catálogo de projetos Git e bibliotecas]] › [[ACERVO_TECNICO_EP|Acervo técnico EP]] › OSHMI (Open Substation HMI)

> [!info] Código clonado (`git clone --depth 1`) e lido **sem executar**. Pontos marcados *inferência* não foram confirmados.

## Identificação
| Campo | Valor |
|---|---|
| URL oficial | https://github.com/riclolsen/OSHMI |
| Mantenedor | Ricardo L. Olsen (mesmo autor do json-scada) |
| Commit / data | 5721667068d1be8613a339b31e4ef81e310edb55 / 2026-05-02 |
| Estado de manutenção | **sucedido pelo json-scada** (aviso no README); último commit em 2026-05-02, uso legado |
| Tamanho local | 1240 arquivos, 123 MB (2 arquivos Thumbs.db de nome inválido ficaram fora do checkout; irrelevante) |
| Licença | GPL-3.0 (LICENSE confere). **Copiar código para a EP: não** |
| Linguagens e frameworks | PHP, Lua, JavaScript/HTML5, SVG, C++ (DNP3, Modbus, QTester104 em Qt, mon_proc), C# (cliente IEC 61850), SQLite, Nginx; PostgreSQL e MongoDB opcionais |
| Documentação | README.md, `docs/`, manuais de operação e configuração (referenciados por .bat), vídeos e blog do autor (externos) |

## Arquitetura de software
IHM de subestação em Windows: servidor web Nginx + PHP (`htdocs/*.php`, ex. pntserver.php, tabserver.php, eventserver.php), script Lua de servidor (`conf_templates/script.lua`), processos de coleta separados que trocam dados por **JSON sobre UDP** e gravam em SQLite. Um supervisor (`mon_proc`) mantém os processos; shell dedicado (`hmishell`) pode substituir o shell do Windows e restringir o acesso. Arquitetura é a precursora do json-scada. Modo redundante servidor duplo, clientes ilimitados (README).

## Motor de tags
Lista de pontos em arquivo texto (`conf_templates/point_list.txt`), pontos calculados (`point_calc.txt`) e planilha Excel com macros para gerenciar a configuração (`oshmi_config_manager.xlsm`). Tratamento distinto de estados digitais, alarmes e eventos de proteção, verificação de faixa em analógicos (README). Esquema de qualidade: não verificado em detalhe.

## Aquisição de dados
Drivers independentes escrevem no servidor de dados; interface de dados e comandos em JSON/UDP para integração com IoT. O README alerta que o OSHMI não funciona como gateway de protocolos.

## Drivers e protocolos
Diretórios: `qtester104` (IEC 60870-5-104, Qt/C++), `DNP3` (baseado em OpenDNP3, C++), `iec61850_client` (C#), `modbus` (C++), `opc_client` (OPC DA/UA, .NET), `s7client` (Siemens S7) e configuração ICCP (`iccp_config.txt`). Mais antigo e menos modular que o json-scada.

## Sistema de alarmes
Visualizador de alarmes com filtros por subestação e prioridade; visualizador de eventos com resolução de milissegundos, carimbo de tempo de campo ou local e reconhecimento/eliminação em dois estágios, modo histórico; notificações de desktop em abertura de disjuntor por proteção (README).

## Historiador
Gravação histórica em SQLite (`db/`, scripts `process_hist`, `process_soe`, pragmas SQL); opções PostgreSQL (`PostgreSQL/`, `process_pg_hist`) e MongoDB; exportação para OData/JSON (PowerBI, Tableau), Grafana (`grafana/`), visualizador de curvas (`histwebview`) e gráficos Vega.

## Editor gráfico e sinópticos
Telas SVG com animações SCADA criadas por **extensão do Inkscape** (`inkscape_sage_src`), com exemplos de subestação (kor1.svg, kaw2.svg, kik3.svg, knh2.svg, office.svg em `conf_templates`), estilo High Performance HMI/ISA101, visualizador de tela e tendências. Os mesmos SVG de exemplo reaparecem no json-scada (`svg/`).

## APIs e integrações
JSON/UDP, OData, Tableau WDC, PowerBI, RSS, proxy PHP, Lua no servidor e JS no cliente.

## Autenticação e segurança
Controles simples via Nginx (`nginx_access_control.conf`, certificados de exemplo `nginx.crt/nginx.key` em conf_templates: possíveis credenciais de exemplo, não reproduzidas). Modelo de segurança bem inferior ao do json-scada (*inferência*).

## Testes e exemplos
Simulador (`sim_tr`, `Simulator.html`), cliente de teste Modbus aleatório, exemplos de configuração. Testes automatizados: não verificados.

## O que a EP pode desenvolver em arquitetura própria
1. Valor principal é **histórico e conceitual**: usar como referência de UX de IHM de subestação (telas, eventos em ms, reconhecimento em dois estágios).
2. Conceito de planilha Excel como configurador de pontos (útil para comissionamento em campo).
3. Estudar o paradigma SVG animado + script, mas implementar no json-scada ou na EP SCADA próprios.
Não há motivo técnico para preferir o OSHMI ao json-scada.

## Limitações, dependências e riscos
- GPL-3.0; foco Windows; stack antiga (PHP, Lua, Nginx, C++/Qt, C#).
- Sucedido por outro projeto: sem evolução esperada.
- Binários de terceiros no repositório (por exemplo MSVCRT40.DLL, TZEDIT.EXE na pasta bin): atenção a licenças.

## Relacionados
- [[ACERVO_TECNICO_EP]]
- [[HUB_PLATAFORMAS_SCADA_IIOT]]
- [[HUB_SCADA_IHM_DCS]]
- [[HUB_ALARMES_EVENTOS]]
- [[HUB_IEC_60870_5_104]]
- [[HUB_DNP3]]
- [[HUB_IEC_61850]]
- [[HUB_SUBESTACOES_PAINEIS]]
