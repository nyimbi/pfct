<!-- docs-qa: ignore-file TY001 TY002 -->
<!-- Dashes sit inside verbatim quoted source text, which RESEARCH.md section 4 requires unaltered. -->
# shadcn/ui Skills documentation

- locator-scope: archived extract for src-uiux-q1-shadcn-skills
- url: https://ui.shadcn.com/docs/skills.md
- fetched: 2026-12-11
- tier: T2 | kind: oss | credibility: 0.7 | publisher_sells: false
- sha256: 8ad2b7746b8e8be30d0a04f287643cc93f1c43fe4ed33624225c79dc9191ff1c
- raw: docs/research/sources/raw/src-uiux-q1-shadcn-skills.md | markdown: docs/research/sources/md/src-uiux-q1-shadcn-skills.md

## Passage 1
- locator: "intro, paragraph after examples"

> The skill reads your project's `components.json` and provides the assistant with your framework, aliases, installed components, icon library, and base library so it can generate correct code on the first try.

## Passage 2
- locator: ""## How It Works", steps 1 to 4"

> 1. **Project detection** — The skill activates when it finds a `components.json` file in your project.
> 2. **Context injection** — It runs `shadcn info --json` to read your project configuration and injects the result into the assistant's context.
> 3. **Pattern enforcement** — The assistant follows shadcn/ui composition rules: using `FieldGroup` for forms, `ToggleGroup` for option sets, semantic colors, and correct base-specific APIs.
> 4. **Component discovery** — The assistant uses `shadcn docs`, `shadcn search`, or MCP tools to find components and their documentation before generating code.

## Claim

The official shadcn skill is a context injector for a component library: it reads project configuration and enforces composition rules, with no design judgement.

## Stop

Describes the skill, not its effect on output quality.

## Conversion

raw file is markdown; copied unchanged; quotes are verbatim from that conversion.
