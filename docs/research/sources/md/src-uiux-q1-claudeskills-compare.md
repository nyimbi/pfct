# Frontend Design vs. Impeccable vs. UI/UX Pro Max: Which Design Skill Fits the Job?

A repository-level comparison of Anthropic's frontend-design, Impeccable, and UI/UX Pro Max, including where each wins, what their issue trackers reveal, and how GPT-5.6 changes the best default.

The three most visible frontend design skills solve three different problems.

| Skill | What it is best at | Best default use |
|---|---|---|
| Anthropic frontend-design | Art direction | Give a strong model a distinctive visual brief for a new surface |
| Impeccable | Ongoing design quality | Shape, critique, audit, and polish an existing product over time |
| UI/UX Pro Max | Design retrieval | Search a large local knowledge base for styles, systems, and stack guidance |

If you are using GPT-5.6, the lean official skill is enough more often than it used to be. Impeccable still wins when consistency, review, and mechanical quality controls matter. UI/UX Pro Max is most useful as a reference engine, not as an unquestioned art director.

That conclusion comes from the current repositories and their issue trackers—not from comparing marketplace descriptions.

## The Official Frontend Design Skill Is a Design Brief

At the repository snapshot reviewed for this article, Anthropic's `frontend-design/SKILL.md`

is 55 lines. It has no script, dataset, hook, command suite, or persistent project format.

Its job is to change the model's taste and process.

The skill asks the agent to behave like a design lead, ground the visual world in the subject, take one justified aesthetic risk, make typography carry personality, and use structure only when it encodes real information. It also identifies several current AI defaults—cream editorial layouts, dark pages with one acid accent, and broadsheet treatments—and tells the model not to spend an unconstrained brief on a saturated pattern.

Its process is compact:

- Create a short design plan.
- Name a color system, type roles, layout concept, and signature element.
- Critique that plan against the brief.
- Revise anything generic.
- Build and critique the result again.

That is art direction, not a design system product.

### Where it wins

Use the official skill when:

- the surface is new;
- the brief is expressive but incomplete;
- you want the model to explore rather than retrieve a preset;
- there is no need for a durable cross-page design contract;
- you want minimal context overhead;
- the task is one page or one focused component.

The skill leaves room for model judgment. On a weaker model, that can produce uneven results. On a strong design model, the freedom is the point.

### Where it stops

Anthropic issue #1008 proposes adding support for a persistent `DESIGN.md`

. The issue's premise is accurate for the current source: the skill works well for one-shot output, but it does not itself preserve a design contract across pages, sessions, or agents.

Another discussion, issue #272, distinguishes `frontend-design`

from `web-artifacts-builder`

. The former is framework-agnostic design philosophy; the latter is a build and packaging pipeline. This is an important boundary. The official skill does not become a tooling system merely because it can influence production code.

## Impeccable Is a Design Quality Operating System

Impeccable's own README says it started from Anthropic's frontend-design. It has since become a different category of tool.

The current repository presents:

- one routed skill;
- 23 design commands;
- persistent
`PRODUCT.md`

and`DESIGN.md`

context; - surface-specific modes for persuasion, operation, reading, and experience;
- live browser variant iteration;
- provider hooks;
- a CLI with 60 deterministic detector rules;
- separate playbooks for shaping, critique, audit, typography, layout, motion, accessibility, performance, responsive behavior, and production hardening.

The main skill is a router. A request such as `polish checkout`

, `typeset docs`

, or `harden onboarding`

loads a focused reference rather than injecting the entire system every time.

This means Impeccable does not merely ask the model to have better taste. It gives the human and model a shared design vocabulary, stores decisions, and creates repeated quality passes around real code.

### Where it wins

Use Impeccable when:

- the product already exists;
- visual identity must be preserved across changes;
- multiple pages or sessions must share context;
- you need separate critique and technical audit passes;
- accessibility, responsive behavior, i18n, and edge cases matter;
- the team wants repeatable commands such as
`bolder`

,`quieter`

,`distill`

, or`polish`

; - deterministic detection belongs in hooks or CI;
- visual iteration must happen against the rendered interface.

For brownfield product UI, this is the strongest default of the three.

### Its strength creates its cost

Impeccable requires setup, local project artifacts, command routing, scripts, hooks, and versioned detector behavior. That surface area creates failure modes the official skill cannot have.

Issue #149 reports typography and layout passes missing mechanically detectable off-system values. The maintainer's response is instructive: deterministic detection should catch hard facts, but the model must still perform a full design judgment pass rather than declaring victory because every lint rule is green. That is the correct architecture, and also a warning against treating “60 rules” as a proxy for taste.

Issue #367 documents hooks failing to load a nested app's `DESIGN.md`

in a monorepo. A persistent design system is valuable only when context resolution is correct.

Issue #375 questions the cost of a long skill description injected into every session, including backend work. The skill uses progressive references to manage its body, but discovery metadata still has an always-loaded cost.

These are not reasons to avoid Impeccable. They show what you are buying: more guarantees, more state, and more machinery.

## UI/UX Pro Max Is a Searchable Design Encyclopedia

UI/UX Pro Max takes a third approach. Its core is a local search engine and a set of CSV datasets.

The current `SKILL.md`

declares:

- 84 styles;
- 192 color palettes;
- 74 typography pairings;
- 192 product types;
- roughly 100 UX guidelines;
- icon and motion references;
- 25 chart types;
- guidance for 22 technology stacks.

For a new project, the skill requires a `--design-system`

search. Its Python script uses product, style, color, landing-page, typography, and reasoning data to return a proposed pattern, palette, type pairing, effects, and anti-patterns. It can persist the result as a master system plus page overrides. It also exposes variance, motion, and density dials.

This is retrieval augmented design guidance. Instead of asking the model to remember every mobile touch target, chart convention, product archetype, or framework-specific recommendation, it searches a curated local corpus.

### Where it wins

Use UI/UX Pro Max when:

- the user does not yet have design vocabulary;
- the team wants several concrete style or palette candidates;
- the product sits in an unfamiliar industry;
- the implementation stack is unfamiliar;
- the task needs chart, native mobile, or framework-specific guidance;
- you want a machine-readable initial design-system proposal;
- a fast local lookup is more useful than another open-ended brainstorm.

It is particularly helpful for breadth. Neither the official skill nor Impeccable is primarily a catalog of 192 product patterns and 22 stack guides.

### Retrieval is not synthesis

Large option spaces can produce internally inconsistent recommendations.

UI/UX Pro Max issue #428 reproduces a design-system search that returns a dark style, a light palette, and an anti-pattern warning against dark mode in the same output. The maintainer triage accepts the root problem: style, palette, and anti-pattern retrieval can resolve independently.

Issue #263 provides before-and-after screenshots where the skill produced a chaotic, text-heavy interface that buried important content below the first viewport. Maintainer responses accept this as an information-hierarchy failure, not merely a taste disagreement.

The repository does support brownfield work, but issue #140 describes the workflow as telling the model about the existing app and applying recommendations incrementally. That is lighter than Impeccable's project-context and surface-brief system. A separate question about an existing design system, issue #245, ends after the user discovers the `--design-system`

flag; it does not demonstrate an extraction-and-preservation workflow comparable to Impeccable.

The right mental model is: UI/UX Pro Max generates evidence and candidates. The model and human still have to resolve contradictions and commit to one coherent direction.

## How GPT-5.6 Changes the Comparison

OpenAI's GPT-5.6 announcement claims a step change in design judgment: better results from high-level direction and stronger ability to inspect and refine rendered interfaces. Partner evaluations cited by OpenAI report improved frontend quality and fewer steps or tool calls compared with GPT-5.5. These are release and partner claims, not an independent head-to-head test of these three skills. See the GPT-5.6 release.

Still, the capability shift has a clear architectural consequence.

### The official skill becomes more competitive

When the model already has strong visual judgment, a concise art-direction prompt can outperform a larger catalog simply by preserving coherence. GPT-5.6 needs fewer fallback rules to create hierarchy, typography, responsive behavior, and a memorable signature.

For greenfield work, start lean more often.

### Impeccable's non-model advantages remain

Better taste does not replace:

- a persistent product brief;
- a shared
`DESIGN.md`

; - command-specific review passes;
- deterministic contrast or anti-pattern checks;
- browser evidence;
- hooks;
- consistency across agents and sessions.

GPT-5.6 makes Impeccable's creative instructions less necessary in isolation. It does not make the operating system unnecessary.

### UI/UX Pro Max shifts toward a lookup role

A frontier model needs fewer generic style recipes. It still benefits from retrieving facts outside its active context: stack details, chart choices, product conventions, accessibility checks, and a broad candidate set.

Use UI/UX Pro Max to expand or verify the option space. Do not let a high-ranked row become the design merely because it was retrieved.

## Scenario-by-Scenario Recommendations

### A one-off marketing page

**Choose:** Anthropic frontend-design.

Why: the task benefits from a strong point of view and low process overhead. Give GPT-5.6 the real product, audience, page job, content, and constraints. Let the skill produce one coherent direction.

Escalate to Impeccable if the page must join an existing brand system or go through formal audit and polish passes.

### A mature SaaS dashboard

**Choose:** Impeccable.

Why: consistency, information density, states, responsive behavior, accessibility, and error handling matter more than inventing a visual world from scratch. `document`

, `shape`

, `critique`

, `audit`

, `harden`

, and `polish`

map directly onto brownfield work.

Use UI/UX Pro Max only for targeted research, such as chart selection or an unfamiliar framework.

### A product in an unfamiliar industry

**Choose:** UI/UX Pro Max first, then a single synthesis layer.

Why: the searchable product and style corpus can surface patterns the team would not name unaided. Generate candidates, inspect the source matches, reject contradictions, and record the approved result.

Then use either the official skill for a focused build or Impeccable for a persistent system. Do not keep all retrieved candidates active during implementation.

### A quick component redesign

**Choose:** official frontend-design for a new isolated component; Impeccable for a component inside an established system.

The dividing line is not component size. It is whether the surrounding product is the source of truth.

### Accessibility and production readiness

**Choose:** Impeccable.

UI/UX Pro Max has a broad priority checklist, and the official skill names a quality floor. Impeccable is the one built around dedicated audit, hardening, deterministic detection, and rendered verification.

No skill replaces real accessibility testing, keyboard testing, or browser inspection.

### Native mobile or a less familiar stack

**Choose:** UI/UX Pro Max for stack retrieval; consider Impeccable for the continuing product workflow.

Both projects now cover native concerns, but their strengths differ. UI/UX Pro Max provides explicit per-stack tables. Impeccable provides context, native playbooks, and repeated quality commands.

## Should You Run All Three?

No.

All three contain opinions about typography, color, layout, motion, accessibility, and AI-generated design defaults. Loading them as equal authorities can create a larger prompt with no clear creative director.

Use a pipeline with explicit roles:

```
Optional research:
UI/UX Pro Max → candidate patterns, references, stack constraints
One source of visual direction:
Anthropic frontend-design OR Impeccable
Durable project truth:
approved tokens, components, PRODUCT.md / DESIGN.md / existing code
Verification:
rendered inspection + accessibility/performance checks
```


For a new product, UI/UX Pro Max can help generate candidates and Impeccable can persist the selected direction. For a one-off page, the official skill may be the only design layer needed. For an existing product, Impeccable should read the product's actual design system before any external style catalog is allowed to influence it.

The key is to promote one artifact to source of truth. Search results are inputs. Skill instructions are process. The approved design system and working interface are the product.

## The Best Default on GPT-5.6

If forced to choose one default for every frontend task, there is no honest winner. The task distribution matters too much.

A better default policy is:

**Greenfield, expressive, bounded:**Anthropic frontend-design.**Brownfield, multi-page, production:**Impeccable.**Research-heavy, unfamiliar domain or stack:**UI/UX Pro Max as a lookup layer.

GPT-5.6 pushes the first boundary outward. More greenfield tasks can begin with the lean official skill because the model brings better native design judgment.

It does not erase the other two. Impeccable exists for continuity and quality control. UI/UX Pro Max exists for retrieval breadth. Those are system properties, not model IQ.

Choose the smallest design system that preserves coherence:

- a brief when a brief is enough;
- an operating system when the product must evolve;
- an encyclopedia when the team first needs to learn the territory.