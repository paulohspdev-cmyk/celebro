"""Backup integral do Celebro no disco D (Paulo aceitou o risco do mesmo disco fisico, 2027-01-02).

Gera D:\\celebro_backups\\AAAAMMDD_HHMMSS\\ com:
  repo.bundle          historico Git completo (todos os ramos e tags) - git bundle create --all
  privado.zip          conteudo NAO versionado do cofre (projetos privados, notas locais, .git/info/exclude, config Obsidian local)
  infra.zip            D:\\celebro_infra (sem backups nem sandbox de teste)
  configs.zip          instrucoes globais das IAs, configs MCP e servidor MCP (sem node_modules nem segredos)
  MANIFESTO.sha256     SHA-256 de cada arquivo colocado no backup (e de cada arquivo dentro dos zips)
e atualiza D:\\celebro_backups\\acervo_espelho (copia aditiva do D:\\celebro_acervo, robocopy sem /PURGE:
um arquivo apagado na origem NAO e apagado no espelho).
Retencao: mantem os 14 backups datados mais recentes. Nunca apaga o espelho do acervo.
"""
import datetime as dt, hashlib, os, subprocess, sys, zipfile, shutil
from pathlib import Path
REPO = Path(r"D:\celebro"); INFRA = Path(r"D:\celebro_infra"); ACERVO = Path(r"D:\celebro_acervo")
DEST = Path(r"D:\celebro_backups"); HOME = Path.home()
RETER = 14
CONFIGS = [HOME/".claude/SEGUNDO_CEREBRO.md", HOME/".claude/CLAUDE.md", HOME/".claude/RTK.md", HOME/".codex/AGENTS.md",
           HOME/".codex/config.toml", HOME/".gemini/GEMINI.md", HOME/".gemini/config/mcp_config.json",
           HOME/".gemini/antigravity-cli/settings.json", HOME/".grok/rules/segundo-cerebro.md", HOME/".grok/config.toml",
           HOME/".cursor/mcp.json"]
MCP = HOME/"AppData/Local/segundo-cerebro-mcp"
MCP_ARQS = ["segundo-cerebro-mcp.cmd", "segundo-cerebro-web.cmd", "segundo-cerebro-web.mjs", "iniciar_tunel.ps1",
            "guardar_chave_tunel.ps1", "package.json", "package-lock.json"]  # 'segredo' e 'tunnel' ficam de fora de proposito
def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
    return h.hexdigest()
def git(*a, **k):
    return subprocess.run(["git", "-c", "core.quotepath=off", "-C", str(REPO), *a], capture_output=True, text=True,
                          encoding="utf-8", check=True, **k).stdout
def zipar(zpath, itens, manifesto, prefixo):
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED, allowZip64=True) as z:
        for origem, nome in itens:
            z.write(origem, nome); manifesto.append(f"{sha(origem)}  {prefixo}:{nome}")
def main():
    ts = dt.datetime.now().strftime("%Y%m%d_%H%M%S"); B = DEST / ts; B.mkdir(parents=True)
    man = []; log = lambda m: print(f"[{dt.datetime.now():%H:%M:%S}] {m}", flush=True)
    # 1. historico git
    git("bundle", "create", str(B/"repo.bundle"), "--all"); git("bundle", "verify", str(B/"repo.bundle"))
    man.append(f"{sha(B/'repo.bundle')}  repo.bundle"); log("repo.bundle ok (" + git("rev-parse", "HEAD").strip()[:12] + ")")
    # 2. privado: tudo que existe no disco e o Git nao versiona (ignorados + nao rastreados), mais exclude local
    nv = [l for l in git("ls-files", "--others", "-z").split("\0") if l]           # inclui ignorados
    itens = [(REPO/l, "cofre/" + l) for l in nv if (REPO/l).is_file() and not l.startswith("PROJETOS/")]
    itens.append((REPO/".git/info/exclude", "git_info_exclude"))
    zipar(B/"privado.zip", itens, man, "privado.zip"); log(f"privado.zip ok ({len(itens)} arquivos)")
    # 3. infra
    itens = []
    for r, d, f in os.walk(INFRA):
        d[:] = [x for x in d if x not in ("sandbox", "__pycache__")]
        for n in f:
            p = Path(r, n); itens.append((p, "celebro_infra/" + p.relative_to(INFRA).as_posix()))
    zipar(B/"infra.zip", itens, man, "infra.zip"); log(f"infra.zip ok ({len(itens)} arquivos)")
    # 4. configs das IAs e MCP (sem segredos)
    itens = [(p, "home/" + p.relative_to(HOME).as_posix()) for p in CONFIGS if p.exists()]
    itens += [(MCP/n, "segundo-cerebro-mcp/" + n) for n in MCP_ARQS if (MCP/n).exists()]
    zipar(B/"configs.zip", itens, man, "configs.zip"); log(f"configs.zip ok ({len(itens)} arquivos)")
    # 5. acervo: espelho aditivo
    esp = DEST / "acervo_espelho"
    r = subprocess.run(["robocopy", str(ACERVO), str(esp), "/E", "/COPY:DAT", "/DCOPY:DAT", "/R:1", "/W:1", "/MT:16",
                        "/NFL", "/NDL", "/NP", f"/LOG:{B/'robocopy_acervo.log'}"], capture_output=True)
    if r.returncode >= 8: raise SystemExit(f"robocopy do acervo falhou (codigo {r.returncode}); veja {B/'robocopy_acervo.log'}")
    log(f"acervo_espelho atualizado (robocopy codigo {r.returncode}: <8 = sucesso)")
    # 6. pasta PROJETOS (local, fora do Git): espelho aditivo sem pastas regeneraveis
    r = subprocess.run(["robocopy", str(REPO/"PROJETOS"), str(DEST/"projetos_espelho"), "/E", "/COPY:DAT", "/DCOPY:DAT",
                        "/R:1", "/W:1", "/MT:16", "/NFL", "/NDL", "/NP", "/XD", "node_modules", ".venv", "venv",
                        "__pycache__", "dist", "build", f"/LOG:{B/'robocopy_projetos.log'}"], capture_output=True)
    if r.returncode >= 8: raise SystemExit(f"robocopy de PROJETOS falhou (codigo {r.returncode})")
    log(f"projetos_espelho atualizado (robocopy codigo {r.returncode})")
    (B/"MANIFESTO.sha256").write_text("\n".join(man) + "\n", encoding="utf-8")
    (B/"LEIA-ME.txt").write_text(__doc__ + f"\nGerado em {dt.datetime.now():%Y-%m-%d %H:%M:%S} (horario local).\n"
                                 "Restaurar: py D:\\celebro_infra\\backup\\restaurar_teste.py <esta pasta> [destino]\n", encoding="utf-8")
    # 6. retencao
    datados = sorted(p for p in DEST.iterdir() if p.is_dir() and p.name[:8].isdigit())
    for velho in datados[:-RETER]:
        shutil.rmtree(velho); log(f"retencao: removido {velho.name}")
    log(f"BACKUP OK: {B}")
if __name__ == "__main__":
    main()
