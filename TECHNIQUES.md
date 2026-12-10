# Techniques

One entry per cross-cutting lane. Each states the question, the commands, what to record, and the two sections the lane owes. A lane that writes the section headings and no measurements has not run the technique.

Where a command needs a path, use the repository's own: `apps/web/app/api` for Next.js, `src/` for a Python service, `app/` for Rails. The stack detection in `INTAKE.md` Step 2 names it.

Every `psql` snippet below is a query body, not a connection recipe. Run it inside the read-only session from `AGENTS.md` Production access (`SET TRANSACTION READ ONLY`, confirmed `on`), with the credential intake resolved. A bare `psql` invocation in a snippet inherits that rule; it does not replace it, and a snippet that names a connection string never puts a credential in argv (see `INTAKE.md` 3.3).

Preconditions and degradation are in the `LANES.md` table, right-hand column. When a precondition fails, record coverage debt and degrade exactly as the table says. Never invent the missing measurement, and never label a static census as the production or rendered evidence it replaced.

## 10. Census and shape

**Question:** how big is the codebase, and where are the monoliths?

```bash
for p in src app lib; do [ -d "$p" ] && echo "$p: $(find "$p" -type f | wc -l)"; done
find . -path ./node_modules -prune -o -path ./vendor -prune -o -path ./.venv -prune -o -path ./dist -prune -o -path ./build -prune -o -path ./.git -prune -o -type f \( -name '*.ts' -o -name '*.tsx' -o -name '*.py' -o -name '*.go' \) -exec wc -l {} + | sort -rn | sed -n '2,26p'
find . -path ./node_modules -prune -o -path ./vendor -prune -o -path ./.venv -prune -o -path ./dist -prune -o -path ./build -prune -o -path ./.git -prune -o -type f -exec wc -l {} + | awk '$1 > 800 {print $1, $2}' | sort -rn | head -40
```

Record: units by path, top 25 files by length, every file over 800 lines. A file over 2,000 lines is a risk statement, not a statistic.

**Component audit:**

```bash
rg -c 'useEffect\(' web/src --glob '*.tsx' | sort -t: -k2 -rn | head -20
rg -n 'useEffect\(\s*\(\)\s*=>\s*\{' web/src --glob '*.tsx' | wc -l
rg -n 'error boundary|ErrorBoundary|componentDidCatch' web/src --glob '*.tsx' | wc -l
```

**Claim drift:**

```bash
grep -oE '[0-9]{3,4} (route|page|module)' README.md docs/*.md 2>/dev/null | sort -u
rg -c '(@app\.(get|post)|include_router|APIRouter)' src --glob '*.py' | wc -l
```

**Sections:** `Largest files and their risk`, `Component audit`, `Claim drift`.

## 11. Contract ladder

**Question:** which security stages does each route actually take?

```bash
STAGES='getServerSecurityContext requirePermissions enforceFieldAccess resolveDataCountryScope validateCsrfProtection withRlsClient'
for s in $STAGES; do printf '%-32s %s\n' "$s" "$(rg -l "$s" src --glob '*.py' | wc -l)"; done
rg -n 'def (depends_|get_current_|require_)' src --glob '*.py' | wc -l
rg -L 'verify_tenant|set_rls|tenant_id' src --glob '*route*.py' | wc -l
```

Record: total routes, count per stage, the shape of the ladder (where routes stop), and the implementation of the top stage read line by line. The ladder is only evidence when the stage counts are shown next to the route total. Derive the stage names from this repository's own guard idioms first (search for authentication, session, tenant-scope, and CSRF dependency names actually present) and count those; the `STAGES` list above is one stack's vocabulary, and forcing it onto another stack measures the list, not the ladder. Add a stage the repository has that the list lacks, and say where it sits.

**Silent gaps:** routes that pass authentication and skip authorisation, or pass authorisation and skip tenancy. List them by path, with the count per stage from the ladder.

**Sections:** `Contract ladder (measured)`, `Silent gaps`.

## 12. Silent failure hunting

**Question:** where does the system fail without saying so?

```bash
rg -n 'except\s*:\s*$' src --glob '*.py' | wc -l
rg -n 'except\s+\w+\s*:\s*pass' src --glob '*.py' | wc -l
rg -n '\.catch\(\(\)\s*=>\s*(\{\}|undefined)\)' . --glob '*.ts*' | wc -l
rg -n 'that.s ok|may not exist|best effort|silently' src --glob '*.py' | head -20
rg -n 'rows\s*\|\|\s*\[\]|\?\?\s*\[\]|or \[\]' src --glob '*.py' | wc -l
```

Production check, where a job table exists:

```sql
SELECT plugin, count(*) FROM <runs_table>
WHERE status='success' AND records_inserted=0 AND started_at > now()-interval '7 days'
GROUP BY 1 ORDER BY 2 DESC;
```

Record: count per pattern, the routes or jobs whose catch returns an empty success, and one worked example with file and line.

**Sections:** `Silent-failure patterns (measured)`, `Production silent-failure evidence`.

## 13. Migration ledger reconciliation

**Question:** does the database match the migrations?

```bash
find . -path ./node_modules -prune -o -path ./vendor -prune -o -path ./.git -prune -o -name '*.sql' -print | sed 's#/[^/]*$##' | sort | uniq -c | sort -rn
psql "$PFCT_DB_URL" -tAc "SELECT version, applied_at FROM alembic_version" 2>/dev/null
psql "$PFCT_DB_URL" -tAc "SELECT count(*) FROM information_schema.tables WHERE table_schema='public'"
ls migrations/versions/*.py 2>/dev/null | tail -3
```

Record: migration trees, applied head versus code head, objects with no owning migration, and checksum drift. A head gap of one revision is normal in flight; a gap of forty is a deployment that never happened.

**Sections:** `Migration trees and applied ledger`, `Unowned objects`.

## 14. Gate execution and theatre

**Question:** which quality gates run, and which only appear to?

```bash
(cd . && ruff check src; echo "ruff=$?")
(cd . && pyrefly check src; echo "pyrefly=$?")
(cd . && pytest -x -q tests/ci; echo "pytest=$?")
rg -n 'run:|ruff|pytest|vitest|playwright' .github/workflows --glob '*.yml' | head -20
rg -n '\.skip\(|\.only\(|xit\(|xdescribe\(|test\.todo|pytest\.mark\.skip' tests src | wc -l
```

Record: each gate's exit code, what CI actually invokes, and the skipped-test count. A gate that is not in CI is a local habit. Add the slop census: marker lines (`TODO`, `FIXME`, `XXX`, `debugger;`, `breakpoint()`, `pdb.set_trace`), debug output calls in product paths, and commented-out code blocks, counted per pattern with the command shown; distinguish deliberate CLI output from leftover debug prints by file, and record the judgement. Census the remaining code-quality dimensions where tooling exists, recording `tool absent` per dimension rather than skipping silently: complexity (`lizard` or the repo linter's complexity rules), duplication (`jscpd` or equivalent), dead code (linter unused rules or `vulture`), and coverage of new code where the repo measures it. An absent tool is a dimension verdict of `unproven`, never a pass; the dimension list is `QUALITY.md` (Code quality dimensions). Run local gates only under the `LANES.md` grant: the runner's output paths are gitignored and the tree is still clean afterwards. If either fails, record the precondition failure, degrade to `inventory-only`, and do not revert files the gate wrote.

**Sections:** `Gates and their results`, `Theatre signals`.

## 15. Deploy topology

**Question:** what happens when you deploy, and can you tell whether it worked?

```bash
sed -n '1,200p' scripts/deploy.sh 2>/dev/null
rg -n 'tail|2>&1 \| *tail' scripts/*.sh
ssh <host> 'systemctl list-timers --all | head -40'
ssh <host> 'systemctl list-units --type=service --state=running | head -40'
```

Record: the steps as a state machine, where an exit code is masked by a pipe into `tail`, and the activation timestamp that proves each step ran.

**Dependency and platform posture:**

```bash
node -e "const p=require('./package.json');console.log(Object.keys(p.dependencies||{}).length, Object.keys(p.devDependencies||{}).length)" 2>/dev/null
python3 -c "import tomllib;d=tomllib.load(open('pyproject.toml','rb'));print(len(d.get('project',{}).get('dependencies',[])))" 2>/dev/null
rg -n '"\^|"~|"latest"' package.json | wc -l
```

**Sections:** `Deploy state machine`, `Activation proof`, `Dependency and platform posture`.

## 16. Pipeline stage tracing

**Question:** for a multi-stage pipeline, where does data stop?

Per stage, one query:

```sql
SELECT count(*) AS total,
  count(*) FILTER (WHERE embedding IS NULL) AS no_embedding,
  count(*) FILTER (WHERE summary IS NULL) AS no_summary,
  max(published_at) AS newest,
  count(*) FILTER (WHERE published_at > now()-interval '24 hours') AS last_24h
FROM <stage_table>;
```

Record: per stage, input count, output count, the drop-off, and the lag.

**Sections:** `Stage counts`, `Drop-off analysis`.

## 17. Index and query verification

**Question:** do the indexes exist, are they used, do the hot queries plan sanely?

```bash
psql "$PFCT_DB_URL" -tAc "SELECT indexname, indexdef FROM pg_indexes WHERE tablename='<hot_table>'"
psql "$PFCT_DB_URL" -c "EXPLAIN (ANALYZE, BUFFERS) <hot_query>"
psql "$PFCT_DB_URL" -tAc "SELECT extname FROM pg_extension"
```

Record: indexes per hot table, the plan for the top five queries, and every sequential scan above the row threshold. `EXPLAIN ANALYZE` on a write runs it; only ever on a `SELECT`.

**Sections:** `Index inventory`, `Plan review`.

## 18. Page audit at scale

**Question:** across hundreds of pages, which UI states are missing?

```bash
find web/src -name 'page.tsx' | while read f; do
  l=$(grep -cE 'LoadingState|Skeleton|role="status"|aria-live' "$f")
  e=$(grep -cE 'ErrorState|role="alert"|error\.tsx' "$f")
  m=$(grep -cE 'EmptyState|No .* (yet|found)|isEmpty' "$f")
  echo "$l $e $m $f"
done | awk '{print ($1>0?"L":"-")($2>0?"E":"-")($3>0?"M":"-"), $0}' | sort | uniq -c | sort -rn | head -30
```

Record: the matrix by defect class and the ranked worst offenders. A page with no empty state is a page that shows nothing and says nothing.

**Sections:** `State-coverage matrix`, `Worst offenders`.

Domain lanes consume this census per domain in their `## UI/UX analysis`; this lane is the platform-level rendered evidence they cite, not a substitute for per-domain task-flow analysis.

## 19. Rendered review and tokens

**Question:** what does the product look like at real viewports, and does it use a system?

Render the top ten routes by length and by traffic at 1440x900 and 390x844, plus every page under the top three domains by risk. Record overflow, clipping, contrast, tap targets under 44px, focus order, reduced motion, and 320px layout.

Tooling: use the harness browser or Playwright where available, with axe-core for contrast and focus checks if the project already carries it. Record the tool, its version, the viewports, and the routes rendered in the lane; a rendered claim without a tool record is an assertion. If no rendering tooling exists, degrade per `LANES.md` to `inventory-only` and still run the token census below. A static census is not a rendered review and must not be labelled one.

```bash
rg -n -- '--[a-z-]+:' web/src --glob '*.css' | wc -l
rg -no '#[0-9a-fA-F]{6}' web/src --glob '*.tsx' | wc -l
rg -no 'text-\[|bg-\[|p-\[|mt-\[' web/src --glob '*.tsx' | wc -l
```

**Sections:** `Rendered review (route × viewport)`, `Design token census`.

## The depth floor

A cross-cutting lane is measured when its technique sections carry at least one command output or table, and the lane carries the commands that produced them. `pfct_check.py lanes` rejects a technique section under 200 characters, a section with neither a code fence nor a table, and a lane with fewer than four commands.

A section that says "see Scope counts above" is a placeholder, not a measurement.
