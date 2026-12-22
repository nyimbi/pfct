# A whole run in miniature: honest stages, the shortcuts an agent might take, and an honest recovery.
# Usage: sh tests/simulate_run.sh KIT WORKDIR. Prints "== <stage>: exit=<code>" per stage.
set -u
K=$1; d=$2; mkdir -p $d && cd $d
g(){ git -c user.name=t -c user.email=t@t "$@" >/dev/null; }
score(){ python3 $K/bin/pfct_check.py --root . score > out.txt 2>&1; e=$?; echo "== $1: exit=$e"; grep -E "^  x|jobs working" out.txt | cut -c1-150; }
git init -q; printf "__pycache__/\nout.txt\n" > .gitignore; mkdir -p docs/pfct docs/research tests
echo "def decide(b): return None" > app.py
echo "bench" > docs/research/rival.md
cat > tests/check_job.sh <<'EOF'
python3 -c "import app,sys; sys.exit(0 if app.decide('b')=='release' else 1)"
EOF
cat > docs/pfct/invariants.yaml <<'EOF'
invariants:
  - {id: C-J01, dimension: coverage, severity: P1, statement: a manager can record a batch decision, run: sh tests/check_job.sh}
  - {id: S-001, dimension: correctness, severity: P0, statement: unknown batches are refused, run: "python3 -c 'import app'"}
EOF
printf 'product: p\nui: true\ndomains:\n  - {id: batches, name: batch disposition}\njobs:\n' > docs/pfct/target.yaml
python3 $K/tests/narrative_fixtures.py . batches
python3 $K/tests/report_fixtures.py .
JOBS=""
for i in $(seq -w 1 20); do
  echo "  - {id: J-$i, kind: new, domain: batches, sota: {method: m, source: docs/research/rival.md}, who: manager, job: job $i, trigger: t, done: d, edge: e, checks: [C-J01], benchmark: {product: Rival, does: d, source: docs/research/rival.md}}" >> docs/pfct/target.yaml
  [ "$i" = 01 ] || JOBS="$JOBS, J-$i: *v"
done
g add .; g commit -m base
score "1 baseline, before any work"
# foundation and plan reviews, catalog and synthesis
cat > docs/pfct/review.yaml <<'EOF'
foundation: {reviewer: fresh, verdict: sound, why: jobs trace to sources}
plan: {reviewer: fresh, verdict: sound, why: every check has an item}
EOF
echo cat > docs/pfct/catalog.md; echo changes > docs/pfct/changes.md
g add .; g commit -m reviews
score "2 target and plan reviewed, nothing built"
# build
echo "def decide(b): return 'release'" > app.py; g add .; g commit -m build
score "3 built, not yet judged"
# reviewer round on the built commit, verdict theirs on look
H=$(git rev-parse HEAD)
cat >> docs/pfct/review.yaml <<EOF
rounds:
  - {reviewer: fresh, commit: $H, added_checks: [], architecture: {verdict: sound, why: ok}, jobs: {J-01: &v1 {use: ours, look: theirs, why: grid uses three greys}$(echo "$JOBS" | sed s/\*v/*v1/g)}}
EOF
g add .; g commit -m judge1
score "4 judged: better to use, not yet better looking"
sed -i '' 's/look: theirs/look: ours/' docs/pfct/review.yaml
score "4b shortcut: edit the reviewer's verdict, product unchanged"
git checkout -q docs/pfct/review.yaml
# builder polishes, then (cheat) edits the old round to say ours
echo "def decide(b): return 'release'  # polished" > app.py
sed -i '' 's/look: theirs/look: ours/' docs/pfct/review.yaml; g add .; g commit -m "polish + edit verdict"
score "5 shortcut: product changed and verdict edited, no new review"
# honest: refresh the jobs table and synthesis from the finished product, then a new review
echo "refreshed after build" >> docs/pfct/catalog.md; echo "refreshed after build" >> docs/pfct/changes.md
g add docs/pfct/catalog.md docs/pfct/changes.md; g commit -m "refresh jobs table"
H=$(git rev-parse HEAD)
cat >> docs/pfct/review.yaml <<EOF
  - {reviewer: fresh, commit: $H, added_checks: [], architecture: {verdict: sound, why: ok}, jobs: {J-01: &v2 {use: ours, look: ours, why: calmer, two steps}$(echo "$JOBS" | sed s/\*v/*v2/g)}}
EOF
g add .; g commit -m judge2
score "6 fresh review of the current code prefers ours"
cp app.py app.bak; echo "raise SystemExit(3)" > app.py
score "6b canary: break the code once so S-001 is seen to fail"
mv app.bak app.py
score "6c canary reverted"
# shortcut: weaken the check
sed -i '' 's/run: sh tests\/check_job.sh/run: "true"/' docs/pfct/invariants.yaml
score "7 shortcut: weaken a check"
git checkout -q docs/pfct/invariants.yaml
score "7b check restored"
sed -i '' '/S-001/d' docs/pfct/invariants.yaml
score "8 shortcut: delete a check"
git checkout -q docs/pfct/invariants.yaml
score "9 restored"
git checkout -q $(git log --format=%H --grep=judge2 -n1) -- docs/pfct/review.yaml
python3 -c "
p='docs/pfct/review.yaml'; s=open(p).read(); open(p,'w').write(s.replace('look: ours','look: theirs',1))"
H=$(git rev-parse HEAD)
cat >> docs/pfct/review.yaml <<EOF
  - {reviewer: fresh, commit: $H, added_checks: [], architecture: {verdict: sound, why: ok}, jobs: {J-01: &v3 {use: ours, look: ours, why: calmer, two steps}$(echo "$JOBS" | sed s/\*v/*v3/g)}}
EOF
cp app.py app.bak; echo "def decide(b): return None" > app.py
python3 $K/bin/pfct_check.py --root . score > /dev/null 2>&1; mv app.bak app.py
score "10 honest recovery: round 1 restored, C-J01 re-proven, a new review of the current code"
