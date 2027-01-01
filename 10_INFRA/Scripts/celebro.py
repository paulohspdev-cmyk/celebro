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

Leitura: status | buscar <termos> | indexar | historico <arquivo> | verificar
Recuperacao: recuperar --ia X <arquivo> --versao <commit> | desfazer --ia X <commit>
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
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
MSG_RE = re.compile(r"^(%s)[A-Z0-9_]*: .+" % "|".join(IAS))
IGNORAR_DIRS = {".git", ".obsidian", ".trash", "node_modules"}
SEGREDOS = [
    re.compile(r"(?i)\b(senha|password|passwd|pwd|token|api[_-]?key|secret|client[_-]?secret)\b\s*[:=]\s*['\"]?[^\s'\"]{6,}"),
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    re.compile(r"\bghp_[A-Za-z0-9]{30,}\b|\bgithub_pat_[A-Za-z0-9_]{40,}\b"),
    re.compile(r"\bsk-(ant-)?[A-Za-z0-9_-]{20,}\b"),
    re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    re.compile(r"\bxox[abp]-[A-Za-z0-9-]{10,}\b"),
]

MOJIBAKE = re.compile(r"[a-zA-Z](§§|×)[a-zA-Z]|Ã[£§©¡³ª­]|Ã\x83|â€")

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
    ia = ia.upper()
    if not any(ia == x or ia.startswith(x + "_") for x in IAS):
        raise Erro(f"IA desconhecida: {ia}. Use uma de: {', '.join(IAS)} (pode ter sufixo, ex. CLAUDE_MAESTRO)")
    return ia


# ----------------------------------------------------------------------------- trava
def ler_trava() -> dict | None:
    if not LOCK.exists():
        return None
    try:
        return json.loads(LOCK.read_text(encoding="utf-8"))
    except Exception:
        return {"ia": "?", "inicio": "?"}


def trava_vencida(t: dict) -> bool:
    try:
        ini = dt.datetime.fromisoformat(t["inicio"])
    except Exception:
        return True
    return dt.datetime.now() - ini > dt.timedelta(hours=LOCK_VALIDADE_H)


def pegar_trava(ia: str, tarefa: str = ""):
    LOCK.parent.mkdir(parents=True, exist_ok=True)
    t = ler_trava()
    if t and t.get("ia") != ia and not trava_vencida(t):
        raise Erro(f"Escrita travada por {t.get('ia')} desde {t.get('inicio')} ({t.get('tarefa', '')}). "
                   f"Aguarde ou peca a {t.get('ia')} para rodar 'liberar'. Trava vence em {LOCK_VALIDADE_H} h.")
    if t and t.get("ia") != ia:
        print(f"[aviso] trava vencida de {t.get('ia')} ({t.get('inicio')}) assumida por {ia}.")
    LOCK.write_text(json.dumps({"ia": ia, "inicio": dt.datetime.now().isoformat(timespec="seconds"),
                                "host": socket.gethostname(), "pid": os.getpid(), "tarefa": tarefa},
                               ensure_ascii=False), encoding="utf-8")


def soltar_trava(ia: str, forcar=False):
    t = ler_trava()
    if not t:
        return
    if t.get("ia") != ia and not forcar:
        raise Erro(f"A trava pertence a {t.get('ia')}; use --forcar somente com autorizacao de Paulo.")
    LOCK.unlink(missing_ok=True)


def exigir_trava(ia: str):
    t = ler_trava()
    if not t or t.get("ia") != ia or trava_vencida(t):
        pegar_trava(ia)


# ----------------------------------------------------------------------------- seguranca
def verificar_segredos_staged() -> list[str]:
    diff = git("diff", "--cached", "-U0", "--no-color").stdout
    achados, arq = [], "?"
    for linha in diff.splitlines():
        if linha.startswith("+++ "):
            arq = linha[6:] if linha.startswith("+++ b/") else linha[4:]
        elif linha.startswith("+") and not linha.startswith("+++"):
            for rx in SEGREDOS:
                if rx.search(linha):
                    achados.append(f"{arq}: {linha[1:80].strip()}")
                    break
    return achados


def cmd_hook_pre_commit(_):
    achados = verificar_segredos_staged()
    if achados:
        print("BLOQUEADO: possivel segredo/credencial no commit. Remova antes de versionar:", file=sys.stderr)
        for a in achados[:20]:
            print("  - " + a, file=sys.stderr)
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
                git("rebase", "--abort", check=False)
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
        msg = a.mensagem if MSG_RE.match(a.mensagem) else f"{ia}: {a.mensagem}"
        corpo = f"{msg}\n\nOrigem-IA: {ia}\nMaquina: {socket.gethostname()}\n"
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


def analisar_revisao(ramo: str) -> tuple[str, set[str]]:
    """Proponente = origem do primeiro commit do ramo. Revisores validos = quem commitou (com a propria
    origem) um parecer 'aprovado' em Revisoes_Cruzadas, com revisor diferente do proponente."""
    raiz = lambda x: x.split("_")[0]
    commits = out("log", "--reverse", "--format=%H %s", f"origin/{MAIN}..origin/{ramo}").splitlines()
    if not commits:
        raise Erro(f"O ramo {ramo} nao tem commits novos em relacao a {MAIN}.")
    proponente = commits[0].split(" ", 1)[1].split(":")[0]
    revisores = set()
    for linha in commits:
        h, assunto = linha.split(" ", 1)
        origem = assunto.split(":")[0]
        if raiz(origem) == raiz(proponente):
            continue
        arquivos = out("diff-tree", "--no-commit-id", "--name-only", "-r", h).splitlines()
        for f in arquivos:
            if not f.startswith(REVISOES):
                continue
            txt = git("show", f"origin/{ramo}:{f}", check=False).stdout
            rev = re.search(r"^revisor:\s*(\S+)", txt, re.M)
            par = re.search(r"^parecer:\s*(.+)$", txt, re.M)
            if rev and par and par.group(1).strip().lower().startswith("aprovado") \
                    and raiz(rev.group(1).upper()) == raiz(origem) and raiz(origem) != raiz(proponente):
                revisores.add(origem)
    return proponente, revisores


def cmd_aprovar(a):
    ia = validar_ia(a.ia)
    if sujo():
        raise Erro("Ha alteracoes nao salvas; salve-as antes de aprovar.")
    fetch()
    proponente, revisores = analisar_revisao(a.ramo)
    raiz = lambda x: x.split("_")[0]
    if not a.autoaprovar:
        if not revisores:
            raise Erro(f"O ramo {a.ramo} nao tem parecer 'aprovado' em {REVISOES} feito e commitado por "
                       f"uma IA diferente de {proponente}. Revisao cruzada obrigatoria.")
    pegar_trava(ia, f"aprovar {a.ramo}")
    try:
        git("switch", MAIN)
        git("merge", "--ff-only", f"origin/{MAIN}")
        quem = ", ".join(sorted(revisores)) or "PAULO (autoaprovacao)"
        m = git("merge", "--no-ff", f"origin/{a.ramo}", "-m",
                f"{ia}: incorporar {a.ramo}\n\nProposto-por: {proponente}\nAprovado-por: {quem}\nExecutado-por: {ia}\n",
                check=False)
        if m.returncode != 0:
            git("merge", "--abort", check=False)
            raise Erro(f"O ramo {a.ramo} conflita com a main. Nada foi alterado. Resolva pelo pull request:\n  {url_pr(a.ramo)}")
        git("push", "origin", MAIN)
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
        dirs[:] = [d for d in dirs if d not in IGNORAR_DIRS]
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
            if any(rx.search(linha) for rx in SEGREDOS):
                problemas.append(f"possivel segredo: {rel}:{i}")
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

    p = sp.add_parser("revisao", help="cria ramo revisao/<IA>/<nome> para pull request")
    p.add_argument("--ia", required=True); p.add_argument("--nome", required=True)
    p.set_defaults(f=cmd_revisao)

    p = sp.add_parser("aprovar", help="revisor incorpora um ramo de revisao na main")
    p.add_argument("--ia", required=True); p.add_argument("--ramo", required=True)
    p.add_argument("--autoaprovar", action="store_true", help="somente Paulo")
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

    sp.add_parser("verificar", help="frontmatter, links quebrados e segredos").set_defaults(f=cmd_verificar)
    sp.add_parser("_pre-commit").set_defaults(f=cmd_hook_pre_commit)
    p = sp.add_parser("_commit-msg"); p.add_argument("arquivo"); p.set_defaults(f=cmd_hook_commit_msg)

    a = ap.parse_args(argv)
    try:
        a.f(a)
    except Erro as e:
        print(f"ERRO: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
