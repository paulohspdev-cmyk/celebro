# AGENTS.md — Protocolo comum das IAs no Celebro

Este repositório é a **memória tecnológica compartilhada** de Paulo. Obsidian é a interface, GitHub é a camada de compartilhamento e o Git guarda o histórico e permite recuperação.

Vale para Claude/Claude Code, Codex, ChatGPT, Cursor, Antigravity, Grok, Maestri e qualquer outra IA. Idioma: **português do Brasil**.

- Repositório: `https://github.com/paulohspdev-cmyk/celebro`
- Clone local: `D:\celebro`
- Infraestrutura local, fora do Git: `D:\celebro_infra` (índice de pesquisa, travas, baselines, testes)
- Ferramenta única: `py 10_INFRA/Scripts/celebro.py <comando>` (ajuda: `-h`)

## 1. Regras invioláveis

1. **Nunca** use `git push --force`, `git reset --hard`, `git clean`, `git checkout -- .`, `rebase -i` nem resolução automática de conflito (`-X ours/theirs`).
2. **Nunca** versione senhas, tokens, chaves, IPs/credenciais de clientes ou dados industriais privados. O hook `pre-commit` bloqueia os padrões mais comuns, mas a responsabilidade é de quem escreve.
3. **Não apague conhecimento.** O que ficou obsoleto vai para `11_ARQUIVO/Obsoletos` com `status: obsoleto` e o motivo.
4. **Não invente.** Distinga sempre: *pesquisado* ≠ *testado* ≠ *homologado* (propriedade `maturidade`, ver §5).
5. **Não crie notas vazias** nem links artificiais só para preencher o gráfico.
6. O cofre antigo `Segundo_Cerebro` é somente leitura até a migração aprovada por Paulo.
7. Não conecte equipamentos nem faça download para PLC/IHM.

## 2. Ciclo de sessão

### Ao iniciar (ler antes de escrever)
```
py 10_INFRA/Scripts/celebro.py iniciar --ia <IA> --tarefa "<assunto>"
```
Esse comando pega a **trava de escrita**, busca o GitHub e atualiza só por fast-forward. Se houver conflito pendente ou outra IA escrevendo, ele recusa.

Em seguida leia:
1. `09_INTEGRACAO_IA/Contexto/ULTIMA_SESSAO.md` e `ESTADO_ATUAL.md`;
2. `09_INTEGRACAO_IA/Transferencias/`: transferências endereçadas a você;
3. o resto sob demanda: `celebro.py buscar <termos> [--pasta 03_MEMORIA/06_AUTOMACAO]`.

Quem só vai **ler** não precisa da trava: basta `git pull --ff-only` (ou `celebro.py status`) e `buscar`.

### Ao finalizar (se houve mudança)
1. Registre a sessão em `09_INTEGRACAO_IA/<IA>/Historico/AAAA-MM-DD_HHMM_<IA>_<assunto>.md` (modelo `TPL_Sessao_IA`).
2. Atualize `ULTIMA_SESSAO.md` (reescreva), `ESTADO_ATUAL.md` (retrato, edite a linha), `PENDENCIAS.md` e `DECISOES.md` (uma linha por decisão).
3. Se outra IA deve continuar: `09_INTEGRACAO_IA/Transferencias/AAAA-MM-DD_<DE>_para_<PARA>_<assunto>.md`.
4. Salve:
```
py 10_INFRA/Scripts/celebro.py salvar --ia <IA> -m "<resumo>" [caminhos...]
```
Esse comando faz o commit `"<IA>: resumo"` (com `Origem-IA:` no corpo), busca o GitHub, integra sem conflito e publica. Por fim, solta a trava.

Use o relógio local (`Get-Date` / `date`), que está no fuso de Brasília. Nunca use UTC.

## 3. Escrita direta × revisão

| Tipo de alteração | Caminho |
|---|---|
| Registro de sessão, contexto, pendência, transferência, correção de digitação | direto na `main` (`salvar`) |
| Conhecimento novo ou alterado em `03_MEMORIA`, procedimento, dado de equipamento real, decisão técnica | **revisão**: `celebro.py revisao --ia X --nome assunto` → editar → `salvar` (publica o ramo e mostra o link do pull request) |
| Revisão | **outra** IA ou Paulo, no próprio ramo: parecer em `09_INTEGRACAO_IA/Revisoes_Cruzadas/` (modelo `TPL_Revisao`), commitado com a **própria** origem e **só depois** do último commit de conteúdo. O frontmatter precisa ter exatamente `revisor: <sua origem>`, `parecer: aprovado`, `ramo: revisao/X/assunto` e `commit_revisado: <hash do último commit de conteúdo, ≥ 12 caracteres>` (mostrado por `aprovar` quando recusa). O commit do parecer não pode alterar nada fora de `Revisoes_Cruzadas` |
| Incorporação | qualquer agente: `celebro.py aprovar --ia Y --ramo revisao/X/assunto`. O script pega a trava, resolve o ramo para um hash fixo, confere o parecer **naquele hash** e incorpora exatamente esse hash. Qualquer mudança de conteúdo depois do parecer invalida a aprovação (novo parecer). O merge registra `Proposto-por`, `Aprovado-por`, `Commit-revisado`, `Commit-incorporado` e `Executado-por`. Não existe autoaprovação local: Paulo aprova pelo pull request no GitHub (identidade autenticada) |

**Proteções automáticas** (hooks em `10_INFRA/Scripts/hooks`, ativados por `celebro.py instalar`):
- `pre-commit`: bloqueia segredos (o alerta nunca mostra o valor), arquivos com `privado: true` ou dentro de `06_CRIACAO/Projetos_Ativos/<projeto>/` (mesmo com `git add -f`) e alterações em `03_MEMORIA` direto na `main`;
- `commit-msg`: exige a origem exata (`CLAUDE: `, `CODEX: `...), sem sufixos; `salvar` recusa mensagem com origem diferente de `--ia`;
- `pre-push`: confere de novo todos os commits que vão para o GitHub (segredos, privados, origem) e recusa exclusão de ramo remoto.

**Limites honestos:** a origem é *declarada*, não autenticada, e um agente pode pular hooks locais (`--no-verify`). Só o GitHub garante contra isso: proteção da `main` (pull request obrigatório, aprovação, descartar aprovações antigas, sem force push/exclusão), *secret scanning* / *push protection* e, idealmente, contas ou chaves distintas por agente com commits assinados. Ver [[2027-01-02_CODEX_revisao_seguranca_celebro_py]].

**IAs em sandbox** (Codex CLI, ChatGPT Web) que não conseguem publicar: commitam num clone próprio ou abrem um pull request. Um agente local busca os commits originais (`git fetch <clone> <hash>`) e integra por fast-forward, sem reescrever autoria. Ver [[ERR-codex-sandbox-codificacao-e-git]].

Grave arquivos sempre em **UTF-8 sem BOM**; `celebro.py verificar` acusa acentos corrompidos.

## 4. Conflitos e recuperação

- **Duas IAs na mesma máquina:** a trava `D:\celebro_infra\locks\escrita.lock` (criação atômica, id de sessão) impede escrita simultânea. Cada comando renova a trava; ela vence 2 h após a última renovação e é assumida com registro (`escrita.lock.vencida-*`). Trava corrompida **bloqueia** até `liberar --forcar` autorizado por Paulo.
- **Máquinas diferentes:** a trava é local; a proteção entre máquinas é o Git (pull só fast-forward, rebase abortado em conflito, ramo `conflito/*`).
- **Alterações simultâneas no GitHub:** `salvar` tenta integrar. Se as mesmas linhas mudaram, ele **aborta a integração**, publica sua versão no ramo `conflito/<IA>-<data>` e mostra o link do pull request. Nada é perdido. A resolução é manual, feita por Paulo ou por uma IA com autorização, usando *Create a merge commit*.
- **Versões anteriores:** `celebro.py historico <arquivo>`; para restaurar, `celebro.py recuperar --ia X <arquivo> --versao <commit>` seguido de `salvar`.
- **Desfazer um commit:** `celebro.py desfazer --ia X <commit>` (usa `git revert`, que cria um commit inverso e preserva o histórico).

## 5. Padrão de conhecimento

Onde cada tipo de memória vive, as propriedades das notas e a localização canônica de fabricantes e modelos: [[MAPA_DA_MEMORIA]].

Frontmatter mínimo de toda nota:
```yaml
tipo: conhecimento | equipamento | procedimento | erro_solucao | decisao | experiencia | fonte | sessao_ia | transferencia | revisao | lacuna | indice
status: ativo | rascunho | obsoleto
maturidade: bruto | pesquisado | revisado | testado | homologado
atualizado: AAAA-MM-DD
autor: <IA ou PAULO>
fontes: []        # URL/documento e data de acesso
licenca:          # licença do material de origem, quando houver
revisado_por: []
```

- Links internos: `[[Nome da nota]]`. Nomes de arquivo únicos no cofre.
- Modelos: `10_INFRA/Modelos/`.
- Painel: `00_INICIO/Painel do Conhecimento.base`.

## 6. Particularidades por IA

Veja [[CAPACIDADES_DAS_IAS]] para saber como cada IA acessa o cofre (local, GitHub ou conector) e o que pode fazer.
