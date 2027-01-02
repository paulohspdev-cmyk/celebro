import json, subprocess
p = subprocess.Popen(["cmd","/c",r"C:\Users\paulo\AppData\Local\segundo-cerebro-mcp\segundo-cerebro-web.cmd"], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding="utf-8")
def rpc(i, m, pr):
    p.stdin.write(json.dumps({"jsonrpc":"2.0","id":i,"method":m,"params":pr})+"\n"); p.stdin.flush()
    while True:
        l = p.stdout.readline()
        if not l: raise SystemExit("fechou: "+p.stderr.read()[:800])
        d = json.loads(l)
        if d.get("id")==i: return d
print(rpc(1,"initialize",{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"t","version":"1"}})["result"]["serverInfo"])
p.stdin.write(json.dumps({"jsonrpc":"2.0","method":"notifications/initialized"})+"\n"); p.stdin.flush()
for i,(t,a) in enumerate([("pesquisar_notas",{"termos":"holding registers"}),("ler_nota",{"nota":"ESTADO_ATUAL"}),("consultar_pendencias",{}),("listar_projetos_disponiveis",{})],3):
    r=rpc(i,"tools/call",{"name":t,"arguments":a}); print(t,"->",json.dumps(r,ensure_ascii=False)[:260])
p.kill()
