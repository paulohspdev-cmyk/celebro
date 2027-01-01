---
tipo: fonte
area: catalogo_git
dominio: "27_CATALOGO_PROJETOS_GIT_BIBLIOTECAS"
dominio_primario: "09_SCADA_IHM_DCS"
status: analisado
fonte:
  - "código-fonte clonado em D:/celebro_acervo/Codigo_Referencia/EP_ACERVO_TECNICO (commit cae4102), lido sem execução em 2026-12-28"
confianca: media
url_oficial: "https://github.com/pvbrowser/pvb"
licenca: "GPL-3.0 (programas) e LGPL-3.0 (bibliotecas), conforme LICENSE.GPL e LICENSE.LGPL"
copiar_codigo_para_ep: "sim, com condições, só nas bibliotecas LGPL (rllib, pvserver): ligar dinamicamente e permitir troca da biblioteca; NÃO copiar pvbrowser, pvdevelop e designer (GPL); libnodave embutida é GPL"
clonado: true
commit: "cae4102fc5d6e185f36936d223becd4537f6ad7c"
data_commit: 2023-10-17
caminho_local: "D:/celebro_acervo/Codigo_Referencia/EP_ACERVO_TECNICO/02_IHM_DCS/pvb"
criado: 2026-12-28
atualizado: 2026-12-28
tags:
  - central_tecnica
  - catalogo_git
  - ficha_repositorio
origem: "Segundo_Cerebro/02_WIKI/20_CENTRAL_TECNICA/27_CATALOGO_PROJETOS_GIT_BIBLIOTECAS/09_SCADA/FICHA_REPO_PVBROWSER.md"
migrado_em: 2027-01-01
maturidade: a_classificar
---
# Ficha de repositório — pvbrowser (pvb)

**Caminho:** Central técnica › [[HUB_CATALOGO_PROJETOS_GIT|Catálogo de projetos Git e bibliotecas]] › [[ACERVO_TECNICO_EP|Acervo técnico EP]] › pvbrowser

> [!info] Código clonado (`git clone --depth 1`) e lido **sem executar**. Pontos marcados *inferência* não foram confirmados.

## Identificação
| Campo | Valor |
|---|---|
| URL oficial | https://github.com/pvbrowser/pvb (site pvbrowser.org, citado em `LICENSE.GPL`) |
| Mantenedor | R. Lehrig (Lehrig Software Engineering), autor nos cabeçalhos, mais colaboradores |
| Commit / data | cae4102, 2023-10-17 |
| Estado de manutenção | Não arquivado; pouco ativo (último commit em 2023-10-17). Versão do pvserver `5.15.3` (`pvserver/processviewserver.h`) |
| Tamanho local | 12.248 arquivos, 220 MB. 9 arquivos ausentes no Windows por nomes inválidos ou conflito de maiúsculas (irrelevante) |
| Licença | GPL-3.0 + LGPL-3.0; ver explicação abaixo |
| Linguagens e frameworks | C++ com Qt (README cita Qt 4.x; arquivos `*.v5.cpp` e qwt 6.2 sugerem suporte a Qt5, *inferência*), Python/Lua via SWIG (`language_bindings/`), qmake |
| Documentação | `README.TXT`, `pvserver/` (HTML `doc.html`, `index.html`), pasta `doc/` mínima; manual completo no site (não verificado) |

### Qual licença vale para quê (LICENSE.GPL e LICENSE.LGPL lidos)
- `LICENSE.GPL` começa com a nota "Applies to our executables" e traz o texto da **GPL v3**. Vale para os programas: cliente `pvbrowser/` (cabeçalhos "General Public License, LICENSE.GPL"), IDE `pvdevelop/` e `designer/`. Redistribuir ou modificar esses programas exige abrir o código.
- `LICENSE.LGPL` começa com "Applies to our libraries" e traz o texto da **LGPL v3**. Vale para as bibliotecas: `rllib/` (111 arquivos com cabeçalho "LESSER GENERAL" em `rllib/lib`) e a biblioteca servidor `pvserver/` (por exemplo `processviewserver.h`). Um programa fechado pode usar essas bibliotecas se for ligado dinamicamente e o usuário puder substituir a biblioteca; mudanças na própria biblioteca voltam como LGPL.
- Exceções: `rllib/lib/nodave.c` (libnodave) e `rllib/foreign/libnodave` são **GPL**; `qwt/` tem a "Qwt License" (LGPL com exceções); código em `rllib/foreign/` (Hilscher CIF etc.) tem licenças próprias, não verificadas. Os cabeçalhos LGPL não citam a versão; assumimos a v3 do arquivo (inferência). O exemplo `pvsexample/` não traz cabeçalho de licença.
- Cliente e servidor se comunicam por TCP (porta 5050, segundo o `README`), então um pvserver proprietário coexiste com o cliente GPL como programa separado (interpretação técnica, não parecer jurídico).

## Arquitetura de software
Cliente leve `pvbrowser` (Qt) que renderiza telas descritas por um **servidor de processo** (`pvserver`, em C/C++ do cliente final) que envia comandos de interface por TCP. A lógica da tela mora no servidor ("máscaras" `Mask1.cpp`...), o cliente só desenha. `pvdevelop` é o IDE com designer Qt que gera código (C, e geradores para Python, Lua, Perl, PHP, Tcl). Plugin de navegador antigo em `browserplugin/` (obsoleto, *inferência*).

## Motor de tags
Não existe motor de tags. Os dados passam por *mailbox* e memória compartilhada entre daemons e a tela (`rlmailbox`, `rlsharedmemory`, `rldataacquisition*`).

## Aquisição de dados
Daemons de `rllib` (por exemplo para Modbus e Siemens) falam com a tela por mailbox + memória compartilhada.

## Drivers e protocolos
`rllib/lib`: Modbus (`rlmodbus`, cliente e daemon), Siemens S7 TCP e PPI (`rlsiemenstcp`, `rlppiclient`), libnodave, DF1, 3964R, CANopen, EIBnet/IP, OPC XML-DA (`rlopcxmlda`), Hilscher CIF (`rlhilschercif`), serial, UDP, webcam, JSON e leitura de arquivos. Cobertura ampla para um projeto de um autor.

## Sistema de alarmes
Não confirmado. Há log de eventos (`rleventlogserver`, `rlstate`) e relatórios (`rlreport`), mas nenhum motor de alarmes com reconhecimento (*inferência*).

## Historiador
Mínimo: `rlhistorylogger`/`rlhistoryreader` gravam texto tabulado com carimbo de tempo em CSV rotativo (descrito no cabeçalho). Não serve como historiador industrial.

## Editor gráfico e sinópticos
`pvdevelop` com Qt Designer, widgets Qwt, e animação SVG: `rlsvgcat`, `rlsvganimator`, `rlsvgvdi` e a função `gPlaySVG` no servidor; há exemplos `Example.svg`, `monitor.svg`, `circles.svg`. Conceito de SVG com ids animados por dados, anterior aos editores web.

## APIs e integrações
Bindings SWIG para Python e Lua (`language_bindings/`), integração SQL (`librllibsql`), OpenGL/VTK opcionais, servidor para Web (`pvbrowser` também como plugin).

## Autenticação e segurança
Existem opções de senha/SSL no cliente (arquivos `mainwindow.cpp`, `opt.cpp`) e menções no servidor, mas o modelo de segurança não foi verificado. Sem trilha de auditoria confirmada.

## Testes e exemplos
Exemplos `pvsexample/`, `template/`, `start_pvbapp/` com `example.ini`. Testes automatizados: não encontrados. Bibliotecas `.so` aparecem como arquivos de 17 bytes (links do Linux) no checkout Windows.

## O que a EP pode desenvolver em arquitetura própria
1. (Média) Estudar o modelo "servidor de tela + cliente leve" para telas remotas seguras no portal do cliente.
2. (Média) Conceito de SVG animado por ids (`rlsvganimator`) para o editor da EP SCADA.
3. (Média) Referência de drivers (Modbus, S7, CANopen, KNX/EIBnet) e como organizar mailbox/memória compartilhada.
4. (Baixa) Usar `rllib` como biblioteca LGPL ligada dinamicamente num daemon auxiliar, após revisão jurídica.

## Limitações, dependências e riscos
Desktop e Qt (não web); arquitetura de 2000-2006; GPL no cliente/IDE; mistura de licenças nas bibliotecas; muitos binários e arquivos de exemplo no repositório (220 MB); pouca atividade.

## Relacionados
- [[ACERVO_TECNICO_EP]]
- [[HUB_SCADA_IHM_DCS]]
- [[HUB_PLATAFORMAS_SCADA_IIOT]]
- [[HUB_FUNDAMENTOS_SCADA]]
- [[HUB_TAGS_DRIVERS]]
- [[HUB_MODBUS]]
- [[HUB_OPC_UA]]
