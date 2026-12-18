# easyhae

**English** · [한국어](README.ko.md)

A [Claude Code](https://claude.com/claude-code) skill that turns a pile of material into **one HTML page a specific reader can understand on the first read**, then scores the page and revises it until it passes.

Say "이해하기 쉽게 설명해줘", "explain this simply", "ELI5", or "make an explainer", point it at files, folders, URLs, or pasted text, and it builds the page.

> *easyhae* comes from Korean 쉽게 해 ("make it easy").

## What the page looks like

- **Conclusion first.** The title is the takeaway sentence, a TL;DR box sits on top, and every heading is a statement you can skim as the story.
- **The right form for each piece**: prose for reasons, numbered lists for steps, tables for exact values, charts for trends, diagrams for structure.
- **Light and dark themes**, switched with an icon button at the top right. The choice is remembered.
- **Light interactivity that serves a reader intent**: term tooltips, linked highlight across text, diagram, and table, step-through diagrams, sortable and filterable tables, and a basic/expert toggle.
- **What-if simulators when one picture isn't enough**: when a result depends on inputs or conditions ("what if the hit rate drops to 50%?"), the page gets a small simulator with 1–3 controls, a live result with a sentence explaining it, and a table of key cases. The table keeps the page readable in print and doubles as a self-check against the model. For processes where each step changes what the system looks like, a step simulator puts the step list (controller) next to a preview that redraws at each step.
- **Readable without clicking.** The takeaway, the key numbers, and the main structure are visible statically and survive printing.

## Choosing the reader

The page adapts its wording and explanations to the reader. Name the reader in plain words in your request; if you don't, the page is written for **everyone**.

| Axis | Options | What changes |
|---|---|---|
| Age | child · teen · adult (default) · senior | Sentence length, vocabulary and loanwords, tone, example domain, text and button size |
| Role | general (default) · CEO / executives · planner (PM) · developer · any other role | What leads the page, which terms count as known and which get translated, level of detail, favored charts and diagrams |

Both axes combine, e.g. "60대 대표님 보고용" → senior + CEO. Examples:

- *"우리 부모님도 알게 설명해줘"* → senior: short sentences, no unexplained English acronyms, larger text
- *"대표님 보고용으로 정리해줘"* → CEO: decision, cost, and risk first; tech turned into business impact
- *"신입 개발자용으로 풀어줘"* → developer: engineering terms used as-is, code and diagrams, opens in expert mode
- *"디자이너에게 설명해줘"* → other role: the skill builds a profile (what they need, their vocabulary, examples from their work)

The scoring pass grades against the chosen profile, and `lint` applies that profile's sentence-length limit. Profiles live in [`easyhae/references/audience.md`](easyhae/references/audience.md).

## How it works

The skill follows nine steps in three groups:

| Group | Steps |
|---|---|
| Understand | 1. Gather the material · 2. Pin down reader, purpose, and the one-sentence takeaway · 3. Diagnose what makes it hard for that reader |
| Design | 4. Choose the order by purpose · 5. Choose the form for each chunk · 6. Add only the interactions that serve a reader intent |
| Build & check | 7. Build from the template · 8. Score and revise (up to 3 rounds) · 9. Report |

### Scoring loop

Each version is scored on 12 items (A–L), 0/1/2 each, with quoted evidence:

> A takeaway · B order · C load · D sentences · E examples & analogies · F form fit · G tables · H charts · I diagrams · J interactivity · K accuracy · L rendering & accessibility

Items are weighted by the page's purpose, and each purpose has a pass threshold:

| Purpose | Threshold | Heavier items |
|---|---:|---|
| decision | 85 | A ×3, B ×2, F ×2 |
| teach | 85 | E ×3, B, D, I ×2 |
| howto | 85 | B ×3, C, D ×2 |
| incident | 85 | K ×3, A, B ×2 |
| compare | 85 | G ×3, A, F ×2 |
| status | 80 | A, G, H ×2 |
| persuade | 80 | A, B, E ×2 |
| reference | 75 | C, F, G ×2 |

Three gates fail the page regardless of score: accuracy must be 2, the takeaway must score at least 1, and the page must render (L ≥ 1).

If a version fails, the skill fixes up to three of the items that lost the most points, then re-scores every item from scratch. It stops after three revisions and ships the best version, reporting what still holds it back.

`scripts/easyhae_eval.py` does the mechanical part:

```sh
python3 easyhae/scripts/easyhae_eval.py lint page.html     # missing TL;DR, label-style headings, long sentences, translationese, chart spec errors, wide diagrams…
python3 easyhae/scripts/easyhae_eval.py score scores.json  # weighted score, gates, pass/fail, what to fix next
```

## Libraries

The template loads three pinned libraries from jsDelivr, chosen for small size and good interaction:

| Use | Library | Size (gzip) |
|---|---|---|
| Charts | Chart.js 4.6.3 | ~73 KB |
| Diagrams | Mermaid 13.0.0 (ESM, loaded only when the page has a diagram) | ~33 KB entry + lazy chunks |
| Tables | simple-datatables 10.4.0 | ~26 KB |

Colors use [Radix Colors](https://www.radix-ui.com/colors) (slate + blue) for the interface. Data colors come from the Okabe-Ito and Paul Tol palettes, adjusted per theme so every hue keeps enough contrast on both backgrounds.

Because of the CDN libraries, the page needs network access on first open.

## Install

The skill is the `easyhae/` folder. It follows the open [Agent Skills](https://agentskills.io) format (a folder with a `SKILL.md` whose frontmatter has `name` and `description`), so the same folder works in every agent below. Nothing else in this repo is needed at runtime.

Requirements: `python3` (standard library only) for the scoring script, and network access when a generated page is opened (it loads Chart.js, Mermaid, and simple-datatables from jsDelivr).

In Claude Code you can install straight from GitHub (next section). For every other install, get the folder first:

```sh
git clone https://github.com/drawhale/easyhae.git
cd easyhae
```

Then copy it (`cp -r`) or link it (`ln -s`, so `git pull` updates the skill) into your agent's skills directory.

### Claude Code

**From GitHub (recommended).** This repo is a Claude Code plugin marketplace, so no clone is needed. In a Claude Code session:

```
/plugin marketplace add drawhale/easyhae
/plugin install easyhae@easyhae
```

On Claude Code 2.1.275 or later this works in one step: `/plugin install easyhae --marketplace drawhale/easyhae`. From a shell, use `claude plugin marketplace add drawhale/easyhae` and `claude plugin install easyhae@easyhae` (add `--scope project` to share it through the project's settings).

Plugin skills are namespaced, so call it directly with `/easyhae:easyhae`, or just ask in plain words. To update, run `claude plugin update easyhae@easyhae` or use `/plugin` → Installed. Third-party marketplaces don't auto-update by default.

**Manual install.** Copy or link the folder instead:

```sh
# for you, in every project
mkdir -p ~/.claude/skills && ln -s "$(pwd)/easyhae" ~/.claude/skills/easyhae
# or for one project only (commit it to share with the team)
mkdir -p .claude/skills && cp -r easyhae .claude/skills/easyhae
```

Start a new session. Ask *"이 폴더 내용을 이해하기 쉽게 설명해줘"* or *"explain this RFC simply for a new frontend dev"*, or call it directly with `/easyhae` (manual install) or `/easyhae:easyhae` (plugin install).

### Claude apps (claude.ai, Claude Desktop)

Zip the folder so `easyhae/` is at the top level of the archive, then upload it under **Settings → Capabilities → Skills**. Code execution must be on for the scoring script to run.

```sh
zip -r easyhae.zip easyhae
```

### Other agents

| Agent | Personal (all projects) | One project |
|---|---|---|
| OpenAI Codex | `~/.agents/skills/easyhae` (older versions: `~/.codex/skills/easyhae`) | `.agents/skills/easyhae` |
| Gemini CLI | `~/.gemini/skills/easyhae` | `.gemini/skills/easyhae` or `.agents/skills/easyhae` |
| GitHub Copilot | `~/.copilot/skills/easyhae` | `.github/skills/easyhae` |
| Cursor | `~/.cursor/skills/easyhae` | `.cursor/skills/easyhae` |
| OpenCode | `~/.agents/skills/easyhae` | `.agents/skills/easyhae` |

Example for Codex:

```sh
mkdir -p ~/.agents/skills && ln -s "$(pwd)/easyhae" ~/.agents/skills/easyhae
```

Gemini CLI can also link it for you with `gemini skills link ./easyhae`. On versions where skills are still experimental, enable them in settings first.

Skill paths change between agent releases. The table reflects the agents' docs as of December 2026; if the skill doesn't show up, check your agent's documentation for its current skills directory.

### Agents without skill support

Put the folder anywhere in the project and point the agent's instruction file (`AGENTS.md`, `.cursorrules`, `CLAUDE.md`, and so on) at it:

```md
When I ask to explain something simply or make it easy to understand,
read `easyhae/SKILL.md` and follow its workflow. Paths in it are relative to `easyhae/`.
```

### Using it

Point the agent at your material (files, folders, URLs, pasted text) and ask in plain words: "이해하기 쉽게 설명해줘", "한눈에 보이게 정리해줘", "explain this simply", "ELI5", "make an explainer". Pages are saved to your Downloads folder as `~/Downloads/easyhae/<slug>-<reader>.html` (e.g. `dns-general.html`, `redis-cache-ceo.html`). If that folder doesn't exist or the agent can't write there (sandbox, remote session), the page goes to `./easyhae-output/` in the working directory instead, and the final message says so. Name a path in your request to save elsewhere. The reader appears only in the file name, not on the page. External sources (web pages, papers, public docs) go in a final section (local files and pasted material are not listed), and the final message includes the score log.

### Viewing the page

Open the HTML in a browser. If it looks unstyled (invisible text, black diagrams, tables without borders), the viewer is probably blocking inline styles and scripts with a Content Security Policy. Serve it over HTTP instead:

```sh
cd ~/Downloads/easyhae && python3 -m http.server 8000   # or the folder the page was saved in
```

## Repository layout

```
.claude-plugin/
  marketplace.json       Claude Code plugin marketplace (one plugin: easyhae/)
easyhae/                 the skill
  SKILL.md               workflow (9 steps)
  references/            reader profiles (audience) and rules per form: principles, text, table, chart, diagram, interactive, rubric
  assets/template.html   themed page template (CSS, JS, library loading)
  scripts/easyhae_eval.py  lint + score
  evals/evals.json       test prompts
```

## Background

The rules draw on cognitive load theory, Mayer's multimedia principles, the pyramid principle / BLUF / SCQA, the given–new contract, Cleveland & McGill's graphical perception ranking, Moody's *Physics of Notations*, and Yi et al.'s interaction intents.
