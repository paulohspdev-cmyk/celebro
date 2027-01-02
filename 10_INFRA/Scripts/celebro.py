#!/usr/bin/env python3
"""celebro.py - ferramenta unica de leitura, pesquisa e escrita controlada do Celebro.

Usada por Paulo e por todas as IAs (Claude, Codex, ChatGPT, Cursor, Antigravity, Grok, Maestri).
Somente biblioteca padrao do Python. Nunca faz force push, reset destrutivo nem resolve conflitos sozinho.

Fluxo normal de escrita:
    py 10_INFRA/Scripts/celebro.py iniciar --ia CLAUDE          # trava + atualiza do GitHub
    ... editar notas ...
    py 10_INFRA/Scripts/celebro.py salvar --ia CLAUDE -m "resumo" [caminhos...]

Fluxo com revisao (conteudo que precisa de outra IA ou de Paulo):
    celebro.py revisao --ia CLAUDE --nome assunto               # cria branch revisao/CLAUDE/assunto
    celebro.py salvar  --ia CLAUDE -m "proposta"                 # publica a branch (pull request)
    celebro.py aprovar --ia CODEX --ramo revisao/CLAUDE/assunto  # revisor incorpora na main

Leitura: status | buscar <termos> | indexar | historico <arquivo> | verificar | lacunas | reavaliar
Recuperacao: recuperar --ia X <arquivo> --versao <commit> | desfazer --ia X <commit>
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import secrets
import socket
import sqlite3
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
INFRA = Path(os.environ.get("CELEBRO_INFRA", REPO.parent / "celebro_infra"))
LOCK = INFRA / "locks" / "escrita.lock"
DB = INFRA / "indice" / "celebro_fts.db"
MAIN = "main"
LOCK_VALIDADE_H = 2
IAS = ["CLAUDE", "CODEX", "CHATGPT", "CURSOR", "ANTIGRAVITY", "GROK", "MAESTRI", "PAULO"]
MSG_RE = re.compile(r"^(%s): .+" % "|".join(IAS))  # origem exata, sem sufixos (revisao CODEX 2027-01-02)
IGNORAR_DIRS = {".git", ".obsidian", ".trash", "node_modules", ".venv", "venv", "__pycache__", "dist", "build"}
SEGREDOS_CAT = [
    ("atribuicao de senha/token", re.compile(r"(?i)\b(senha|password|passwd|pwd|token|api[_-]?key|secret|client[_-]?secret|access[_-]?key|chave[_-]?api)\b\s*[:=]\s*['\"]?[^\s'\"]{6,}")),
    ("chave privada", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("token GitHub", re.compile(r"\b(ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{30,}\b|\bgithub_pat_[A-Za-z0-9_]{40,}\b")),
    ("chave OpenAI/Anthropic", re.compile(r"\bsk-(ant-|proj-)?[A-Za-z0-9_-]{20,}\b")),
    ("chave AWS", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("token Slack", re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{10,}\b")),
    ("chave Google", re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b")),
    ("JWT", re.compile(r"\beyJ[A-Za-z0-9_-]{10,}\.eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}")),
    ("credencial em URL", re.compile(r"\b[a-z][a-z0-9+.-]*://[^/\s:@]+:[^/\s:@]{4,}@")),
    ("token Bearer", re.compile(r"(?i)\bbearer\s+[A-Za-z0-9._~+/-]{20,}")),
    ("string de conexao Azure", re.compile(r"(?i)\b(AccountKey|SharedAccessKey)=[A-Za-z0-9+/=]{20,}")),
]
SEGREDOS = [rx for _, rx in SEGREDOS_CAT]
PRIVADO_RE = re.compile(r"\A---\n(?:.*\n)*?privado:\s*(true|sim|yes)\s*\n(?:.*\n)*?---", re.I)
PRIVADO_CAMINHO = re.compile(r"^06_CRIACAO/Projetos_Ativos/[^/]+/")
PROTEGIDO_MAIN = ("03_MEMORIA/",)  # conhecimento tecnico: so entra na main por ramo de revisao (merge)

# §§ entre letras (ç/ã corrompidos) em qualquer caixa; × so quando seguido de minuscula (c×digo, C×digo = ó corrompido),
# para nao acusar multiplicacao entre variaveis/siglas (A×B, NFC×NFD). Limite conhecido: C×DIGO todo em maiusculas.
MOJIBAKE = re.compile(r"[A-Za-z]§§[A-Za-z]|[A-Za-z]×[a-z]|Ã[£§©¡³ª­]|Ã\x83|â€")

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")


class Erro(Exception):
    pass


# ----------------------------------------------------------------------------- git
def git(*args, check=True, capture=True) -> subprocess.CompletedProcess:
    cmd = ["git", "-c", "core.quotepath=off", "-C", str(REPO), *args]
    r = subprocess.run(cmd, capture_output=capture, text=True, encoding="utf-8", errors="replace")
    if check and r.returncode != 0:
        raise Erro(f"git {' '.join(args)} falhou:\n{(r.stderr or r.stdout).strip()}")
    return r


def out(*args) -> str:
    return git(*args).stdout.strip()


def ramo_atual() -> str:
    return out("rev-parse", "--abbrev-ref", "HEAD")


def sujo() -> list[str]:
    return [l for l in git("status", "--porcelain").stdout.splitlines() if l.strip()]


def em_operacao() -> str | None:
    gd = Path(out("rev-parse", "--git-dir"))
    gd = gd if gd.is_absolute() else REPO / gd
    for nome, op in (("rebase-merge", "rebase"), ("rebase-apply", "rebase"), ("MERGE_HEAD", "merge"),
                     ("REVERT_HEAD", "revert"), ("CHERRY_PICK_HEAD", "cherry-pick")):
        if (gd / nome).exists():
            return op
    return None


def fetch():
    git("fetch", "--prune", "origin")


def divergencia(ramo: str) -> tuple[int, int]:
    """(a_frente, atras) do ramo local em relacao a origin/ramo."""
    if git("rev-parse", "--verify", "--quiet", f"origin/{ramo}", check=False).returncode != 0:
        return (int(out("rev-list", "--count", ramo)), 0)
    a, b = out("rev-list", "--left-right", "--count", f"{ramo}...origin/{ramo}").split()
    return int(a), int(b)


def url_pr(ramo: str) -> str:
    u = out("remote", "get-url", "origin")
    u = re.sub(r"\.git$", "", u).replace("git@github.com:", "https://github.com/")
    return f"{u}/compare/{MAIN}...{ramo}?expand=1"


def validar_ia(ia: str) -> str:
    ia = ia.strip().upper()
    if ia not in IAS:
        raise Erro(f"IA desconhecida: {ia}. Use exatamente uma de: {', '.join(IAS)}")
    return ia


def origem_de(assunto: str) -> str | None:
    """Origem declarada no titulo do commit (exata) ou None."""
    m = MSG_RE.match(assunto)
    return m.group(1) if m else None


# ----------------------------------------------------------------------------- trava
# Trava local por maquina (revisao CODEX 2027-01-02): criacao atomica (O_EXCL), id de sessao, renovacao a cada
# comando, expiracao contada da ultima renovacao, trava corrompida BLOQUEIA (nao e tratada como vencida) e
# tomada de trava vencida por renomeacao atomica com conferencia da sessao. Entre maquinas, a protecao e o Git:
# pull so fast-forward, rebase abortado em conflito e ramo conflito/* publicado (nada e sobrescrito).
def _agora() -> str:
    return dt.datetime.now().isoformat(timespec="seconds")


def ler_trava() -> dict | None:
    try:
        txt = LOCK.read_text(encoding="utf-8")
    except FileNotFoundError:
        return None
    try:
        t = json.loads(txt)
        if not isinstance(t, dict) or "ia" not in t:
            raise ValueError
        return t
    except Exception:
        return {"ia": "?", "inicio": "?", "corrompida": True}


def trava_vencida(t: dict) -> bool:
    if t.get("corrompida"):
        return False  # corrompida bloqueia ate 'liberar --forcar' autorizado por Paulo
    try:
        ref = dt.datetime.fromisoformat(t.get("renovada") or t["inicio"])
    except Exception:
        return False
    return dt.datetime.now() - ref > dt.timedelta(hours=LOCK_VALIDADE_H)


def _gravar_atomico(dados: dict):
    tmp = LOCK.with_name(f"{LOCK.name}.{os.getpid()}.tmp")
    tmp.write_text(json.dumps(dados, ensure_ascii=False), encoding="utf-8")
    os.replace(tmp, LOCK)


def _criar_exclusivo(dados: dict) -> bool:
    try:
        fd = os.open(LOCK, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
    except FileExistsError:
        return False
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(json.dumps(dados, ensure_ascii=False))
    return True


def pegar_trava(ia: str, tarefa: str = ""):
    LOCK.parent.mkdir(parents=True, exist_ok=True)
    novo = {"ia": ia, "sessao": secrets.token_hex(8), "inicio": _agora(), "renovada": _agora(),
            "host": socket.gethostname(), "pid": os.getpid(), "tarefa": tarefa}
    for _ in range(3):
        if _criar_exclusivo(novo):
            return
        t = ler_trava()
        if t is None:
            continue
        if t.get("corrompida"):
            raise Erro(f"Trava corrompida em {LOCK}. Nada foi alterado. Confira se outra IA esta escrevendo e "
                       f"so entao rode 'liberar --forcar' com autorizacao de Paulo.")
        if t.get("ia") == ia and not trava_vencida(t):
            t["renovada"] = _agora()
            if tarefa:
                t["tarefa"] = tarefa
            _gravar_atomico(t)
            return
        if not trava_vencida(t):
            raise Erro(f"Escrita travada por {t.get('ia')} (sessao {t.get('sessao', '?')}, {t.get('host', '?')}) desde "
                       f"{t.get('inicio')} ({t.get('tarefa', '')}). Aguarde ou peca a {t.get('ia')} para rodar 'liberar'. "
                       f"A trava vence {LOCK_VALIDADE_H} h apos a ultima renovacao ({t.get('renovada', t.get('inicio'))}).")
        vencida = LOCK.with_name(f"{LOCK.name}.vencida-{dt.datetime.now():%Y%m%d%H%M%S}-{os.getpid()}")
        try:
            os.rename(LOCK, vencida)
        except FileNotFoundError:
            continue
        tomada = ler_json(vencida)
        if tomada.get("sessao") != t.get("sessao"):  # outro processo trocou a trava entre a leitura e a renomeacao
            try:
                os.rename(vencida, LOCK)
            except OSError:
                pass
            raise Erro("Concorrencia na tomada da trava vencida; tente de novo.")
        print(f"[aviso] trava vencida de {t.get('ia')} ({t.get('renovada', t.get('inicio'))}) assumida por {ia}; "
              f"registro guardado em {vencida.name}.")
    raise Erro("Nao consegui obter a trava de escrita (concorrencia); tente de novo.")


def ler_json(p: Path) -> dict:
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        return {}


def soltar_trava(ia: str, forcar=False):
    t = ler_trava()
    if not t:
        return
    if t.get("ia") != ia and not forcar:
        raise Erro(f"A trava pertence a {t.get('ia')}; use --forcar somente com autorizacao de Paulo.")
    if forcar and t.get("ia") != ia:
        arq = LOCK.with_name(f"{LOCK.name}.forcada-{dt.datetime.now():%Y%m%d%H%M%S}")
        os.replace(LOCK, arq)
        print(f"[aviso] trava de {t.get('ia')} removida a forca por {ia}; registro em {arq.name}.")
        return
    LOCK.unlink(missing_ok=True)


def exigir_trava(ia: str):
    pegar_trava(ia)  # cria, ou renova se ja for desta IA


# ----------------------------------------------------------------------------- seguranca
def categoria_segredo(linha: str) -> str | None:
    for nome, rx in SEGREDOS_CAT:
        if rx.search(linha):
            return nome
    return None


def segredos_no_diff(diff: str) -> list[str]:
    """Achados mascarados (caminho:linha - categoria). Nunca imprime o valor."""
    achados, arq, n = [], "?", 0
    for linha in diff.splitlines():
        if linha.startswith("+++ "):
            arq = linha[6:] if linha.startswith("+++ b/") else linha[4:]
        elif linha.startswith("@@"):
            m = re.search(r"\+(\d+)", linha)
            n = int(m.group(1)) if m else 0
        elif linha.startswith("+") and not linha.startswith("+++"):
            cat = categoria_segredo(linha[1:])
            if cat:
                achados.append(f"{arq}:{n} - {cat} (valor ocultado)")
            n += 1
    return achados


def verificar_segredos_staged() -> list[str]:
    return segredos_no_diff(git("diff", "--cached", "-U0", "--no-color").stdout)


def privados_em(arquivos: list[str], ref: str) -> list[str]:
    """Arquivos que nao podem ser publicados: pasta de projetos de clientes ou frontmatter privado: true."""
    ruins = []
    for f in arquivos:
        if PRIVADO_CAMINHO.match(f):
            ruins.append(f"{f} (pasta de projeto privada)")
            continue
        if f.endswith(".md"):
            txt = git("show", f"{ref}{f}", check=False).stdout[:4000]
            if PRIVADO_RE.search(txt.replace("\r\n", "\n")):
                ruins.append(f"{f} (privado: true)")
    return ruins


def cmd_hook_pre_commit(_):
    erros = []
    achados = verificar_segredos_staged()
    if achados:
        erros.append("possivel segredo/credencial (remova antes de versionar):")
        erros += ["  - " + x for x in achados[:20]]
    staged = [l for l in git("diff", "--cached", "--name-only", "--diff-filter=ACMR").stdout.splitlines() if l]
    priv = privados_em(staged, ":")
    if priv:
        erros.append("arquivo privado no commit (o repositorio pode ser publico):")
        erros += ["  - " + x for x in priv[:20]]
    if ramo_atual() == MAIN:
        prot = [f for f in git("diff", "--cached", "--name-only").stdout.splitlines() if f.startswith(PROTEGIDO_MAIN)]
        if prot:
            erros.append("conhecimento tecnico (03_MEMORIA) nao entra direto na main: use 'celebro.py revisao' "
                         "e a revisao cruzada (AGENTS.md sec. 3). Arquivos:")
            erros += ["  - " + x for x in prot[:20]]
    if erros:
        print("BLOQUEADO pelo Celebro:\n" + "\n".join(erros), file=sys.stderr)
        sys.exit(1)


def cmd_hook_pre_push(_):
    """Confere os commits que vao para o GitHub: segredos, arquivos privados e origem declarada."""
    zero = "0" * 40
    erros = []
    for linha in sys.stdin.read().splitlines():
        partes = linha.split()
        if len(partes) != 4:
            continue
        _, local_sha, remoto_ref, remoto_sha = partes
        if local_sha == zero:
            erros.append(f"exclusao de ramo remoto {remoto_ref} recusada pelo Celebro (faca pelo GitHub, se Paulo autorizar).")
            continue
        base = remoto_sha if remoto_sha != zero else f"origin/{MAIN}"
        if git("cat-file", "-e", base, check=False).returncode != 0:
            base = f"origin/{MAIN}"
        faixa = f"{base}..{local_sha}"
        for c in out("rev-list", "--no-merges", "--format=%H %s", faixa).splitlines():
            if c.startswith("commit "):
                continue
            h, _, assunto = c.partition(" ")
            if not origem_de(assunto) and not assunto.startswith(("Merge ", "Revert ")):
                erros.append(f"commit {h[:10]} sem origem valida: {assunto[:60]!r}")
        erros += ["segredo: " + x for x in segredos_no_diff(git("diff", "-U0", "--no-color", base, local_sha).stdout)]
        mudados = [f for f in git("diff", "--name-only", "--diff-filter=ACMR", base, local_sha).stdout.splitlines() if f]
        erros += ["privado: " + x for x in privados_em(mudados, f"{local_sha}:")]
    if erros:
        print("PUSH BLOQUEADO pelo Celebro:\n  - " + "\n  - ".join(erros[:30]), file=sys.stderr)
        sys.exit(1)


def cmd_hook_commit_msg(a):
    msg = Path(a.arquivo).read_text(encoding="utf-8", errors="replace").strip().splitlines()
    primeira = msg[0] if msg else ""
    if primeira.startswith(("Merge ", "Revert ")) or MSG_RE.match(primeira):
        return
    print(f"BLOQUEADO: a mensagem do commit deve comecar com a origem, ex. 'CLAUDE: resumo'.\n"
          f"Origens validas: {', '.join(IAS)}. Recebido: {primeira!r}", file=sys.stderr)
    sys.exit(1)


# ----------------------------------------------------------------------------- comandos de escrita
def cmd_instalar(_):
    git("config", "core.hooksPath", "10_INFRA/Scripts/hooks")
    git("config", "pull.ff", "only")
    git("config", "core.autocrlf", "false")
    git("config", "merge.conflictstyle", "diff3")
    for d in (LOCK.parent, DB.parent):
        d.mkdir(parents=True, exist_ok=True)
    print(f"OK: hooks ativos, pull somente fast-forward. Infra local: {INFRA}")


def cmd_status(a):
    fetch()
    r = ramo_atual()
    fr, at = divergencia(r)
    t = ler_trava()
    print(f"Repositorio : {REPO}")
    print(f"Ramo        : {r}   (a frente: {fr}, atras: {at} de origin/{r})")
    op = em_operacao()
    if op:
        print(f"ATENCAO     : {op} em andamento - resolva antes de continuar.")
    if t:
        print(f"Trava       : {t.get('ia')} desde {t.get('inicio')} {t.get('tarefa', '')}"
              + (" (VENCIDA)" if trava_vencida(t) else ""))
    else:
        print("Trava       : livre")
    s = sujo()
    print(f"Alteracoes  : {len(s)} arquivo(s) local(is) nao salvos")
    for l in s[:15]:
        print("   " + l)
    print("Ultimos commits:")
    print(out("log", "--oneline", "-8", "--all", "--decorate=short"))


def cmd_iniciar(a):
    ia = validar_ia(a.ia)
    op = em_operacao()
    if op:
        raise Erro(f"Ha um {op} em andamento no repositorio. Resolva antes (git status).")
    pegar_trava(ia, a.tarefa or "")
    fetch()
    r = ramo_atual()
    fr, at = divergencia(r)
    if at and sujo():
        print(f"[aviso] {at} commit(s) remotos novos e ha alteracoes locais nao salvas. "
              f"Nao atualizei para nao sobrescrever nada. Rode 'salvar' primeiro.")
    elif at and fr:
        raise Erro(f"O ramo {r} divergiu de origin/{r} ({fr} local x {at} remoto). "
                   f"Existe conflito pendente: veja 'status' e o pull request de conflito.")
    elif at:
        git("merge", "--ff-only", f"origin/{r}")
        print(f"Atualizado: {at} commit(s) recebidos do GitHub.")
    else:
        print("Ja atualizado com o GitHub.")
    print(f"Trava de escrita: {ia}. Ao terminar: celebro.py salvar --ia {ia} -m \"resumo\"")
    indexar(silencioso=True)


def cmd_sincronizar(a):
    """Incorpora alteracoes feitas no GitHub (ChatGPT, outra maquina, pull request) com seguranca:
    so na main, so fast-forward, so com arvore limpa e sem trava de escrita ativa. Nunca faz merge/rebase."""
    log = INFRA / "logs" / "sincronizar.log"
    log.parent.mkdir(parents=True, exist_ok=True)
    def registrar(msg):
        linha = f"{_agora()} {msg}"
        print(linha)
        with open(log, "a", encoding="utf-8") as f:
            f.write(linha + "\n")
    fetch()
    r = ramo_atual()
    fr, at = divergencia(MAIN)
    if not at:
        if not a.silencioso:
            registrar(f"sem novidades no GitHub (main a frente: {fr})")
        return
    novos = out("log", "--format=%h %s", f"{MAIN}..origin/{MAIN}").splitlines()
    t = ler_trava()
    motivo = None
    if r != MAIN:
        motivo = f"ramo atual e {r}"
    elif em_operacao():
        motivo = "operacao git em andamento"
    elif t and not trava_vencida(t):
        motivo = f"trava ativa de {t.get('ia')} (sessao {t.get('sessao', '?')})"
    elif sujo():
        motivo = "ha alteracoes locais nao salvas"
    elif fr:
        motivo = f"main local tem {fr} commit(s) nao publicados (divergencia)"
    if motivo:
        registrar(f"{at} commit(s) novos no GitHub NAO incorporados: {motivo}. Rode 'celebro.py iniciar' quando puder.")
        for l in novos[:10]:
            registrar(f"   remoto: {l}")
        return
    git("merge", "--ff-only", f"origin/{MAIN}")
    indexar(silencioso=True)
    registrar(f"incorporados {at} commit(s) do GitHub por fast-forward:")
    for l in novos[:20]:
        registrar(f"   {l}")


def sincronizar_e_publicar(ia: str) -> bool:
    """Integra commits remotos sem perda e publica. Retorna False se caiu em conflito."""
    r = ramo_atual()
    fetch()
    existe_remoto = git("rev-parse", "--verify", "--quiet", f"origin/{r}", check=False).returncode == 0
    if existe_remoto:
        fr, at = divergencia(r)
        if at:
            reb = git("rebase", f"origin/{r}", check=False)
            if reb.returncode != 0:
                ab = git("rebase", "--abort", check=False)
                if ab.returncode != 0 or em_operacao():
                    raise Erro("O rebase falhou e o 'rebase --abort' tambem falhou. NAO continue: rode 'git status', "
                               "guarde o estado e avise Paulo. Nada foi publicado.")
                ts = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
                ramo_c = f"conflito/{ia}-{ts}"
                git("branch", ramo_c)
                git("push", "-u", "origin", ramo_c)
                print("\nCONFLITO: outra pessoa/IA alterou as mesmas linhas no GitHub.")
                print(f"Nada foi perdido. Sua versao foi publicada no ramo '{ramo_c}'.")
                print(f"Abra o pull request e resolva manualmente (use 'Create a merge commit'):\n  {url_pr(ramo_c)}")
                print(f"O ramo local '{r}' fica com sua versao; 'iniciar' ficara bloqueado ate a resolucao.")
                return False
            print(f"Integrados {at} commit(s) remotos sem conflito.")
    if existe_remoto:
        git("push", "origin", r)
    else:
        git("push", "-u", "origin", r)
    return True


def cmd_salvar(a):
    ia = validar_ia(a.ia)
    if em_operacao():
        raise Erro("Ha uma operacao git em andamento. Resolva antes de salvar.")
    exigir_trava(ia)
    caminhos = a.caminhos or ["."]
    git("add", "-A", "--", *caminhos)
    if not git("diff", "--cached", "--name-only").stdout.strip():
        print("Nada para salvar.")
    else:
        achados = verificar_segredos_staged()
        if achados:
            git("reset", "-q", "--", *caminhos)  # apenas tira do stage; arquivos intactos
            raise Erro("Possivel segredo detectado; nada foi commitado:\n  " + "\n  ".join(achados[:20]))
        decl = origem_de(a.mensagem)
        if decl and decl != ia:
            git("reset", "-q", "--", *caminhos)
            raise Erro(f"A mensagem declara origem {decl}, mas --ia e {ia}. Nada foi commitado.")
        msg = a.mensagem if decl else f"{ia}: {a.mensagem}"
        t = ler_trava() or {}
        corpo = f"{msg}\n\nOrigem-IA: {ia}\nSessao: {t.get('sessao', '?')}\nMaquina: {socket.gethostname()}\n"
        p =subprocess.run(["git", "-C", str(REPO), "commit", "-q", "-F", "-"], input=corpo, text=True,
                           encoding="utf-8", capture_output=True)
        if p.returncode != 0:
            raise Erro("commit recusado:\n" + (p.stderr or p.stdout))
        print("Commit:", out("log", "--oneline", "-1"))
    if a.local:
        print("Salvo apenas localmente (--local).")
    else:
        ok = sincronizar_e_publicar(ia)
        r = ramo_atual()
        if ok:
            print(f"Publicado em origin/{r}.")
            if r != MAIN:
                print(f"Pull request para revisao: {url_pr(r)}")
    if not a.manter_trava:
        soltar_trava(ia)
    indexar(silencioso=True)


def cmd_revisao(a):
    ia = validar_ia(a.ia)
    if sujo():
        raise Erro("Ha alteracoes nao salvas; salve-as antes de abrir uma revisao.")
    pegar_trava(ia, f"revisao {a.nome}")
    fetch()
    slug = re.sub(r"[^a-z0-9_-]+", "-", a.nome.lower()).strip("-")
    ramo = f"revisao/{ia}/{slug}"
    git("switch", "-c", ramo, f"origin/{MAIN}")
    print(f"Ramo de revisao criado: {ramo}. Edite e rode: celebro.py salvar --ia {ia} -m \"...\"")


REVISOES = "09_INTEGRACAO_IA/Revisoes_Cruzadas/"


def frontmatter(txt: str) -> dict:
    m = re.match(r"\A---\r?\n(.*?)\r?\n---", txt, re.S)
    d = {}
    for l in (m.group(1).splitlines() if m else []):
        k, sep, v = l.partition(":")
        if sep and not l.startswith((" ", "\t", "-")):
            d[k.strip()] = v.strip().strip("'\"")
    return d


def arquivos_do_commit(h: str) -> list[str]:
    return [f for f in out("diff-tree", "--no-commit-id", "--name-only", "-r", h).splitlines() if f]


def analisar_revisao(ramo: str, sha: str) -> tuple[str, set[str], str]:
    """Regras (revisao CODEX 2027-01-02):
    - proponente = origem exata do 1o commit do ramo;
    - alvo = ULTIMO commit do ramo que altera algo fora de Revisoes_Cruzadas (o conteudo revisado);
    - parecer valido = arquivo em Revisoes_Cruzadas, commitado DEPOIS do alvo por origem != proponente, com
      frontmatter exato: revisor == origem do commit, parecer == aprovado, commit_revisado == hash do alvo
      (>= 12 caracteres) e ramo == nome do ramo; o arquivo nao pode ter sido alterado depois por outro commit.
    Qualquer mudanca de conteudo depois do parecer muda o alvo e invalida a aprovacao."""
    commits = [l.split(" ", 1) for l in out("log", "--reverse", "--no-merges", "--format=%H %s",
                                             f"origin/{MAIN}..{sha}").splitlines()]
    if not commits:
        raise Erro(f"O ramo {ramo} nao tem commits novos em relacao a {MAIN}.")
    proponente = origem_de(commits[0][1])
    if not proponente:
        raise Erro(f"O primeiro commit do ramo nao declara origem valida: {commits[0][1]!r}")
    conteudo = [i for i, (h, _) in enumerate(commits) if any(not f.startswith(REVISOES) for f in arquivos_do_commit(h))]
    if not conteudo:
        raise Erro(f"O ramo {ramo} so tem pareceres, nenhum conteudo para incorporar.")
    i_alvo = conteudo[-1]
    alvo = commits[i_alvo][0]
    revisores = set()
    for h, assunto in commits[i_alvo + 1:]:
        origem = origem_de(assunto)
        if not origem or origem == proponente:
            continue
        for f in arquivos_do_commit(h):
            txt = git("show", f"{h}:{f}", check=False).stdout
            fm = frontmatter(txt)
            cr = fm.get("commit_revisado", "")
            if (fm.get("parecer", "").lower() == "aprovado" and fm.get("revisor", "").upper() == origem
                    and len(cr) >= 12 and alvo.startswith(cr.lower()) and fm.get("ramo") == ramo
                    and git("show", f"{sha}:{f}", check=False).stdout == txt):
                revisores.add(origem)
    return proponente, revisores, alvo


def cmd_aprovar(a):
    ia = validar_ia(a.ia)
    if sujo():
        raise Erro("Ha alteracoes nao salvas; salve-as antes de aprovar.")
    pegar_trava(ia, f"aprovar {a.ramo}")  # trava ANTES de validar: o que foi validado e o que e incorporado
    try:
        fetch()
        sha = out("rev-parse", f"origin/{a.ramo}")
        proponente, revisores, alvo = analisar_revisao(a.ramo, sha)
        if not revisores:
            raise Erro(f"O ramo {a.ramo} nao tem parecer valido em {REVISOES}: precisa de 'parecer: aprovado', "
                       f"'revisor' = origem do commit (diferente de {proponente}), 'ramo: {a.ramo}' e "
                       f"'commit_revisado: {alvo[:12]}' (ultimo commit de conteudo). Se o conteudo mudou depois do "
                       f"parecer, e preciso novo parecer. Paulo pode aprovar pelo pull request no GitHub.")
        git("switch", MAIN)
        git("merge", "--ff-only", f"origin/{MAIN}")
        quem = ", ".join(sorted(revisores))
        m = git("merge", "--no-ff", sha, "-m",
                f"{ia}: incorporar {a.ramo}\n\nProposto-por: {proponente}\nAprovado-por: {quem}\n"
                f"Commit-revisado: {alvo}\nCommit-incorporado: {sha}\nExecutado-por: {ia}\n", check=False)
        if m.returncode != 0:
            ab = git("merge", "--abort", check=False)
            if ab.returncode != 0 or em_operacao():
                raise Erro("Merge falhou e 'merge --abort' tambem. NAO continue; rode 'git status' e avise Paulo.")
            raise Erro(f"O ramo {a.ramo} conflita com a main. Nada foi alterado. Resolva pelo pull request:\n  {url_pr(a.ramo)}")
        p = git("push", "origin", MAIN, check=False)
        if p.returncode != 0:
            raise Erro(f"Merge feito localmente mas o push falhou (nada foi perdido; a main local esta a frente). "
                       f"Rode 'celebro.py status' e tente 'salvar' de novo. Detalhe:\n{(p.stderr or p.stdout).strip()}")
        print(f"Aprovado e publicado: {out('log', '--oneline', '-1')}")
    finally:
        soltar_trava(ia)
    indexar(silencioso=True)


def cmd_liberar(a):
    soltar_trava(validar_ia(a.ia), a.forcar)
    print("Trava liberada.")


def cmd_historico(a):
    print(out("log", "--follow", "--format=%h %ad %s", "--date=format:%Y-%m-%d %H:%M", "-n", str(a.n), "--", a.arquivo))


def cmd_recuperar(a):
    ia = validar_ia(a.ia)
    exigir_trava(ia)
    git("restore", f"--source={a.versao}", "--", a.arquivo)
    print(f"{a.arquivo} restaurado da versao {a.versao} (ainda nao salvo). Revise e rode 'salvar'.")


def cmd_desfazer(a):
    ia = validar_ia(a.ia)
    if sujo():
        raise Erro("Ha alteracoes nao salvas; salve-as antes de desfazer um commit.")
    exigir_trava(ia)
    alvo = out("log", "-1", "--format=%h %s", a.commit)
    r = git("revert", "--no-edit", a.commit, check=False)
    if r.returncode != 0:
        git("revert", "--abort", check=False)
        raise Erro(f"Nao foi possivel desfazer {alvo} sem conflito. Nada foi alterado.")
    corpo = f"{ia}: desfazer {alvo}\n\nOrigem-IA: {ia}\nReverte: {a.commit}\n"
    subprocess.run(["git", "-C", str(REPO), "commit", "--amend", "-q", "-F", "-"], input=corpo, text=True,
                   encoding="utf-8", check=True, capture_output=True)
    print("Desfeito (commit inverso, historico preservado):", out("log", "--oneline", "-1"))
    if not a.local:
        sincronizar_e_publicar(ia)
    soltar_trava(ia)


# ----------------------------------------------------------------------------- pesquisa
def arquivos_texto():
    for raiz, dirs, nomes in os.walk(REPO):
        dirs[:] = [d for d in dirs if d not in IGNORAR_DIRS and not (Path(raiz) == REPO and d == "PROJETOS")]
        for n in nomes:
            if n.endswith((".md", ".base", ".canvas", ".txt", ".csv")):
                yield Path(raiz, n)


def abrir_db() -> sqlite3.Connection:
    DB.parent.mkdir(parents=True, exist_ok=True)
    c = sqlite3.connect(DB)
    c.executescript("""
        CREATE TABLE IF NOT EXISTS arquivos(caminho TEXT PRIMARY KEY, mtime REAL, tamanho INTEGER);
        CREATE VIRTUAL TABLE IF NOT EXISTS notas USING fts5(
            caminho UNINDEXED, titulo, tags, corpo, tokenize='unicode61 remove_diacritics 2');
    """)
    return c


def extrair(p: Path) -> tuple[str, str, str]:
    txt = p.read_text(encoding="utf-8", errors="replace")
    tags = ""
    m = re.match(r"^---\n(.*?)\n---\n", txt, re.S)
    if m:
        tags = " ".join(l.strip() for l in m.group(1).splitlines())  # propriedades pesquisaveis
    h = re.search(r"^#\s+(.+)$", txt, re.M)
    return (h.group(1).strip() if h else p.stem), tags, txt


def indexar(completo=False, silencioso=False):
    c = abrir_db()
    if completo:
        c.execute("DELETE FROM arquivos")
        c.execute("DELETE FROM notas")
    vistos, novos = set(), 0
    conhecidos = {r[0]: (r[1], r[2]) for r in c.execute("SELECT caminho, mtime, tamanho FROM arquivos")}
    for p in arquivos_texto():
        rel = p.relative_to(REPO).as_posix()
        st = p.stat()
        vistos.add(rel)
        if conhecidos.get(rel) == (st.st_mtime, st.st_size):
            continue
        titulo, tags, corpo = extrair(p)
        c.execute("DELETE FROM notas WHERE caminho=?", (rel,))
        c.execute("INSERT INTO notas(caminho,titulo,tags,corpo) VALUES(?,?,?,?)", (rel, titulo, tags, corpo))
        c.execute("INSERT OR REPLACE INTO arquivos VALUES(?,?,?)", (rel, st.st_mtime, st.st_size))
        novos += 1
    removidos = set(conhecidos) - vistos
    for rel in removidos:
        c.execute("DELETE FROM notas WHERE caminho=?", (rel,))
        c.execute("DELETE FROM arquivos WHERE caminho=?", (rel,))
    c.commit()
    total = c.execute("SELECT count(*) FROM arquivos").fetchone()[0]
    c.close()
    if not silencioso:
        print(f"Indice: {total} arquivo(s); {novos} atualizado(s), {len(removidos)} removido(s). ({DB})")


def cmd_indexar(a):
    indexar(completo=a.completo)


def cmd_buscar(a):
    indexar(silencioso=True)
    termos = [t for t in re.findall(r"[\w\-\.]+", " ".join(a.termos)) if t]
    if not termos:
        raise Erro("Informe termos de busca.")
    consulta = " ".join('"%s"*' % t.replace('"', "") for t in termos)
    c = abrir_db()
    filtro, params = "", [consulta]
    if a.pasta:
        filtro, params = " AND caminho LIKE ?", [consulta, a.pasta.rstrip("/") + "/%"]
    rows = c.execute(
        "SELECT caminho, titulo, snippet(notas, 3, '[', ']', ' ... ', 14) FROM notas WHERE notas MATCH ?"
        + filtro + " ORDER BY bm25(notas, 0, 8.0, 3.0, 1.0) LIMIT ?", (*params, a.limite)).fetchall()
    if not rows:
        print("Nenhum resultado.")
    for cam, tit, sn in rows:
        print(f"- {cam}  ({tit})\n    {' '.join(sn.split())}")


# ----------------------------------------------------------------------------- aprendizado continuo
ETAPAS = ["lacuna", "fonte_oficial", "repositorios", "licencas", "extracao", "comparacao", "laboratorio", "teste",
          "revisao", "consolidado", "reavaliacao"]
PRIORIDADE = {"alta": 0, "media": 1, "média": 1, "baixa": 2}


def notas_md():
    for p in arquivos_texto():
        if p.suffix == ".md" and "/Documentos/" not in p.as_posix() and "10_INFRA/Modelos" not in p.as_posix():
            yield p


def cmd_lacunas(a):
    """Lacunas abertas (tipo: lacuna), por prioridade e etapa (04_APRENDIZADO/PROC_APRENDIZADO_CONTINUO.md)."""
    linhas = []
    for p in notas_md():
        fm = frontmatter(p.read_text(encoding="utf-8", errors="replace")[:3000])
        if fm.get("tipo") != "lacuna" or fm.get("etapa") in ("consolidado", "reavaliacao") and not a.todas:
            continue
        et = fm.get("etapa", "lacuna")
        n = ETAPAS.index(et) + 1 if et in ETAPAS else 0
        linhas.append((PRIORIDADE.get(fm.get("prioridade", "media"), 1), -n, fm.get("prioridade", "media"),
                       f"{n:>2}/11 {et}", fm.get("maturidade", "?"), fm.get("projeto", ""), p.relative_to(REPO).as_posix()))
    if not linhas:
        print("Nenhuma lacuna aberta.")
    for _, _, pr, et, mat, proj, cam in sorted(linhas):
        print(f"- [{pr}] etapa {et} | maturidade {mat} | projeto {proj}\n    {cam}")


def cmd_reavaliar(a):
    """Conhecimento a reavaliar: reavaliar_em vencido ou atualizado ha mais de --dias (padrao 365)."""
    hoje = dt.date.today()
    achados = []
    for p in notas_md():
        rel = p.relative_to(REPO).as_posix()
        if not rel.startswith(("03_MEMORIA/", "04_APRENDIZADO/")):
            continue
        fm = frontmatter(p.read_text(encoding="utf-8", errors="replace")[:3000])
        motivo = None
        try:
            if fm.get("reavaliar_em") and dt.date.fromisoformat(fm["reavaliar_em"][:10]) <= hoje:
                motivo = f"reavaliar_em {fm['reavaliar_em']} vencido"
        except ValueError:
            motivo = f"reavaliar_em invalido: {fm.get('reavaliar_em')!r}"
        if not motivo:
            ref = fm.get("atualizado") or fm.get("migrado_em")
            try:
                dias = (hoje - dt.date.fromisoformat(ref[:10])).days if ref else None
            except ValueError:
                dias = None
            if dias is not None and dias > a.dias:
                motivo = f"{dias} dias sem atualizacao"
        if motivo:
            achados.append(f"- {rel}  ({motivo}; maturidade {fm.get('maturidade', '?')})")
    print("\n".join(sorted(achados)) if achados else f"Nada a reavaliar (reavaliar_em vencido ou > {a.dias} dias).")
    print(f"({len(achados)} nota(s))")


# ----------------------------------------------------------------------------- verificacao
def cmd_verificar(_):
    nomes = {p.stem for p in REPO.rglob("*.md") if ".git" not in p.parts}
    nomes |= {p.name for p in REPO.rglob("*") if ".git" not in p.parts and p.is_file()}
    problemas = []
    for p in arquivos_texto():
        if p.suffix != ".md":
            continue
        rel = p.relative_to(REPO).as_posix()
        if "/Documentos/" in rel:  # copias literais de documentos de projeto
            continue
        txt = p.read_text(encoding="utf-8", errors="replace")
        if rel.split("/")[0] not in ("00_INICIO",) and not rel.startswith("10_INFRA/Modelos") and not txt.startswith("---\n") \
                and p.name not in ("AGENTS.md", "CLAUDE.md", "GEMINI.md", "README.md"):
            problemas.append(f"sem frontmatter: {rel}")
        sem_codigo = re.sub(r"```.*?```|`[^`\n]*`", "", txt, flags=re.S)
        for alvo in re.findall(r"\[\[([^\]|#^]+)", sem_codigo):
            alvo = alvo.strip()
            if "{{" in alvo:
                continue
            base = alvo.split("/")[-1]
            if base not in nomes and base + ".md" not in nomes and Path(base).stem not in nomes:
                problemas.append(f"link quebrado: {rel} -> [[{alvo}]]")
        for i, linha in enumerate(txt.splitlines(), 1):
            cat = categoria_segredo(linha)
            if cat:
                problemas.append(f"possivel segredo: {rel}:{i} - {cat}")
            if MOJIBAKE.search(re.sub(r"`[^`]*`", "", linha)):
                problemas.append(f"acentos corrompidos (codificacao): {rel}:{i}")
    print("\n".join(problemas) if problemas else "OK: nenhum problema encontrado.")
    print(f"({len(problemas)} problema(s))")
    if problemas:
        sys.exit(2)


# ----------------------------------------------------------------------------- CLI
def main(argv=None):
    ap = argparse.ArgumentParser(prog="celebro.py", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)

    sp.add_parser("instalar", help="ativa hooks e configuracao segura neste clone").set_defaults(f=cmd_instalar)
    sp.add_parser("status", help="situacao do repositorio, trava e GitHub").set_defaults(f=cmd_status)

    p = sp.add_parser("iniciar", help="trava a escrita e atualiza do GitHub")
    p.add_argument("--ia", required=True); p.add_argument("--tarefa", default="")
    p.set_defaults(f=cmd_iniciar)

    p = sp.add_parser("salvar", help="commit identificado + sincronizacao segura + push")
    p.add_argument("--ia", required=True); p.add_argument("-m", "--mensagem", required=True)
    p.add_argument("caminhos", nargs="*"); p.add_argument("--local", action="store_true")
    p.add_argument("--manter-trava", action="store_true")
    p.set_defaults(f=cmd_salvar)

    p = sp.add_parser("sincronizar", help="incorpora alteracoes do GitHub com seguranca (ff-only, sem trava, arvore limpa)")
    p.add_argument("--silencioso", action="store_true"); p.set_defaults(f=cmd_sincronizar)

    p = sp.add_parser("revisao", help="cria ramo revisao/<IA>/<nome> para pull request")
    p.add_argument("--ia", required=True); p.add_argument("--nome", required=True)
    p.set_defaults(f=cmd_revisao)

    p = sp.add_parser("aprovar", help="revisor incorpora um ramo de revisao na main")
    p.add_argument("--ia", required=True); p.add_argument("--ramo", required=True)
    p.set_defaults(f=cmd_aprovar)

    p = sp.add_parser("liberar", help="libera a trava de escrita")
    p.add_argument("--ia", required=True); p.add_argument("--forcar", action="store_true")
    p.set_defaults(f=cmd_liberar)

    p = sp.add_parser("buscar", help="pesquisa textual (SQLite FTS5, sem acentos)")
    p.add_argument("termos", nargs="+"); p.add_argument("--pasta"); p.add_argument("--limite", type=int, default=10)
    p.set_defaults(f=cmd_buscar)

    p = sp.add_parser("indexar", help="atualiza o indice de pesquisa")
    p.add_argument("--completo", action="store_true"); p.set_defaults(f=cmd_indexar)

    p = sp.add_parser("historico", help="versoes anteriores de um arquivo")
    p.add_argument("arquivo"); p.add_argument("-n", type=int, default=20); p.set_defaults(f=cmd_historico)

    p = sp.add_parser("recuperar", help="traz um arquivo de uma versao anterior")
    p.add_argument("--ia", required=True); p.add_argument("arquivo"); p.add_argument("--versao", required=True)
    p.set_defaults(f=cmd_recuperar)

    p = sp.add_parser("desfazer", help="desfaz um commit com commit inverso (git revert)")
    p.add_argument("--ia", required=True); p.add_argument("commit"); p.add_argument("--local", action="store_true")
    p.set_defaults(f=cmd_desfazer)

    p = sp.add_parser("lacunas", help="lacunas de conhecimento abertas, por prioridade e etapa")
    p.add_argument("--todas", action="store_true", help="inclui consolidadas"); p.set_defaults(f=cmd_lacunas)
    p = sp.add_parser("reavaliar", help="conhecimento com reavaliacao vencida ou desatualizado")
    p.add_argument("--dias", type=int, default=365); p.set_defaults(f=cmd_reavaliar)

    sp.add_parser("verificar", help="frontmatter, links quebrados e segredos").set_defaults(f=cmd_verificar)
    sp.add_parser("_pre-commit").set_defaults(f=cmd_hook_pre_commit)
    p = sp.add_parser("_commit-msg"); p.add_argument("arquivo"); p.set_defaults(f=cmd_hook_commit_msg)
    sp.add_parser("_pre-push").set_defaults(f=cmd_hook_pre_push)

    a = ap.parse_args(argv)
    try:
        a.f(a)
    except Erro as e:
        print(f"ERRO: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
