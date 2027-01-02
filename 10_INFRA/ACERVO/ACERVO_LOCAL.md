---
tipo: indice
status: ativo
maturidade: revisado
atualizado: 2027-01-02
autor: CLAUDE
fontes: []
revisado_por: []
---

# Acervo local (fora do cofre e fora do Git)

O material volumoso fica em **`D:\celebro_acervo`**, ao lado do cofre, pelos seguintes motivos:

- são centenas de milhares de arquivos (código de terceiros, árvores de projeto, binários Kinco `.dpj`/`.kpr`, zips);
- dentro do cofre, isso travaria o Obsidian, o índice FTS5 e o Git;
- parte do material é proprietária (projetos de clientes) ou tem licença que proíbe redistribuição.

O conhecimento extraído desse material fica **no cofre**, em notas com link para o caminho físico.

| Pasta | Conteúdo | Ficha/índice no cofre |
|---|---|---|
| `Codigo_Referencia\EP_ACERVO_TECNICO` | clones de leitura de SCADA, IHM, DCS, EMS, drivers, IoT e historiadores (código de terceiros, `--depth 1`) | `10_INFRA/ACERVO/Repositorios_Git/` (fichas `FICHA_REPO_*`, hub `ACERVO_TECNICO_EP`) |
| `Projetos\EP_MONITOR` | árvores de trabalho do EP MONITOR (PLC/IHM Kinco) | `06_CRIACAO/Projetos_Ativos/EP_MONITOR` (privado) |
| `Projetos\SISTEMA_DE_RACAO` | árvores de trabalho da IHM/PLC da ração, guias e kits | `06_CRIACAO/Projetos_Ativos/SISTEMA_DE_RACAO` (privado) |
| `Projetos\EP_IA_BRIDGE` | ponte/executor de IA v3 (desenvolvimento, congelado) e testes | `06_CRIACAO/Projetos_Ativos/EP_IA_BRIDGE` (privado) |
| `Projetos\RC_GERADORES\ProjetoGerador` | projeto RC Geradores (proprietário) | `06_CRIACAO/Projetos_Ativos/RC_GERADORES` (privado) |
| `Diversos` | capturas de tela e imagens avulsas | — |

## Regras

1. **Licença manda.** GPL, AGPL, BUSL ou sem licença: só estudar conceitos, sem copiar código. MIT, Apache, MPL, EPL e LGPL: uso permitido, cumprindo as condições.
2. Código de terceiros é **só leitura**: não executar, não commitar. Testes, só em laboratório isolado e com autorização de Paulo.
3. Projetos de clientes: os documentos legíveis (md, pdf, docx, xlsx, csv, html) têm cópia em `Projetos_Ativos/<PROJETO>/Documentos` para pesquisa no Obsidian. Os originais e binários ficam aqui.
4. Não há backup Git do acervo: ele é uma cópia da origem (ver [[PLANO_MIGRACAO_SEGUNDO_CEREBRO]]). Backup externo é pendência de Paulo.

**Não copiados** (permanecem na pasta de origem): backups antigos (`Backup_EP_EXECUTOR`, `Backup_Segundo_Cerebro`), repositório piloto descartável (`EP_MAESTRI_PILOTO*`), pastas vazias (`AnyDesk`, `Codex`, `Captures`), executável avulso (`webplugin.exe`) e atalho `.lnk`.

## Histórico do cofre antigo (2027-01-02)
- `D:\celebro_acervo\Historico\Segundo_Cerebro`: cópia integral do cofre antigo, com `.git` (10 560 arquivos, SHA-256 0 divergências). Os links "cofre antigo, não migrado" das notas migradas passam a valer para esta cópia.
- Saídas da ração (V404C, V405, UX_UI) e documentos avulsos copiados para `PROJETOS\SISTEMA_DE_RACAO` (566 arquivos, SHA-256 0 divergências).
- Resumo: `D:\celebro_infra\migracao\sha256\RESUMO_historico_2027-01-02.txt`.
- A pasta `D:\Celebro todo desorganizado…` fica liberada para exclusão por Paulo.
