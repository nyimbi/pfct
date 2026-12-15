<!-- docs-qa: ignore-file SLOP001 -->
<!-- 'landscape' is the domain term from competitive analysis, not filler. -->
# Intake: zero-touch initiation

The operator says one sentence. This file is what happens next.

> "Do a PFCT on this repo."

No YAML to fill, no config to write, no questions to answer. The agent derives every input, records how it derived it, and marks anything it could not establish `provisional` rather than asking.

Intake is not a phase and renumbers nothing. It is the precondition half of the process: the part that derives every input before Phase 0.

## Non-negotiables

1. Writes stay under the three artifact roots. Intake writes `intake.yaml`, the bootstrap ledger entry in `git.yaml`, the seeded scaffold files, and, when a value is genuinely unknowable, a `REQUESTS.md` row. Nothing else.
2. **A credential value is never written, printed, or echoed.** `intake.yaml` records the source of a credential and whether it worked. Never the secret. Every shell command that might print one ends in `| sed 's/=.*/=<redacted>/'`.
3. Every derived field carries `source` and `confidence`. `unknown` beats a guess.
4. Every failure follows the fallback in this file and the run continues. Intake never blocks on a human.
5. Intake completes only when `pfct_check.py intake` exits 0.

## Step 1. Tree and prior state

The preconditions are: 1, a git working tree; 2, a fingerprint; 3, the required tools; 4, prior run state; 5 to 8, credentials. Checks 1, 3, and 4 are binary. Check 2 records a baseline, and the plan gate later proves the tree did not move.

A dirty tree is not a reason to stop. The requirement behind row 2 is that the run prove it changed nothing outside its own write roots, and that proof survives a tree that was already dirty when the run began:

```bash
python3 "$KIT/bin/pfct_check.py" --root "$REPO" bootstrap
```

The bootstrap evaluates checks 1 to 4, seeds the artifact tree without overwriting anything, writes `git_baseline` and `git_dirty` into `intake.yaml`, removes a stale `_incomplete`, and exits 0. Its output is the precondition verdict; nothing else needs to be evaluated by hand.

It hashes the status, the tracked diff, and the content of every untracked file outside the three write roots (`docs/pfct/`, `docs/plans/pfct/`, `docs/research/`). A non-zero exit names the single check that failed, and those are the only failures that stop a run.

At the end of Phase 9, `plans` recomputes the fingerprint and fails if it moved. A run that started on a dirty tree is fine; a run that added to one is not.

What remains forbidden: cleaning, stashing, committing, resetting, or deleting a file the run did not create. Pre-existing work belongs to the operator, and a review does not tidy it.

If `_incomplete` exists from an earlier abandoned attempt, remove it at intake and record the removal in `RUN-LOG.md`. No run writes `_incomplete`; the run status lives in `execution/report.md`.

## Step 2. Stack resolution

Name the stack yourself, from the files in the repository. The table below lists common fingerprints as hints for where to look. It is not a closed list: a stack the table does not name is still a stack. Record the id you chose (free text, such as `elixir-phoenix` or `nextjs`), `confidence` (`measured` or `inferred`), and `evidence`: the manifests and files that establish it. The intake gate checks that the evidence is present, not that the id is on a list.

| Fingerprint (hint) | Typical stack id | API root | UI root |
|---|---|---|---|
| `package.json` with `next` | nextjs | `app/api`, `pages/api` | `app/`, `pages/` |
| `remix` or `@remix-run` | remix | `app/routes` | `app/routes` |
| `@sveltejs/kit` | sveltekit | `src/routes/**/+server.*` | `src/routes/**/+page.*` |
| `nuxt` | nuxt | `server/api`, `server/routes` | `pages/` |
| `astro` | astro | `src/pages/**/*.ts` (endpoints) | `src/pages/**/*.astro` |
| `fastapi` | fastapi | `APIRouter`, `@app.(get|post)` | `templates/`, `static/` |
| `flask` | flask | `@app.route`, `@bp.route` | `templates/` |
| `django` | django | `urls.py` includes | `templates/` |
| `@nestjs/core` | nestjs | `*.controller.ts` | `*.tsx` under `app/` |
| `spring-boot` | spring | `@RestController`, `@RequestMapping` | `src/main/resources/templates` |
| `laravel/framework` | laravel | `routes/api.php`, `routes/web.php` | `resources/views` |
| `phoenix` | phoenix | `lib/**/router.ex` | `lib/**/templates` |
| `rails` | rails | `config/routes.rb` | `app/views` |
| `gin`, `chi`, `echo`, `mux` | go-http | `func .*Handler` registrations | `templates/`, `web/` |
| `axum`, `actix-web` | rust-http | `.route(` registrations | `templates/` |
| `Microsoft.AspNetCore` | dotnet | `MapGet`, `[HttpGet]` | `Pages/`, `Views/` |

If the repository's payload is a document set rather than a running system (business plans, proposals, grant applications, reports as the repository's own content), record `target_type: document` and `genre` in `intake.yaml`/`target.yaml` instead of a stack id: the run then loads `$KIT/prompts/document.md`, censuses documents rather than routes, and executes arithmetic/consistency invariants rather than interface probes. A mixed repository (documents plus the product they describe) records its primary target type and treats the other as a secondary surface with its own brief.

If no fingerprint matches and the stack is still unclear, record your best id with `confidence: inferred`, and enumerate the API surface by route registration rather than by directory. The resulting paths are rung 2 raw material for `DISSECTION.md`, not final domains: Phase 0 normalizes, merges, and reconciles them before anything is counted per domain:

```bash
rg -n --glob '!**/node_modules/**' --glob '!**/vendor/**' \
  '@(app|router|bp)\.(get|post|put|patch|delete)|\.(Get|Post|Put|Patch|Delete)\(|Map(Get|Post|Put|Patch|Delete)\(' \
  . | sed 's/:.*//' | sort -u
```

Record the count, the candidate groupings by first path segment labelled as unreconciled, and the limitation in `intake.yaml`. A generic run is `standard` coverage, not a failed run.

## Step 3. Credential discovery (pass first)

The operator's secret store is [`pass`](https://www.passwordstore.org/). It is authoritative: a credential there outranks an environment variable, a `.env` file, or a container inspect. Everything else is a fallback, and every fallback is recorded.

### 3.1 Rules

- Read only. `pass ls`, `pass find`, `pass show`. Never `insert`, `edit`, `generate`, `rm`, `mv`, `git`, `init`, or `otp`.
- A secret is never captured into a variable that later gets printed, and never written to disk: no `.pgpass`, no `.env`, no `docs/pfct/` file, no shell history.
- `pass show` can block on a GPG pinentry. Every call is wrapped in a timeout. A timeout is `status: refused`, `reason: pass_locked`. Never retry in a loop and never prompt.
- Entry names are not secrets. List and search freely. Values are not.

### 3.2 Find the entry

```bash
export GPG_TTY=$(tty 2>/dev/null || true)
test -d "${PASSWORD_STORE_DIR:-$HOME/.password-store}" && pass ls | head -50
pass find postgres 2>/dev/null
pass find "$(basename "$(git rev-parse --show-toplevel)")" 2>/dev/null
```

Order of preference:

1. `PFCT_PASS_ENTRY`, when the operator pinned a path.
2. A repo-local convention, in this order: `<project>/db`, `<project>/database`, `<project>/postgres`, `db/<project>`, `postgres/<project>`.
3. `pass find` by project name, then `postgres`, then `database`.
4. If several match, keep those whose first line parses as a connection URL or whose body carries `host` and `dbname` fields, then take the alphabetically first. Record the choice and the alternatives.

### 3.3 Read and connect without exposing

A `pass` entry is one of three shapes: a URL on line one, a set of `key: value` fields, or a bare password whose host and database are known from repository configuration.

```bash
E="<entry>"
timeout 15 pass show "$E" >/dev/null 2>&1 || { echo locked; }
URL=$(timeout 15 pass show "$E" | head -1)
case "$URL" in postgres://*|postgresql://*) : ;; *) URL="" ;; esac
```

For the field shape, read only known keys with a case loop that assigns each value as data into a subshell. Never `eval` the entry body, filtered or not: the filter selects lines, it does not neutralise the bytes inside a value, and a password containing `$(...)` or backticks would execute as shell. A value must reach `psql` through the environment, never as code.

```bash
( PGHOST= PGPORT=5432 PGDATABASE= PGUSER= PGPASSWORD=
  while IFS=':' read -r key value; do
    value=${value# }
    case "$key" in
      host) PGHOST=$value ;; port) PGPORT=$value ;;
      dbname) PGDATABASE=$value ;; user) PGUSER=$value ;;
      password) PGPASSWORD=$value ;;
    esac
  done < <(timeout 15 pass show "$E")
  psql -w -c "BEGIN READ ONLY; SELECT current_setting('transaction_read_only'); ROLLBACK;" )
```

Unknown keys in the entry are ignored by the case. A password containing a colon survives, because `read` with `IFS=':'` puts the remainder of the line, colons included, into the last variable. A password containing a newline cannot be represented in this shape at all; record the rung as `refused`, `reason: connect_failed`, and move on rather than improvising a parser.

Never pass a connection URL that contains the password as an argument. `psql` echoes its options in error messages, so a failed connection writes the credential into the transcript, which is the one place a secret must never reach. The failure is easy to make and hard to notice, because the command succeeds on the retry.

```bash
( export PGHOST=... PGPORT=5432 PGDATABASE=... PGUSER=... PGPASSWORD="$(pass show "$E" | head -1)"
  psql -w -c "BEGIN READ ONLY; SELECT 1; ROLLBACK;" )
```

`-w` makes `psql` fail instead of prompting. Environment variables are visible to the same local user, which is an accepted trade-off for a local review; argv in an error message is not.

If a secret reaches the transcript anyway: stop using that credential path at once (the rung becomes `refused`, `reason: exposed_secret` from that point), record it in `RUN-LOG.md` and `REQUESTS.md`, and add a disclosure, then continue degraded on the next rung or `standard` coverage. Rotation is the operator's post-run action, requested in `REQUESTS.md` with the exact credential named by source (never by value): the agent never rotates a production credential autonomously, because an unannounced rotation breaks the systems using it. A leaked credential is a finding about the run, not a footnote.

### 3.4 Verify read-only

`SET TRANSACTION READ ONLY` before any query, then confirm `current_setting('transaction_read_only') = on`. A connection that will not go read-only is closed, not used, and recorded `refused`, `reason: not_read_only`.

### 3.5 Outcomes

| status | reason | Meaning |
|---|---|---|
| `ok` | empty | connected, read-only, query returned |
| `absent` | `no_entry` | pass has no matching entry and no later rung supplied one |
| `refused` | `pass_locked` | store exists, entry exists, pinentry timed out |
| `refused` | `connect_failed` | credential read, connection rejected |
| `refused` | `not_read_only` | connected, would not accept a read-only transaction |
| `refused` | `exposed_secret` | a credential is committed to the repository |

`refused` with `exposed_secret` always produces a `disclosures.md` entry and does not stop the run.

### 3.6 Deployed environment file

When the database trusts the application host and not the reviewing machine, the credential exists only in the platform's `.env`. Read it there, use it there, and stream back results.

Find the host and the unit:

```bash
grep -nE 'ssh |systemctl|deploy' scripts/deploy.sh docs/deployment.md 2>/dev/null | head -20
ssh <host> 'systemctl list-units --type=service --state=running --no-pager | head -40'
ssh <host> 'systemctl cat <unit> | grep -E "EnvironmentFile|WorkingDirectory"'
```

Find the file when no unit declares it:

```bash
ssh <host> 'for p in /srv/*/.env /opt/*/.env /var/www/*/.env; do test -r "$p" && echo "$p"; done'
```

Inspect names only. The redaction runs on the remote side, so values never cross the wire:

```bash
ssh <host> 'sed -e "s/=.*/=<redacted>/" -e "/^#/d" /srv/app/.env | head -40'
```

Use it without moving it:

```bash
ssh <host> 'set -a; . /srv/app/.env; set +a; PGDATABASE=$DATABASE_URL psql -w -c "BEGIN READ ONLY; SELECT current_setting('\''transaction_read_only'\''); ROLLBACK;"'
```

Quoting is the trap. The remote command is one single-quoted string, so inner quotes need escaping. When that becomes unmanageable, write a small script into a temp file on the host, run it, delete it. Never materialise the credential or the script on the reviewing machine.

Rules for this rung:

- Redaction runs remotely. Queries run remotely. Only results come back.
- `.env` is shell, not a config format. Source it on the host that owns it, never on the reviewing machine.
- If reading needs `sudo`, the rung is `absent`, `reason: permission`. Do not escalate.
- A `.env` that is world-readable and holds production credentials is a disclosure, not a convenience. Record it and continue.
- If the host is not discoverable from the repository, record `reason: host_unknown` and move on.

### 3.7 Local services

The reviewer's own Postgres and Redis are the test substrate. Nothing requires Docker, and nothing may start a container to get one.

```bash
pg_isready -h 127.0.0.1 -p 5432
psql -h 127.0.0.1 -U "$USER" -d postgres -tAc "select current_setting('transaction_read_only')" 2>/dev/null || true
redis-cli -h 127.0.0.1 -p 6379 ping
```

| Service | Default | Use |
|---|---|---|
| PostgreSQL | `127.0.0.1:5432`, socket auth for the local user | scratch databases for tests, and the read-only connection when production is not configured |
| Redis | `127.0.0.1:6379` | test state, on a dedicated index |

Rules:

- A test that needs a database creates one on the local server, names it `pfct_test_<run-id>`, and drops it when the item closes. Never test against production, and never point a write at the read-only session.
- Redis tests use index 15 and `FLUSHDB` scoped to it. Never `FLUSHALL`, never another index.
- If the local server is absent, the item is `blocked` with the reason, not retried through a container.
- A repository whose tests only run under `docker compose` is a finding: the test harness depends on a container runtime to prove anything. Record it, and run what can run locally.

### 3.8 Fleet services

When the platform depends on an identity provider, a secret store, or an authorization service, the fleet already runs all three. Use them read-only. Never stand one up, and never use Docker to get one.

Detection, before any probe: a dependency (`keycloak-js`, `python-keycloak`, `oidc`, `@auth/*`), a config value (`issuer`, `VAULT_ADDR`, `OPENBAO_*`, `SPICEDB_ENDPOINT`, `authzed`), or a compose file naming them. If none appears, skip this step.

| Service | Endpoint source | Allowed, non-destructively | Never |
|---|---|---|---|
| Keycloak | `pass` entry `fleet/keycloak`, `PFCT_KEYCLOAK_URL`, or the auth host in `~/src/pjs/infra/docs/SERVICE_CATALOGUE.md` | `GET /realms/<realm>/.well-known/openid-configuration`, `kcadm.sh get realms`, `kcadm.sh get clients -r <realm>` | create, update, or delete any realm, client, user, role, or mapper |
| OpenBao | `pass` entry `fleet/openbao`, `BAO_ADDR`, `VAULT_ADDR` | `bao status`, `bao token lookup`, `bao kv get secret/<path>`, `bao list secret/` | write, delete, rotate, revoke, enable or disable any engine, change policy |
| SpiceDB | `pass` entry `fleet/spicedb`, `SPICEDB_ENDPOINT` | `zed schema read`, `zed permission check`, `zed relationship read` for a specific resource | `write`, `delete`, `import`, `touch`, `backup`, `restore` |

Probe only what the review needs. A capability check that the platform's own authorization model is correct needs `zed schema read` and one `permission check`; it does not need the relationship graph.

```bash
bao status
bao token lookup -format=json | jq -r '.data.policies'
curl -s "$KC/realms/<realm>/.well-known/openid-configuration" | jq -r '.issuer, .token_endpoint'
```

If a service is unreachable from the reviewing host, record `status: unreachable` and degrade that capability's evidence to static. A blocked probe is a coverage fact, not a reason to build a substitute.

Phase 10 may create objects only under a `pfct-<run-id>` prefix, and only to exercise a flow the platform actually has: a realm, a client, a relationship namespace. It deletes exactly what it created before the item closes. It never edits an object it did not create, and it never touches an existing realm or relationship.

### 3.9 Fallback ladder

| Rung | Source | Stop after |
|---|---|---|
| 1 | `pass` | first readable entry |
| 2 | environment: `PFCT_DB_URL`, `DATABASE_URL`, `PG*` | first complete credential |
| 3 | kit file: `docs/pfct/config/db.env` | explicit operator pin |
| 4 | repo: `.env`, `.env.local` (redacted on read) | first complete credential |
| 5 | deployed `.env`, read and used over SSH | first successful remote connection |
| 6 | compose, `fly.toml`, `render.yaml`, platform config | first complete credential |
| 7 | local services: Postgres on the socket or `127.0.0.1`, Redis on 6379 | first successful connection |
| 8 | CI secret names only | names, never values |

Stop at the first rung that yields a working, read-only connection. Record every rung attempted in `credentials.attempts`, in order, with its status. A later rung may not be used silently: if rung 1 was locked, `attempts` says so before rung 2.

**The ladder ending is a degradation, not a request.** Exhausting the ladder ends in `status: absent` (or `refused` when a rung was locked/refused), a coverage-debt entry row naming the credential gap and the owed access, and `standard` coverage for everything downstream — recorded and continued from **in the same turn**. Never end a turn awaiting credentials, a deployed URL, IdP/test-user settings, licensed standards, interviews, translations, device/a11y labs, or any other operator input: the run proceeds degraded, the gap is planned as harness/access work in step 4, and `REQUESTS.md` reports the decision afterwards. The recurring classes and their degradations: licensed standards → official summaries/abstracts with claims capped `reported` (RESEARCH.md paywall rule); interviews → secondary evidence at capped strength (USERS.md: this kit runs no interviews); translations → evaluate in the source language and record the language gap; device/a11y labs → unexecuted entries naming the harness needed (measure.md). A shopping list addressed to the operator is a protocol defect, however completely the intake gate's other rows are filled. The first move on any missing input is substitution by deep research (prompts/research.md): licensed-standard summaries, competitor benchmarks and published cardinality, secondary user evidence, and seeded lab data at researched scale. When the platform is being built and has never run, there is no operational data to request — budgets and benchmarks derive from that researched scale, recorded as such, not from production extracts. An intake that records absence without the coverage-debt row fails the `intake` gate; a session that idles for input has failed the brief regardless of gate state.

### 3.10 Leaks

If `pass`, a `.env` file, or a compose file reveals a credential that is also committed to the repository, that is a finding, not a convenience. Record it in `disclosures.md` with the file and line, and do not use the leaked copy unless it is the only working credential.


## Step 4. Constraints

Read `docs/pfct/config/CONSTRAINTS.md` if present; otherwise infer from the repository and record `source: inferred`. Either way, `intake.yaml` carries the constraint list so later phases do not re-derive it.

## Prior research inventory (before Step 5)

Platforms arrive with research already done: competitive landscapes, ADRs, architecture assessments, prior audits in `docs/research/`, `docs/adrs/`, `docs/architecture/`. Re-deriving all of it wastes tokens and, worse, silently contradicts recorded decisions. Before the landscape is researched afresh, inventory what exists:

1. Search, in this order: `docs/research/` (topic folders, `sources.yaml`, prior lane notes from earlier runs), `docs/adrs/`, `docs/architecture/`, then `docs/*research*`, `docs/*audit*`, `docs/*assessment*` at the docs root. Record every path searched in `prior_research.searched_paths`, including paths that do not exist.
2. For each prior topic found, record `{path, kind (research|adr|audit|report|other), use}` in `prior_research.topics`: which lanes, sub-questions, or decisions it informs, or `background only` when it is inventoried but not relied on. The `intake` gate requires the block, the searched paths, and that every listed path exists.
3. Bootstrap's scaffold copy is `--ignore-existing` by design: prior research survives seeding untouched. A prior `docs/research/sources.yaml` is a source cache, not a form to regenerate: reuse its entries by id after sha256 verification (the `research` gate checks them), and refetch only what is stale (its `fetched` date is old relative to the claim's sensitivity) or dead, recording the refresh decision in the new note's Decisions.

Epistemic status: prior research is *evidence with provenance*, not findings. A prior audit's conclusion about this codebase is a lead to re-verify against current code (systems drift; the prior run may predate large changes), while its *sources* (archived competitor docs, standards read at the time) remain reusable evidence after sha and date checks. Cite prior in-repo research by path and locator with kind `repo` when a lane relies on it, strength `reported` until re-verified. ADRs naming bounded contexts are rung-1 evidence for `DISSECTION.md` domain derivation.

## Step 5. Competitive landscape (deep research)

Record search availability before using it, in `intake.yaml`:

```yaml
research:
  search_lanes:
    - {lane: native, status: ok}
    - {lane: ollama, status: failed, reason: "401 from /api/web_search"}
    - {lane: corpus, status: ok}
```

<!-- vocab: SEARCH_LANES native ollama corpus -->
A lane is `ok` only when a probe query returned a usable result. The native lane is probed with one query on the market category; the Ollama lane with the endpoint in `RESEARCH.md` 3; the corpus lane by confirming the repository and archives are readable. If no lane is `ok`, the landscape is `unproven`, and the run says so rather than ranking a market on nothing.

Execution inherits this record. An item that needs a source the run never fetched is blocked, not improvised.

Follow `DEEP-RESEARCH.md`. Nine stages, in order: interpret, decompose, plan, execute, ground, quantify, synthesize, report, interrogate. The note it produces is `docs/research/competitive-landscape/README.md`.

The short form, for reference, not for skipping:

1. **Interpret.** One sentence for the market, its assumptions, and two or three framings with the rejected ones recorded. The buyer, the job, the deployment model, and the geography define the set.
2. **Decompose** into sub-questions: who serves this buyer, who serves this job end to end, what each does feature by feature, what each charges, who is winning and on what evidence, what buyers complain about, what regulation requires.
3. **Plan before searching**: source class per sub-question, Boolean queries, inclusion and exclusion criteria. Criteria written after the results are rationalisation.
4. **Execute** with credibility scoring (`DEEP-RESEARCH.md` 4) and an archive per source (`RESEARCH.md` 4).
5. **Ground** in the discipline's standards and regulation, which is what turns "everyone has it" into table stakes.
6. **Quantify**: numbers with units and dates, or `unknown` with the reason.
7. **Synthesize**: patterns, contradictions, gaps, temporal and geographic variation.
8. **Report** with a PRISMA flow, a capability matrix of ten or more capabilities, and explicit limitations.

The floor, enforced by `intake`:

- three or more source classes, at least one independent of the vendor;
- two or more archived sources per selected competitor;
- `kind` and `credibility` on every source;
- a capability matrix with ten or more capabilities and a column per selected competitor;
- PRISMA counts that add up, with exclusion reasons;
- contradictions either evidenced or explicitly empty after named searches;
- a `## Depth review` that names the weakest claim, what would change it, and what was not checked.

If an independent class does not exist, the ranking is marked `unproven` and the searches that failed are recorded. Do not rank a market on vendor pages.

## Step 6. Core jobs

Derive three to five user jobs, in this precedence:

1. Explicit jobs in the README quickstart or docs.
2. OpenAPI operation tags, or the top-level routes with the most mutating handlers.
3. The primary navigation of the UI root.

Each job gets `id`, `name`, `entry`, and `source`. These are what the ergonomic row measures against.

## Step 7. Thresholds

Start from `config/quality.yaml`. Tighten only where the repository states its own target:

```bash
rg -n -i 'slo|error budget|p95|latency budget|uptime|availability target' README.md docs/ .github/ k8s/ 2>/dev/null
```

Record `source: defaults` or `source: repo` with the file that justified a change. Never loosen a default to make a row pass; if the platform cannot meet the default, that is the finding.

## Step 8. Unknowns

Every value intake could not establish becomes a row in `unknowns` with the default the run took, and every artifact that depends on it is marked `provisional: true`. No question is asked. `REQUESTS.md` records the question for the human who reads the report later.

## Output

`docs/pfct/intake.yaml`, schema in `schemas/intake.example.yaml`. Then:

```bash
python3 bin/pfct_check.py --root <target> intake
```

Exit 0 means initiation is complete. A nonzero exit does not hold Phase 0: each failing item is fixed, taken as a documented default with `provisional: true`, or disclosed, and then Phase 0 starts. The check enforces: every block present, no credential value in the file, the degradation recorded when the credential is absent or refused, competitors carrying sources, core jobs in range, and every unknown carrying the default that was taken.

## Failure matrix

| Failure | Fallback | Never |
|---|---|---|
| Dirty tree | fingerprint it, record `git_baseline`, continue | cleaning, stashing, committing, or resetting |
| Stack unrecognised | generic enumeration, `standard` | invent a stack adapter |
| No credential | `standard`, degrade, record | ask the user, or use a writable connection |
| Local Postgres or Redis absent | `blocked` with the reason | start a container |
| Fleet service unreachable | `status: unreachable`, static evidence, coverage debt | stand up a substitute |
| A test would mutate fleet state | restrict it to a `pfct-<run-id>` prefix and delete it | edit an existing realm, client, or relationship |
| A secret reaches the transcript | rotate it, record in `RUN-LOG.md`, disclose | reuse it because nothing was written |
| Tests only run under compose | run what runs locally, record the dependency as a finding | `docker compose up` |
| Connection not read-only | `refused`, degrade | query anyway |
| Web unavailable | `competitors: []`, all positions `unproven` | invent a competitor |
| No SLO in repo | defaults | loosen a threshold to pass |
| Ambiguous domain names | `unknown`, `provisional: true` | pick one silently |
