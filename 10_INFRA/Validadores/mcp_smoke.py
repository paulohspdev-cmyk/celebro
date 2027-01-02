"""Teste de fumaca do servidor MCP do Celebro via stdio (JSON-RPC)."""
import json, subprocess, sys
CMD = ["cmd", "/c", r"C:\Users\paulo\AppData\Local\segundo-cerebro-mcp\segundo-cerebro-mcp.cmd"]
p = subprocess.Popen(CMD, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding="utf-8")
def rpc(i, method, params):
    p.stdin.write(json.dumps({"jsonrpc": "2.0", "id": i, "method": method, "params": params}) + "\n"); p.stdin.flush()
    while True:
        line = p.stdout.readline()
        if not line: raise SystemExit("servidor fechou: " + p.stderr.read()[:500])
        m = json.loads(line)
        if m.get("id") == i: return m
r = rpc(1, "initialize", {"protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "teste", "version": "1"}})
print("init:", r["result"]["serverInfo"])
p.stdin.write(json.dumps({"jsonrpc": "2.0", "method": "notifications/initialized"}) + "\n"); p.stdin.flush()
r = rpc(2, "tools/call", {"name": "list_allowed_directories", "arguments": {}}); print("dirs:", r["result"]["content"][0]["text"])
r = rpc(3, "tools/call", {"name": "read_text_file", "arguments": {"path": r"D:\celebro\AGENTS.md", "head": 3}}); print("leitura:", r["result"]["content"][0]["text"][:120].replace("\n", " | "))
r = rpc(4, "tools/call", {"name": "write_file", "arguments": {"path": r"D:\celebro\10_INFRA\teste_mcp.md", "content": "x"}}); print("escrita em 10_INFRA (deve falhar):", json.dumps(r)[:200])
r = rpc(5, "tools/call", {"name": "read_text_file", "arguments": {"path": r"D:\Celebro todo desorganizado cobiar so os relevantes para o celebro\Segundo_Cerebro\AGENTS.md", "head": 1}}); print("fora do escopo (deve falhar):", json.dumps(r)[:200])
p.kill()
