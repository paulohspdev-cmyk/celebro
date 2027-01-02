#!/bin/bash
# Testes de seguranca do celebro.py em ambiente isolado (remoto bare local, nao toca o GitHub).
T=/d/celebro_infra/testes
S=$T/sandbox
rm -rf "$S"; mkdir -p "$S"; cd "$S" || exit 1
git clone -q --bare /d/celebro remoto.git && git -C remoto.git symbolic-ref HEAD refs/heads/main
# usa a versao de trabalho dos scripts (ainda nao commitada no repositorio real)
git clone -q -b main remoto.git prep && cp /d/celebro/10_INFRA/Scripts/celebro.py prep/10_INFRA/Scripts/ && \
  cp /d/celebro/10_INFRA/Scripts/hooks/* prep/10_INFRA/Scripts/hooks/ && \
  (cd prep && git add -A && git -c user.name=t -c user.email=t@l commit -qm "CLAUDE: scripts em teste" && git push -q origin main)
for c in A B C; do
  git clone -q remoto.git $c
  (cd $c; git config user.name "Teste $c"; git config user.email teste@local
   CELEBRO_INFRA=$S/infra_$c python 10_INFRA/Scripts/celebro.py instalar >/dev/null)
done
# A e C na "mesma maquina" (trava compartilhada); B em "outra maquina"
A() { CELEBRO_INFRA=$S/infra_A python $S/A/10_INFRA/Scripts/celebro.py "$@" 2>&1; }
B() { CELEBRO_INFRA=$S/infra_B python $S/B/10_INFRA/Scripts/celebro.py "$@" 2>&1; }
C() { CELEBRO_INFRA=$S/infra_A python $S/C/10_INFRA/Scripts/celebro.py "$@" 2>&1; }
N=09_INTEGRACAO_IA/Testes/Teste_Conflito.md
mkdir -p A/09_INTEGRACAO_IA/Testes
res() { if [ "$1" = 0 ]; then echo ">>> RESULTADO: APROVADO - $2"; else echo ">>> RESULTADO: REPROVADO - $2"; FALHAS=$((FALHAS+1)); fi; }
FALHAS=0

echo "=== Testes de seguranca do celebro.py - $(date '+%F %T') ==="

echo; echo "--- T1a hook commit-msg: commit sem origem deve ser bloqueado"
(cd A; echo x > 01_PERCEPCAO/Entrada/t1.md; git add -A; git commit -qm "mensagem sem origem" 2>&1); r=$?
(cd A; git reset -q; rm -f 01_PERCEPCAO/Entrada/t1.md)
[ $r -ne 0 ]; res $? "commit sem origem bloqueado (exit=$r)"

echo; echo "--- T1b hook pre-commit: segredo deve ser bloqueado"
(cd A; printf 'api''_key = "ABCD1234efgh5678"\n' > 01_PERCEPCAO/Entrada/t1.md; git add -A; git commit -qm "CLAUDE: teste" 2>&1); r=$?
(cd A; git reset -q; rm -f 01_PERCEPCAO/Entrada/t1.md)
[ $r -ne 0 ]; res $? "segredo bloqueado (exit=$r)"

echo; echo "--- T2 trava: com CLAUDE escrevendo, CODEX na mesma maquina e recusado"
A iniciar --ia CLAUDE --tarefa teste-trava
C iniciar --ia CODEX --tarefa tentativa; r=$?
[ $r -ne 0 ]; res $? "escrita simultanea na mesma maquina recusada"

echo; echo "--- T3 preparacao: nota base publicada por CLAUDE"
printf -- "---\ntipo: conhecimento\nstatus: ativo\n---\n# Teste de conflito\nlinha1: valor original\nlinha2: outra\n" > A/$N
A salvar --ia CLAUDE -m "base do teste de conflito"
B iniciar --ia CODEX --tarefa conflito

echo; echo "--- T3 conflito: CODEX (outra maquina) e CLAUDE alteram a MESMA linha ao mesmo tempo"
sed -i 's/valor original/valor escrito pelo CODEX/' B/$N          # CODEX edita, ainda sem salvar
A iniciar --ia CLAUDE >/dev/null
sed -i 's/valor original/valor escrito pelo CLAUDE/' A/$N
A salvar --ia CLAUDE -m "CLAUDE altera linha1"                   # CLAUDE publica primeiro
B salvar --ia CODEX -m "CODEX altera linha1"                     # CODEX tenta publicar
RC=$(git -C remoto.git for-each-ref --format='%(refname:short)' refs/heads/conflito/ | head -1)
echo "Ramo de conflito no remoto: $RC"
echo "main no remoto    : $(git -C remoto.git show main:$N | grep linha1)"
echo "ramo de conflito  : $(git -C remoto.git show $RC:$N | grep linha1)"
git -C remoto.git show main:$N | grep -q CLAUDE && git -C remoto.git show $RC:$N | grep -q CODEX
res $? "conflito detectado, nada sobrescrito, as duas versoes preservadas"

echo; echo "--- T3b com conflito pendente, CODEX nao consegue iniciar nova escrita"
B iniciar --ia CODEX; r=$?
[ $r -ne 0 ]; res $? "iniciar bloqueado ate resolver o conflito"

echo; echo "--- T4 edicoes simultaneas em arquivos diferentes integram sozinhas"
A iniciar --ia CLAUDE >/dev/null
echo "nota do CLAUDE" > A/09_INTEGRACAO_IA/Testes/t4_claude.md
A salvar --ia CLAUDE -m "t4 claude" --manter-trava >/dev/null
A liberar --ia CLAUDE >/dev/null
C iniciar --ia CODEX >/dev/null
mkdir -p C/09_INTEGRACAO_IA/Testes; echo "nota do CODEX" > C/09_INTEGRACAO_IA/Testes/t4_codex.md
# CLAUDE publica outra alteracao antes de C salvar (C fica atrasado)
(cd A; git pull -q --ff-only); echo "linha extra" >> A/09_INTEGRACAO_IA/Testes/t4_claude.md
CELEBRO_INFRA=$S/infra_Aoutra python A/10_INFRA/Scripts/celebro.py salvar --ia CLAUDE -m "t4 claude 2" >/dev/null 2>&1
C salvar --ia CODEX -m "t4 codex"
git -C remoto.git show main:09_INTEGRACAO_IA/Testes/t4_codex.md >/dev/null 2>&1 && \
git -C remoto.git show main:09_INTEGRACAO_IA/Testes/t4_claude.md | grep -q "linha extra"
res $? "as duas alteracoes estao na main remota"

echo; echo "--- T5 recuperacao: desfazer um commit e restaurar versao anterior"
(cd A; git pull -q --ff-only)
ALVO=$(git -C A log --format=%h -1 --grep="CLAUDE altera linha1")
A desfazer --ia CLAUDE $ALVO
echo "apos desfazer: $(grep linha1 A/$N)"
grep -q "valor original" A/$N; r1=$?
A recuperar --ia CLAUDE $N --versao $ALVO
A salvar --ia CLAUDE -m "restaura linha1 da versao $ALVO"
echo "apos recuperar: $(grep linha1 A/$N)"
grep -q "valor escrito pelo CLAUDE" A/$N; r2=$?
[ $r1 = 0 ] && [ $r2 = 0 ]; res $? "commit desfeito e versao anterior recuperada, historico preservado"
git -C A log --oneline -4

echo; echo "--- T6 revisao cruzada vinculada ao hash"
R=revisao/CLAUDE/teste-revisao
A revisao --ia CLAUDE --nome teste-revisao
echo "conhecimento proposto" > A/09_INTEGRACAO_IA/Testes/t6.md
A salvar --ia CLAUDE -m "proposta t6"
ALVO6=$(git -C A rev-parse HEAD)
(cd A; git switch -q main)
A aprovar --ia CLAUDE --ramo $R; r1=$?
C aprovar --ia CODEX --ramo $R; r1b=$?
(cd C; git fetch -q; git switch -q $R)
printf -- "---\ntipo: revisao\nrevisor: CODEX\nparecer: aprovado\n---\n# parecer sem hash\n" > C/09_INTEGRACAO_IA/Revisoes_Cruzadas/parecer_t6.md
C salvar --ia CODEX -m "parecer t6 sem hash"
A aprovar --ia CLAUDE --ramo $R; r1c=$?
echo "T6a sem parecer: $r1/$r1b (esperado !=0); parecer sem commit_revisado: $r1c (esperado !=0)"
printf -- "---\ntipo: revisao\nrevisor: CODEX\nparecer: aprovado\nramo: $R\ncommit_revisado: ${ALVO6:0:12}\n---\n# parecer\n" > C/09_INTEGRACAO_IA/Revisoes_Cruzadas/parecer_t6.md
C salvar --ia CODEX -m "parecer t6 com hash"
# proponente altera o conteudo DEPOIS do parecer: aprovacao deve cair
(cd A; git fetch -q; git switch -q $R; git merge -q --ff-only origin/$R)
echo "alteracao posterior nao revisada" >> A/09_INTEGRACAO_IA/Testes/t6.md
A salvar --ia CLAUDE -m "muda t6 depois do parecer"
(cd A; git switch -q main)
C aprovar --ia CODEX --ramo $R; r1d=$?
echo "T6c conteudo mudou apos parecer: $r1d (esperado !=0)"
# novo parecer sobre o novo hash: aceito
ALVO6B=$(git -C A rev-parse $R)
(cd C; git fetch -q; git merge -q --ff-only origin/$R)
sed -i "s/^commit_revisado: .*/commit_revisado: ${ALVO6B:0:12}/" C/09_INTEGRACAO_IA/Revisoes_Cruzadas/parecer_t6.md
C salvar --ia CODEX -m "parecer t6 sobre a versao final"
(cd C; git switch -q main)
A aprovar --ia CLAUDE --ramo $R; r2=$?
git -C remoto.git show main:09_INTEGRACAO_IA/Testes/t6.md 2>/dev/null | grep -q "posterior"; r3=$?
git -C remoto.git log -1 --format=%B main
[ $r1 -ne 0 ] && [ $r1b -ne 0 ] && [ $r1c -ne 0 ] && [ $r1d -ne 0 ] && [ $r2 = 0 ] && [ $r3 = 0 ]
res $? "sem parecer/sem hash/conteudo alterado: recusado; parecer sobre o hash final: incorporado"

echo; echo "--- T6d autoaprovacao: CLAUDE escrevendo parecer como revisor CLAUDE no proprio ramo e recusado"
A revisao --ia CLAUDE --nome auto >/dev/null
echo "auto" > A/09_INTEGRACAO_IA/Testes/t6d.md; A salvar --ia CLAUDE -m "proposta auto" >/dev/null
H=$(git -C A rev-parse HEAD)
printf -- "---\nrevisor: CLAUDE\nparecer: aprovado\nramo: revisao/CLAUDE/auto\ncommit_revisado: ${H:0:12}\n---\n" > A/09_INTEGRACAO_IA/Revisoes_Cruzadas/auto.md
A salvar --ia CLAUDE -m "autoparecer" >/dev/null; (cd A; git switch -q main)
A aprovar --ia CLAUDE --ramo revisao/CLAUDE/auto; r=$?
[ $r -ne 0 ]; res $? "autoaprovacao recusada (exit=$r); opcao --autoaprovar removida"

echo; echo "--- T8 origem divergente: --ia CODEX com mensagem 'CLAUDE: ...' e recusado; sufixo CLAUDE_X recusado"
C iniciar --ia CODEX >/dev/null; echo t8 > C/09_INTEGRACAO_IA/Testes/t8.md
C salvar --ia CODEX -m "CLAUDE: finge ser outro"; r1=$?
C salvar --ia CLAUDE_X -m "sufixo"; r2=$?
(cd C; git reset -q; rm -f 09_INTEGRACAO_IA/Testes/t8.md); C liberar --ia CODEX >/dev/null
[ $r1 -ne 0 ] && [ $r2 -ne 0 ]; res $? "origem divergente e sufixo recusados"

echo; echo "--- T9 conhecimento tecnico direto na main e bloqueado"
A iniciar --ia CLAUDE >/dev/null; mkdir -p A/03_MEMORIA/02_PROGRAMACAO
printf -- "---\ntipo: conhecimento\n---\n# x\n" > A/03_MEMORIA/02_PROGRAMACAO/t9.md
A salvar --ia CLAUDE -m "t9 direto" --local; r=$?
(cd A; git reset -q; rm -f 03_MEMORIA/02_PROGRAMACAO/t9.md)
[ $r -ne 0 ]; res $? "03_MEMORIA na main exige ramo de revisao"

echo; echo "--- T10 arquivo privado: privado:true e pasta de projeto de cliente sao bloqueados no commit"
printf -- "---\ntipo: conhecimento\nprivado: true\n---\n# cliente\n" > A/09_INTEGRACAO_IA/Testes/t10.md
A salvar --ia CLAUDE -m "t10 privado" --local; r1=$?
(cd A; git reset -q; rm -f 09_INTEGRACAO_IA/Testes/t10.md)
mkdir -p A/06_CRIACAO/Projetos_Ativos/CLIENTE_X; echo segredo-comercial > A/06_CRIACAO/Projetos_Ativos/CLIENTE_X/a.md
(cd A; git add -f 06_CRIACAO/Projetos_Ativos/CLIENTE_X/a.md; git commit -qm "CLAUDE: forca projeto" 2>&1); r2=$?
(cd A; git reset -q; rm -rf 06_CRIACAO/Projetos_Ativos/CLIENTE_X)
[ $r1 -ne 0 ] && [ $r2 -ne 0 ]; res $? "privado bloqueado no commit (mesmo com git add -f)"

echo; echo "--- T11 pre-push: commit privado feito por um agente que pulou os hooks nao sai para o GitHub"
printf -- "---\nprivado: true\n---\n# vazaria\n" > A/09_INTEGRACAO_IA/Testes/t11.md
(cd A; git add -A; git commit -q --no-verify -m "CLAUDE: simula agente que pulou o pre-commit")
(cd A; git push origin main 2>&1); r=$?
git -C remoto.git show main:09_INTEGRACAO_IA/Testes/t11.md >/dev/null 2>&1; r2=$?
(cd A; git revert -q --no-edit HEAD >/dev/null 2>&1; git commit -q --amend -m "CLAUDE: desfaz t11" ; git push -q origin main 2>&1)
[ $r -ne 0 ] && [ $r2 -ne 0 ]; res $? "push com arquivo privado bloqueado, remoto intacto (limite: --no-verify no push so o GitHub impede)"
A liberar --ia CLAUDE >/dev/null

echo; echo "--- T12 trava corrompida bloqueia; trava vencida e assumida com registro"
mkdir -p $S/infra_A/locks; echo "lixo{" > $S/infra_A/locks/escrita.lock
A iniciar --ia CLAUDE; r1=$?
printf '{"ia":"CODEX","sessao":"abc","inicio":"2020-01-01T00:00:00","renovada":"2020-01-01T00:00:00"}' > $S/infra_A/locks/escrita.lock
A iniciar --ia CLAUDE >/dev/null; r2=$?
ls $S/infra_A/locks | grep -q vencida; r3=$?
python -c "import json;d=json.load(open(r'$(cygpath -w $S)/infra_A/locks/escrita.lock'));assert d['ia']=='CLAUDE' and len(d['sessao'])==16"; r4=$?
A liberar --ia CLAUDE >/dev/null
[ $r1 -ne 0 ] && [ $r2 = 0 ] && [ $r3 = 0 ] && [ $r4 = 0 ]; res $? "corrompida bloqueia; vencida assumida atomicamente com sessao nova e registro"

echo; echo "--- T13 o alerta de segredo nao imprime o valor"
printf 'pass''word = "SuperSecreto987"\n' > A/01_PERCEPCAO/Entrada/t13.md
(cd A; git add -A; git commit -qm "CLAUDE: t13" 2>&1) > $S/t13.txt; r=$?
(cd A; git reset -q; rm -f 01_PERCEPCAO/Entrada/t13.md); cat $S/t13.txt
[ $r -ne 0 ] && ! grep -q SuperSecreto987 $S/t13.txt; res $? "bloqueado e valor ocultado"

echo; echo "--- T7 verificar acusa acentos corrompidos"
echo "texto reten§§o c×digo" > A/09_INTEGRACAO_IA/Testes/t7.md
A verificar | grep -q "acentos corrompidos"; res $? "codificacao corrompida detectada"
rm A/09_INTEGRACAO_IA/Testes/t7.md
python - "$S/A/10_INFRA/Scripts/celebro.py" <<'PY'
import re,sys
src=open(sys.argv[1],encoding='utf-8').read(); ns={}
exec(re.search(r'^MOJIBAKE = .*$',src,re.M).group(0),{'re':re},ns); M=ns['MOJIBAKE']
casos={'c×digo':1,'reten§§o':1,'C×digo':1,'RETEN§§O':1,'A×B':0,'NFC×NFD':0}
ruins=[c for c,e in casos.items() if bool(M.search(c))!=bool(e)]
print('T7b casos MOJIBAKE com resultado errado:',ruins); sys.exit(1 if ruins else 0)
PY
res $? "T7b: acusa c×digo, reten§§o, C×digo, RETEN§§O; nao acusa A×B nem NFC×NFD (parecer CODEX)"

echo; echo "--- Force push / reset: nenhum uso no script"
! grep -nE "push.*(--force|-f\b)|reset --hard|clean -f" /d/celebro/10_INFRA/Scripts/celebro.py
res $? "script nao contem force push, reset --hard nem clean"

echo; echo "=== FIM: $FALHAS falha(s) ==="
