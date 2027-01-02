"""Verifica por SHA-256 cada arquivo copiado pelo copiar_acervo.ps1 (origem x destino), com os mesmos filtros."""
import hashlib, os, fnmatch, csv, sys, time
from concurrent.futures import ThreadPoolExecutor
O = r"D:\Celebro todo desorganizado cobiar so os relevantes para o celebro"
A = r"D:\celebro_acervo"
V = r"D:\celebro\06_CRIACAO\Projetos_Ativos"
OUT = r"D:\celebro_infra\migracao\sha256"
DOCS = ['*.md', '*.pdf', '*.docx', '*.xlsx', '*.csv', '*.html', '*.txt']
XD_DOCS = ['*backup*', 'node_modules', '.git', 'logs', 'backups_dev', 'backup_v2_completo']
PARES = [
 ("acervo_tecnico", O+r"\EP_ACERVO_TECNICO", A+r"\Codigo_Referencia\EP_ACERVO_TECNICO", None, ["_tmp_git@root"], False),
 ("ep_monitor_plc", O+r"\plc", A+r"\Projetos\EP_MONITOR\plc", None, [], False),
 ("ep_monitor_plc_trabalho", O+r"\plc_TRABALHO_20261221", A+r"\Projetos\EP_MONITOR\plc_TRABALHO_20261221", None, [], False),
 ("ep_monitor_sem_g", O+r"\EP_SEM_G_TRABALHO_20261222", A+r"\Projetos\EP_MONITOR\EP_SEM_G_TRABALHO_20261222", None, [], False),
 ("racao", O+r"\racao", A+r"\Projetos\SISTEMA_DE_RACAO\racao", None, [], False),
 ("racao_r04b_rev3", O+r"\EP_RACAO_R04B_rev3_IHM800x480", A+r"\Projetos\SISTEMA_DE_RACAO\EP_RACAO_R04B_rev3_IHM800x480", None, [], False),
 ("racao_avulsos", O, A+r"\Projetos\SISTEMA_DE_RACAO\avulsos", ['EP_RACAO_*', 'Kit_Racao.zip'], [], True),
 ("ia_bridge", O+r"\EP_IA_BRIDGE_V3_DEV", A+r"\Projetos\EP_IA_BRIDGE\EP_IA_BRIDGE_V3_DEV", None, [], False),
 ("executor_testes", O+r"\EP_EXECUTOR_TESTES", A+r"\Projetos\EP_IA_BRIDGE\EP_EXECUTOR_TESTES", None, [], False),
 ("rc_geradores", O+r"\Segundo_Cerebro_Repositorios\ProjetoGerador", A+r"\Projetos\RC_GERADORES\ProjetoGerador", None, [], False),
 ("screenshots", O+r"\Screenshots", A+r"\Diversos\Screenshots", None, [], False),
 ("imagens_avulsas", O, A+r"\Diversos\Imagens_avulsas", ['*.png'], [], True),
 ("docs_ep_monitor", A+r"\Projetos\EP_MONITOR", V+r"\EP_MONITOR\Documentos", DOCS, XD_DOCS, False),
 ("docs_racao", A+r"\Projetos\SISTEMA_DE_RACAO", V+r"\SISTEMA_DE_RACAO\Documentos", DOCS, XD_DOCS, False),
 ("docs_ia_bridge", A+r"\Projetos\EP_IA_BRIDGE", V+r"\EP_IA_BRIDGE\Documentos", DOCS, XD_DOCS, False),
 ("docs_rc_geradores", A+r"\Projetos\RC_GERADORES", V+r"\RC_GERADORES\Documentos", DOCS, XD_DOCS, False),
]
def casa(nome, pads): return any(fnmatch.fnmatch(nome.lower(), p.lower()) for p in pads)
def listar(src, filtros, xd, nivel1):
    for raiz, dirs, nomes in os.walk(src):
        if nivel1:
            dirs[:] = []
        else:
            dirs[:] = [d for d in dirs if not casa(d, [x for x in xd if not x.endswith("@root")])
                       and not (raiz == src and d + "@root" in xd)]
        for n in nomes:
            if filtros is None or casa(n, filtros):
                yield os.path.relpath(os.path.join(raiz, n), src)
def sha(p):
    h = hashlib.sha256()
    try:
        with open(p, "rb") as f:
            for b in iter(lambda: f.read(1 << 20), b""):
                h.update(b)
        return h.hexdigest()
    except FileNotFoundError:
        return None
    except OSError as e:
        return "ERRO:" + str(e)[:60]
resumo = []
t0 = time.time()
sel = sys.argv[1:] or [p[0] for p in PARES]
for nome, src, dst, filtros, xd, nivel1 in PARES:
    if nome not in sel: continue
    rels = list(listar(src, filtros, xd, nivel1))
    def comparar(rel):
        a = sha(os.path.join("\\\\?\\" + src, rel)); b = sha(os.path.join("\\\\?\\" + dst, rel))
        return rel, a, b
    ok = dif = falta = erro = 0
    with ThreadPoolExecutor(16) as ex, open(os.path.join(OUT, nome + ".csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["arquivo", "sha256_origem", "sha256_destino", "situacao"])
        for rel, a, b in ex.map(comparar, rels, chunksize=64):
            if a is None or (a or "").startswith("ERRO"): s = "erro_origem"; erro += 1
            elif b is None: s = "faltando_no_destino"; falta += 1
            elif a == b: s = "ok"; ok += 1
            else: s = "diferente"; dif += 1
            w.writerow([rel, a, b, s])
    linha = f"{nome:26} arquivos={len(rels):7} ok={ok:7} diferentes={dif} faltando={falta} erro_origem={erro}"
    print(linha, flush=True); resumo.append(linha)
resumo.append(f"tempo: {time.time()-t0:.0f} s; gerado em {time.strftime('%Y-%m-%d %H:%M:%S')} (horario local)")
open(os.path.join(OUT, "RESUMO.txt"), "w", encoding="utf-8").write("\n".join(resumo) + "\n")
print(resumo[-1])
