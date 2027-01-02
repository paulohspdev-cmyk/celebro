"""Restauracao de TESTE em pasta isolada e comparacao de integridade. Nao toca D:\\celebro.
Uso: py restaurar_teste.py <pasta_do_backup> [destino]   (destino padrao: D:\\celebro_restore_teste\\<data>)"""
import hashlib, os, random, subprocess, sys, zipfile, datetime as dt
from pathlib import Path
def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
    return h.hexdigest()
B = Path(sys.argv[1]); D = Path(sys.argv[2]) if len(sys.argv) > 2 else Path(r"D:\celebro_restore_teste") / dt.datetime.now().strftime("%Y%m%d_%H%M%S")
D.mkdir(parents=True, exist_ok=False); res = []; falhas = 0
def ok(cond, msg):
    global falhas
    res.append(("OK   " if cond else "FALHA") + " " + msg); falhas += (not cond); print(res[-1], flush=True)
man = {}
for l in (B/"MANIFESTO.sha256").read_text(encoding="utf-8").splitlines():
    h, _, nome = l.partition("  "); man[nome] = h
ok(sha(B/"repo.bundle") == man["repo.bundle"], "repo.bundle confere com o manifesto")
g = lambda *a: subprocess.run(["git", *a], capture_output=True, text=True, encoding="utf-8")
r = g("clone", "-q", str(B/"repo.bundle"), str(D/"celebro")); ok(r.returncode == 0, "git clone a partir do bundle")
ok(g("-C", str(D/"celebro"), "fsck", "--full").returncode == 0, "git fsck --full do clone restaurado")
atual = g("-C", r"D:\celebro", "rev-parse", "HEAD").stdout.strip(); rest = g("-C", str(D/"celebro"), "rev-parse", "HEAD").stdout.strip()
ramos = g("-C", str(D/"celebro"), "branch", "-r").stdout.split()
ok(bool(rest), f"HEAD restaurado {rest[:12]} (HEAD atual do cofre: {atual[:12]}; ramos no bundle: {len(ramos)})")
for z in ("privado.zip", "infra.zip", "configs.zip"):
    with zipfile.ZipFile(B/z) as zf:
        zf.extractall(D/z.replace(".zip", ""))
        nomes = zf.namelist()
    bad = [n for n in nomes if sha(D/z.replace(".zip", "")/n) != man.get(f"{z}:{n}")]
    ok(not bad, f"{z}: {len(nomes)} arquivos extraidos, SHA-256 iguais ao manifesto (divergentes: {len(bad)})")
# privado restaurado x cofre atual (arquivos que ainda existem)
base = D/"privado"/"cofre"; dif = tot = depois = 0
t_backup = (B/"MANIFESTO.sha256").stat().st_mtime
for r_, d_, f_ in os.walk(base):
    for n in f_:
        p = Path(r_, n); orig = Path(r"D:\celebro") / p.relative_to(base)
        if orig.exists():
            if orig.stat().st_mtime > t_backup:
                depois += 1; continue  # alterado legitimamente depois do backup (ex.: workspace.json do Obsidian)
            tot += 1; dif += sha(p) != sha(orig)
ok(dif == 0, f"privado restaurado x cofre atual: {tot} arquivos comparados por SHA-256, {dif} diferentes ({depois} alterados depois do backup, nao comparados)")
# acervo espelho x acervo: contagem total + SHA-256 de amostra aleatoria
esp = Path("\\\\?\\" + str(B.parent/"acervo_espelho")); ac = Path("\\\\?\\" + r"D:\celebro_acervo")  # prefixo para caminhos > 260
lista = [Path(r_, n).relative_to(ac) for r_, d_, f_ in os.walk(ac) for n in f_]
falt = [p for p in lista if not (esp/p).exists()]
ok(not falt, f"acervo_espelho contem todos os {len(lista)} arquivos do acervo (faltando: {len(falt)})")
amostra = random.Random(42).sample(lista, min(3000, len(lista)))
dif = sum(sha(ac/p) != sha(esp/p) for p in amostra if (esp/p).exists())
ok(dif == 0, f"acervo_espelho: amostra de {len(amostra)} arquivos por SHA-256, {dif} diferentes")
(D/"RESULTADO_RESTAURACAO.txt").write_text("\n".join(res) + f"\nfalhas: {falhas}\nbackup: {B}\n", encoding="utf-8")
print(f"falhas: {falhas}  -> {D/'RESULTADO_RESTAURACAO.txt'}")
sys.exit(1 if falhas else 0)
