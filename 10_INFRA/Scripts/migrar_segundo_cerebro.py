#!/usr/bin/env python3
"""Migra (copia) notas do Segundo Cerebro antigo para o Celebro, por assunto.

- Nunca altera a origem. Nunca sobrescreve arquivo existente no Celebro.
- Reaproveita pastas existentes do Celebro (casamento de nomes sem acento/caixa).
- Acrescenta ao frontmatter: origem, migrado_em, maturidade (a_classificar se ausente), privado.
- Notas com dados sensiveis (IP, e-mail, CNPJ, telefone) ou de projetos/clientes ficam PRIVADAS:
  listadas em .git/info/exclude (nao vao para o GitHub; nomes tambem nao sao publicados).
- Manifesto com sha256 da origem em D:/celebro_infra/migracao/.

Uso: py migrar_segundo_cerebro.py --origem <cofre antigo> [--executar]
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import hashlib
import posixpath
import re
import unicodedata
from pathlib import Path

CELEBRO = Path(__file__).resolve().parents[2]
INFRA = CELEBRO.parent / "celebro_infra" / "migracao"
HOJE = dt.date.today().isoformat()
PROJ = "06_CRIACAO/Projetos_Ativos"

# prefixo antigo -> destino no Celebro (o resto do caminho antigo e preservado/casado)
MAPA = [
    ("02_WIKI/01_PESSOAL_PROFISSIONAL", f"{PROJ}/_Contexto/Pessoal_Profissional", True),
    ("02_WIKI/02_EMPRESAS", f"{PROJ}/_Contexto/Empresas", True),
    ("02_WIKI/03_CLIENTES", f"{PROJ}/_Contexto/Clientes", True),
    ("02_WIKI/04_FORNECEDORES", f"{PROJ}/_Contexto/Fornecedores", True),
    ("02_WIKI/05_ENGENHARIA/01_AUTOMACAO_INDUSTRIAL", "03_MEMORIA/06_AUTOMACAO", False),
    ("02_WIKI/05_ENGENHARIA/02_ELETRICIDADE", "03_MEMORIA/05_ELETRICA", False),
    ("02_WIKI/05_ENGENHARIA/03_ELETRONICA", "03_MEMORIA/03_ELETRONICA", False),
    ("02_WIKI/05_ENGENHARIA/04_PROGRAMACAO", "03_MEMORIA/02_PROGRAMACAO", False),
    ("02_WIKI/05_ENGENHARIA/05_INTELIGENCIA_ARTIFICIAL", "03_MEMORIA/14_IA", False),
    ("02_WIKI/06_AUTOMACAO/01_PLC", "03_MEMORIA/06_AUTOMACAO/CLP", False),
    ("02_WIKI/06_AUTOMACAO/02_IHM", "03_MEMORIA/06_AUTOMACAO/IHM", False),
    ("02_WIKI/06_AUTOMACAO/03_KINCO", "03_MEMORIA/06_AUTOMACAO/CLP/Kinco", False),
    ("02_WIKI/06_AUTOMACAO/04_MODBUS", "03_MEMORIA/08_COMUNICACAO/Modbus_RTU", False),
    ("02_WIKI/06_AUTOMACAO/05_INVERSORES", "03_MEMORIA/05_ELETRICA/Inversores", False),
    ("02_WIKI/06_AUTOMACAO/06_SOFT_STARTERS", "03_MEMORIA/05_ELETRICA/Soft_Starters", False),
    ("02_WIKI/06_AUTOMACAO/07_SENSORES", "03_MEMORIA/06_AUTOMACAO/Sensores", False),
    ("02_WIKI/07_ERROS_E_SOLUCOES", "08_METACOGNICAO/Erros", False),
    ("02_WIKI/08_PROCEDIMENTOS", "03_MEMORIA/18_PROCEDIMENTOS", False),
    ("02_WIKI/09_FONTES", "01_PERCEPCAO/Fontes_Oficiais", False),
    ("02_WIKI/10_EQUIPAMENTOS", "03_MEMORIA/19_AMBIENTE_REAL", False),  # sobrescrito por EQUIP abaixo
    ("02_WIKI/20_CENTRAL_TECNICA/00_NAVEGACAO", "00_INICIO/Central_Tecnica", False),
    ("02_WIKI/20_CENTRAL_TECNICA/01_REDES_COMPUTADORES_TI", "03_MEMORIA/09_REDES_TELECOM", False),
    ("02_WIKI/20_CENTRAL_TECNICA/02_TELECOM_ISP", "03_MEMORIA/09_REDES_TELECOM", False),
    ("02_WIKI/20_CENTRAL_TECNICA/03_REDES_INDUSTRIAIS_OT", "03_MEMORIA/06_AUTOMACAO/Redes_Industriais", False),
    ("02_WIKI/20_CENTRAL_TECNICA/04_PROTOCOLOS", "03_MEMORIA/08_COMUNICACAO", False),
    ("02_WIKI/20_CENTRAL_TECNICA/05_ENGENHARIA_ELETRICA_REDES_ENERGIA", "03_MEMORIA/05_ELETRICA", False),
    ("02_WIKI/20_CENTRAL_TECNICA/06_GERACAO", "03_MEMORIA/07_GERACAO", False),
    ("02_WIKI/20_CENTRAL_TECNICA/07_AUTOMACAO", "03_MEMORIA/06_AUTOMACAO", False),
    ("02_WIKI/20_CENTRAL_TECNICA/08_ACIONAMENTOS_MOTION", "03_MEMORIA/06_AUTOMACAO/Motion", False),
    ("02_WIKI/20_CENTRAL_TECNICA/09_SCADA_IHM_DCS", "03_MEMORIA/06_AUTOMACAO/SCADA", False),
    ("02_WIKI/20_CENTRAL_TECNICA/10_IOT_IIOT_TELEMETRIA_EDGE", "03_MEMORIA/19_IOT", False),
    ("02_WIKI/20_CENTRAL_TECNICA/11_MONITORAMENTO_OBSERVABILIDADE", "03_MEMORIA/12_COMPUTACAO/Observabilidade", False),
    ("02_WIKI/20_CENTRAL_TECNICA/12_INSTRUMENTACAO", "03_MEMORIA/06_AUTOMACAO/Instrumentacao", False),
    ("02_WIKI/20_CENTRAL_TECNICA/13_ELETRONICA_EMBARCADOS", "03_MEMORIA/04_EMBARCADOS", False),
    ("02_WIKI/20_CENTRAL_TECNICA/14_SO_INFRA", "03_MEMORIA/12_COMPUTACAO", False),
    ("02_WIKI/20_CENTRAL_TECNICA/15_VIRTUALIZACAO_CONTAINER_HOMELAB", "03_MEMORIA/12_COMPUTACAO/Virtualizacao", False),
    ("02_WIKI/20_CENTRAL_TECNICA/16_LINGUAGENS", "03_MEMORIA/02_PROGRAMACAO", False),
    ("02_WIKI/20_CENTRAL_TECNICA/17_ENGENHARIA_SOFTWARE", "03_MEMORIA/02_PROGRAMACAO", False),
    ("02_WIKI/20_CENTRAL_TECNICA/18_DADOS", "03_MEMORIA/13_DADOS", False),
    ("02_WIKI/20_CENTRAL_TECNICA/19_IA", "03_MEMORIA/14_IA", False),
    ("02_WIKI/20_CENTRAL_TECNICA/20_CIBERSEGURANCA_DEFENSIVA_TI_OT", "03_MEMORIA/15_CIBERSEGURANCA_DEFENSIVA", False),
    ("02_WIKI/20_CENTRAL_TECNICA/21_MECANICA_MANUTENCAO", "03_MEMORIA/10_MECANICA", False),
    ("02_WIKI/20_CENTRAL_TECNICA/22_SANEAMENTO", "03_MEMORIA/16_ENGENHARIA/Saneamento", False),
    ("02_WIKI/20_CENTRAL_TECNICA/23_PROCESSOS_AGRO", "03_MEMORIA/16_ENGENHARIA/Processos_Agro", False),
    ("02_WIKI/20_CENTRAL_TECNICA/24_ENGENHARIA_CAD_SIMULACAO", "03_MEMORIA/16_ENGENHARIA/Simulacao", False),
    ("02_WIKI/20_CENTRAL_TECNICA/25_NORMAS_DOCUMENTACAO", "03_MEMORIA/16_ENGENHARIA/Normas", False),
    ("02_WIKI/20_CENTRAL_TECNICA/26_GESTAO_NEGOCIOS", "03_MEMORIA/16_ENGENHARIA/Gestao_Projetos", False),
    ("02_WIKI/20_CENTRAL_TECNICA/27_CATALOGO_PROJETOS_GIT_BIBLIOTECAS", "10_INFRA/ACERVO/Repositorios_Git", False),
    ("02_WIKI/20_CENTRAL_TECNICA/28_LABORATORIOS_PROJETOS_REFERENCIA", "07_EXPERIMENTACAO/Laboratorio", False),
    ("02_WIKI/20_CENTRAL_TECNICA", "00_INICIO/Central_Tecnica", False),
    ("02_WIKI/index.md", "11_ARQUIVO/Historico/Segundo_Cerebro", False),
    ("02_WIKI/log.md", "11_ARQUIVO/Historico/Segundo_Cerebro", False),
    ("03_PROJETOS/BIBLIOTECA_KINCO", f"{PROJ}/BIBLIOTECA_KINCO", True),
    ("03_PROJETOS/EP_MONITOR", f"{PROJ}/EP_MONITOR", True),
    ("03_PROJETOS/SISTEMA_DE_RACAO", f"{PROJ}/SISTEMA_DE_RACAO", True),
    ("03_PROJETOS/SC40", f"{PROJ}/SC40", True),
    ("03_PROJETOS/00_ORCAMENTOS", f"{PROJ}/_Contexto/Orcamentos", True),
    ("05_MEMORIA/01_DECISOES", "05_RACIOCINIO/Decisoes", False),
    ("05_MEMORIA/03_HISTORICO", "11_ARQUIVO/Historico/Segundo_Cerebro", False),
    ("05_MEMORIA/04_IDEIAS", "06_CRIACAO/Ideias", False),
    ("05_MEMORIA/05_DIARIO", "11_ARQUIVO/Historico/Segundo_Cerebro/Diario", False),
    ("05_MEMORIA/06_LICOES_APRENDIDAS", "03_MEMORIA/17_EXPERIENCIAS", False),
]
# equipamentos: local canonico do modelo (MAPA_DA_MEMORIA)
EQUIP = {
    "Kinco MK043E-27DT.md": "03_MEMORIA/06_AUTOMACAO/IHM/Kinco/Modelos",
    "Kinco MK070E-33DT.md": "03_MEMORIA/06_AUTOMACAO/IHM/Kinco/Modelos",
    "Pextron URP 1439TU.md": "03_MEMORIA/05_ELETRICA/Reles_Protecao/Pextron/Modelos",
    "Pextron URP 6000-5.md": "03_MEMORIA/05_ELETRICA/Reles_Protecao/Pextron/Modelos",
    "Inversor Max500.md": "03_MEMORIA/05_ELETRICA/Inversores",
    "Soft Starter SSA360.md": "03_MEMORIA/05_ELETRICA/Soft_Starters",
    "Sensor de umidade multiparâmetro Modbus.md": "03_MEMORIA/06_AUTOMACAO/Sensores",
}
# notas de projeto especifico vao para a pasta do projeto (privadas)
POR_PROJETO = [
    (re.compile(r"EP[ _-]?MONITOR|1439TU|URP 6000|FAB-00|EP-D\d|-EP-|\bEP\b", re.I), f"{PROJ}/EP_MONITOR"),
    (re.compile(r"RACAO|RAÇÃO|peletiza", re.I), f"{PROJ}/SISTEMA_DE_RACAO"),
    (re.compile(r"RC Geradores|ProjetoGerador", re.I), f"{PROJ}/RC_GERADORES"),
]
# indices/hubs do sistema antigo substituidos pelo Celebro (Bases, Inicio, AGENTS)
IGNORAR_NOMES = {"ERROS_E_SOLUCOES.md", "PROCEDIMENTOS.md", "FONTES.md", "EQUIPAMENTOS.md", "EMPRESAS.md",
                 "CLIENTES.md", "FORNECEDORES.md", "REUNIOES.md", "IDEIAS.md", "MEMORIA.md", "ORCAMENTOS.md"}
# procedimentos do sistema antigo (superados por celebro.py) -> arquivo historico
OBSOLETOS = {"PROC - Consulta (QUERY).md", "PROC - Ingestão de fonte (INGEST).md", "PROC - Manutenção (LINT).md",
             "PROC - Backup e restauração.md"}

SENSIVEL = [
    re.compile(r"\b(?:10|127|192\.168|172\.(?:1[6-9]|2\d|3[01]))(?:\.\d{1,3}){2,3}\b"),
    re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+"),
    re.compile(r"\b\d{2}\.\d{3}\.\d{3}/\d{4}-\d{2}\b"),
    re.compile(r"\(?\b\d{2}\)?\s?9?\d{4}-\d{4}\b"),
    re.compile(r"(?i)\b(senha|password|token|api[_-]?key)\b\s*[:=]"),
]


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]", "", s.lower())


# niveis de agrupamento do sistema antigo que nao viram pasta (filhos casam no nivel de cima)
COLAPSAR_PREFIXOS = ("FABRICANTES_", "FAMILIA_", "PLATAFORMAS_", "GRUPOS_")
COLAPSAR = {"MODBUS", "MICROCONTROLADORES", "FUNDAMENTOS_SCADA", "CAN_CANOPEN"}
LINGUAGENS = {"ASSEMBLY", "BASH", "CSHARP", "C_CPP", "GO", "JAVA", "JAVASCRIPT_TYPESCRIPT", "PHP",
              "POWERSHELL", "PYTHON", "RUST", "SQL", "HTML_CSS"}
ALIAS = {  # nome antigo -> caminho relativo ao nivel atual ("" = colapsar, ".." permitido)
    "FABRICANTES_AUTOMACAO": "CLP", "PLC_IHM_PLATAFORMAS": "CLP", "LOGICA_PLC": "CLP",
    "IEC_61131_3": "CLP/IEC61131_3", "PID_CONTROLE": "PID",
    "CONTROLADORES_GRUPOS": "Controladoras", "AVR_GOVERNADOR": "AVR", "MICROGRID": "Microgrids",
    "HPE_ARUBA": "Aruba", "GIT_CICD": "Git", "FRONTEND_BACKEND": "Web",
    "NTP_PTP": "NTP", "AMQP_DDS_GRPC": "AMQP", "HTTP_REST_WEBSOCKET": "HTTP", "IEC_60870_5_104": "IEC104",
    "MODELOS_LLM": "LLM", "RAG_BUSCA": "RAG", "ENGENHARIA_PROMPT": "Prompts",
    "CONTROLE_DE_ACESSO": "Identidade", "LABORATORIO_AUTORIZADO_KALI_PARROT": "Kali_Lab_Autorizado",
    "DOCKER_CONTAINERS": "../Docker", "PROTECAO_ELETRICA": "Protecoes", "MEDICAO_TARIFACAO": "Medidores",
    "TCP_IP": "../09_REDES_TELECOM/TCP_IP",
}


def titulo(nome: str) -> str:
    return "_".join(w if len(w) <= 3 and w.isupper() and w.isalpha() and w not in ("DE", "DA", "DO", "E") else w.capitalize()
                    for w in nome.split("_"))


def casar(pasta: Path, nome: str) -> str:
    """Caminho relativo (pode ser '' para colapsar, 'A/B' ou '../X') equivalente na taxonomia do Celebro."""
    if nome in ALIAS:
        return ALIAS[nome]
    if nome in COLAPSAR or nome.startswith(COLAPSAR_PREFIXOS):
        return ""
    if nome in LINGUAGENS and (pasta / "Linguagens").is_dir():
        return "Linguagens/" + titulo(nome)
    n = norm(nome)
    existentes = [d.name for d in pasta.iterdir() if d.is_dir()] if pasta.is_dir() else []
    for d in existentes:
        if norm(d) == n:
            return d
    for d in sorted(existentes, key=len, reverse=True):
        nd = norm(d)
        if len(nd) >= 4 and (n.startswith(nd) or nd.startswith(n)):
            return d
    return titulo(nome)


def destino(rel: str) -> tuple[str | None, bool, str]:
    nome = rel.split("/")[-1]
    if nome in IGNORAR_NOMES:
        return None, False, "indice antigo substituido (Bases/Inicio)"
    if nome in OBSOLETOS:
        return "11_ARQUIVO/Obsoletos/Segundo_Cerebro/" + nome, False, "procedimento do sistema antigo"
    if nome in EQUIP:
        return f"{EQUIP[nome]}/{nome}", False, "equipamento: local canonico do modelo"
    for pre, dst, priv in sorted(MAPA, key=lambda x: -len(x[0])):
        if rel == pre or rel.startswith(pre + "/"):
            resto = rel[len(pre):].strip("/").split("/") if rel != pre else [nome]
            if not priv and not pre.startswith(("03_PROJETOS", "05_MEMORIA/03", "05_MEMORIA/05")):
                for rx, pdst in POR_PROJETO:
                    if rx.search(nome):
                        return f"{pdst}/{'Fontes' if pre.endswith('FONTES') else 'Notas'}/{nome}", True, "nota de projeto"
            atual = dst
            for p in resto[:-1]:
                rel_p = casar(CELEBRO / atual, p)
                if rel_p:
                    atual = posixpath.normpath(f"{atual}/{rel_p}")
            return f"{atual}/{resto[-1]}", priv, "mapa por assunto"
    return None, False, "fora do mapa"


def ajustar_frontmatter(txt: str, origem: str, privado: bool) -> str:
    extra = {"origem": f'"Segundo_Cerebro/{origem}"', "migrado_em": HOJE}
    if privado:
        extra["privado"] = "true"
    m = re.match(r"^---\n(.*?)\n---\n", txt, re.S)
    if m:
        fm = m.group(1)
        if not re.search(r"^maturidade:", fm, re.M):
            extra["maturidade"] = "a_classificar"
        novas = "\n".join(f"{k}: {v}" for k, v in extra.items() if not re.search(rf"^{k}:", fm, re.M))
        return f"---\n{fm}\n{novas}\n---\n" + txt[m.end():]
    extra["maturidade"] = "a_classificar"
    return "---\n" + "\n".join(f"{k}: {v}" for k, v in extra.items()) + "\n---\n\n" + txt


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--origem", required=True)
    ap.add_argument("--executar", action="store_true")
    a = ap.parse_args()
    orig = Path(a.origem)
    INFRA.mkdir(parents=True, exist_ok=True)
    linhas, privados, nomes_vistos = [], [], {}
    existentes = {p.name for p in CELEBRO.rglob("*.md") if ".git" not in p.parts}
    for base in ("02_WIKI", "03_PROJETOS", "05_MEMORIA"):
        for p in sorted((orig / base).rglob("*")):
            if not p.is_file() or p.name == ".gitkeep":
                continue
            rel = p.relative_to(orig).as_posix()
            dst, priv, motivo = destino(rel)
            dados = p.read_bytes()
            sha = hashlib.sha256(dados).hexdigest()
            acao = "ignorar" if dst is None else "copiar"
            if dst and p.suffix == ".md":
                txt = dados.decode("utf-8", errors="replace")
                if not priv and any(rx.search(txt) for rx in SENSIVEL):
                    priv, motivo = True, motivo + "; dado sensivel detectado (IP/e-mail/CNPJ/telefone)"
                if p.name in existentes or p.name in nomes_vistos:
                    acao, motivo = "conflito_nome", f"nome ja existe ({nomes_vistos.get(p.name, 'Celebro')})"
                nomes_vistos[p.name] = rel
            alvo = CELEBRO / dst if dst else None
            if acao == "copiar" and alvo.exists():
                acao, motivo = "ja_existe", "destino ja existe (nao sobrescrito)"
            if acao == "copiar" and a.executar:
                alvo.parent.mkdir(parents=True, exist_ok=True)
                if p.suffix == ".md":
                    alvo.write_text(ajustar_frontmatter(dados.decode("utf-8", errors="replace"), rel, priv),
                                    encoding="utf-8", newline="\n")
                else:
                    alvo.write_bytes(dados)
            if acao == "copiar" and priv:
                privados.append(dst)
            linhas.append([rel, dst or "", acao, "sim" if priv else "nao", motivo, sha])
    man = INFRA / f"manifesto_migracao_{HOJE}{'' if a.executar else '_simulacao'}.csv"
    with open(man, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["origem", "destino", "acao", "privado", "motivo", "sha256_origem"])
        w.writerows(linhas)
    if a.executar:
        exc = CELEBRO / ".git" / "info" / "exclude"
        atual = exc.read_text(encoding="utf-8") if exc.exists() else ""
        novos = [p for p in privados if p not in atual and not p.startswith(PROJ)]
        if novos:
            with open(exc, "a", encoding="utf-8") as f:
                f.write(f"\n# PRIVADO - migracao {HOJE} (local; nao publicar)\n" + "\n".join("/" + p for p in novos) + "\n")
    from collections import Counter
    c = Counter((l[2], l[3]) for l in linhas)
    print(f"Manifesto: {man}")
    for (acao, priv), n in sorted(c.items()):
        print(f"  {acao:14} privado={priv:3} {n}")


if __name__ == "__main__":
    main()
