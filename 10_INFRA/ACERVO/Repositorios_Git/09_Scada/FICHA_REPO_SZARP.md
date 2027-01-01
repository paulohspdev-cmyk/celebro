---
tipo: fonte
area: catalogo_git
dominio: "27_CATALOGO_PROJETOS_GIT_BIBLIOTECAS"
dominio_primario: "09_SCADA_IHM_DCS"
status: analisado
fonte:
  - "código-fonte clonado em D:/celebro_acervo/Codigo_Referencia/EP_ACERVO_TECNICO (commit 99546ba), lido sem execução em 2026-12-28"
confianca: media
url_oficial: "https://github.com/Newterm/szarp"
licenca: "GPL-3.0"
copiar_codigo_para_ep: "não"
clonado: true
commit: "99546ba7a52e013357407b56878fb9473795e709"
data_commit: 2019-02-27
caminho_local: "D:/celebro_acervo/Codigo_Referencia/EP_ACERVO_TECNICO/01_SCADA_COMPLETOS/szarp"
criado: 2026-12-28
atualizado: 2026-12-28
tags:
  - central_tecnica
  - catalogo_git
  - ficha_repositorio
origem: "Segundo_Cerebro/02_WIKI/20_CENTRAL_TECNICA/27_CATALOGO_PROJETOS_GIT_BIBLIOTECAS/09_SCADA/FICHA_REPO_SZARP.md"
migrado_em: 2027-01-01
maturidade: a_classificar
---
# Ficha de repositório — SZARP

**Caminho:** Central técnica › [[HUB_CATALOGO_PROJETOS_GIT|Catálogo de projetos Git e bibliotecas]] › [[ACERVO_TECNICO_EP|Acervo técnico EP]] › SZARP

> [!info] Código clonado (`git clone --depth 1`) e lido **sem executar**. Pontos marcados *inferência* não foram confirmados.

## Identificação
| Campo | Valor |
|---|---|
| URL oficial | https://github.com/Newterm/szarp (o `README.md` informa que o projeto mudou para um GitLab da Newterm; site http://www.szarp.org/) |
| Mantenedor | Newterm (Polônia); origem na Praterm, desde 1991 (segundo o `README`) |
| Commit / data | 99546ba, 2019-02-27 |
| Estado de manutenção | **Arquivado** no GitHub; último commit 2019-02-27 |
| Tamanho local | 1.982 arquivos, 35 MB |
| Licença | GPL-3.0 (texto em `LICENSE`). **Atenção:** o `README` fala em "GPL 2.0 ou posterior" e os cabeçalhos dos fontes lidos dizem "versão 2 ou posterior" (264 arquivos C++ casaram; nenhum com "versão 3"). Em qualquer caso é GPL: **não copiar código** para produto fechado |
| Linguagens e frameworks | C++ (maioria), Python, wxWidgets (clientes), Qt4 (`qt4/filler2`), Autotools, libxml2/XSLT, ZeroMQ (`zmqhandler`), Protobuf, Lua (`sz4/lua_interpreter.cpp`), Pylons (web) |
| Documentação | `README`, `INSTALL`, `resources/documentation`, site externo (não verificado) |

## Arquitetura de software
Três camadas descritas no `README`: **line daemons** (drivers), **daemons de coleta** (`parcook`, `meaner3`, `python/meaner4`) e **clientes** (Raporter, Reporter4, Controller, Ekstraktor, Draw). Configuração central em XML (`params.xml`, ver `example-base/config/params.xml`) lida por `libSzarp2/ipk` (`TParam`, `TDevice`, `TUnit`, `TSzarpConfig`). O `cfgdealer` distribui a configuração aos daemons. Alvo: Debian/Raspbian; clientes também em Windows. Pensado para processos lentos (aquecimento urbano).

## Motor de tags
"Parâmetros" definidos em XML, com parâmetros **calculados/definidos** (`parcook/defdmn.cc`, `libSzarp2/ipk/tdefined.cc`, fórmulas em Lua) e médias/sondas por período (`meaner3/prober.cc`). Sem conceito explícito de qualidade OPC; valor ausente tratado por constante "sem dado" (*inferência* a partir do formato de bloco).

## Aquisição de dados
Daemons de linha em `parcook/*dmn.cc` lendo via serial/TCP e entregando por memória compartilhada/IPC ao `parcook`, depois ao `meaner`. A biblioteca `libSzarp2/linedmn` traz serial, TCP, ZeroMQ e M-Bus.

## Drivers e protocolos
Pelos nomes dos arquivos: Modbus RTU/TCP (mestre e escravo: `mbrtudmn`, `mbtcpdmn`, `boruta_modbus`), M-Bus, Siemens S7 (`snap7dmn`), IEC (`iecdmn`, conteúdo não verificado), Lumel, medidores de calor (Kamstrup, Pollustat, Infocal), DDE, Python por IPC (`pythondmn`), execução de programas (`execdmn`) e vários drivers de equipamentos regionais (por exemplo `kamsdmn`, `polludmn`, `zet`). Interessante para telemetria de medidores.

## Sistema de alarmes
Fraco: o cliente **Controller** (`wx/kontroler3`, `kontralarm.cc`) sinaliza irregularidades em parâmetros, e `meaner3/texecalarm.cc` executa ações por seção. Não há máquina de estados de alarme com reconhecimento (*inferência* pela estrutura de arquivos).

## Historiador
O ponto forte: banco **sz4** (`libSzarp2/sz4`: blocos, cache, compressão de arquivo, resolução arbitrária como 1 s ou 1 ms) e o legado `szbase`. Escrita por `python/meaner4/sz4writer.py`; leitura remota pelo servidor IKS (`iks/`) e consulta por Python (`python/pyszbase`). Draw (`wx/draw3`) é visualizador de tendências.

## Editor gráfico e sinópticos
Não se aplica de forma relevante: não há editor de telas sinópticas; visualização é por gráficos (Draw), listas (Raporter) e o utilitário `viszio` (janelas transparentes com valores). `www/pylons/sssweb` é uma interface web simples.

## APIs e integrações
ISL (`isl/server`, servidor HTTP/HTTPS de parâmetros com XSLT), IKS (protocolo TCP próprio entre locais), Protobuf (`libSzarp2/protobuf/paramsvalues.proto`), `parhub` e exportação para planilhas (Ekstraktor).

## Autenticação e segurança
ISL com SSL e PAM (`isl/server/ssl_server.cc`, `pam.cc`, `access.cc`, `auth_server.cc`); controle de acesso por arquivo (`resources/paramd_access.conf`). Sem trilha de auditoria confirmada.

## Testes e exemplos
`unit_tests/` (C++), `python/meaner4/unittests`, `libSzarp2/ipk/data_tests`; `example-base/` com daemons Python de exemplo (`pdmn_sample.py` etc.) e `params.xml`.

## O que a EP pode desenvolver em arquitetura própria
1. (Alta, só conceito) Historiador em blocos por tempo com resolução configurável e média/sonda por janela; escrever em Python/Rust sem copiar código.
2. (Média) Modelo "parâmetro definido por fórmula" com XML/JSON declarativo.
3. (Média) Padrão de line daemon isolado por driver com IPC/ZeroMQ para a camada de drivers da EP SCADA.
4. (Baixa) Leitura de medidores de energia e calor como referência de drivers.

## Limitações, dependências e riscos
**GPL**: qualquer trecho copiado contamina o produto fechado da EP; usar só como estudo. Arquivado desde 2019, depende de wxWidgets 2.x/Qt4 (obsoletos). Documentação em parte em polonês. Ideias e arquitetura são livres (ideias não são protegidas pela licença; não é parecer jurídico).

## Relacionados
- [[ACERVO_TECNICO_EP]]
- [[HUB_PLATAFORMAS_SCADA_IIOT]]
- [[HUB_SCADA_IHM_DCS]]
- [[HUB_FUNDAMENTOS_SCADA]]
- [[HUB_TAGS_DRIVERS]]
- [[HUB_SERIES_TEMPORAIS]]
- [[HUB_MODBUS]]
