---
name: easyhae
description: Turns gathered material (notes, docs, code, data, URLs, conversation) into a single themed HTML page (light/dark, Chart.js charts, Mermaid diagrams, sortable tables, what-if simulators) that a person can understand quickly — conclusion first, right ordering, and the right form for each piece (prose, list, table, chart, diagram), with light interactivity. Use this skill whenever the user asks to make something easy to understand or digestible, e.g. "이해하기 쉽게 설명해줘", "쉽게 풀어서 설명해줘", "알기 쉽게 정리해줘", "한눈에 보이게 정리해줘", "비전공자도 알게 설명해줘", "초보자용으로 풀어줘", "부모님도 알게 설명해줘", "대표님 보고용으로 쉽게 정리해줘", "개발자용으로 풀어줘", "explain this simply", "make this easy to understand", "ELI5", "make an explainer", or when they hand over a pile of material and want a clear explainer, overview, onboarding page, or visual summary of it — even if they don't mention HTML.
---

# easyhae — make it easy to understand

Turn raw material into one HTML page that a specific reader can understand on the first read.

The research behind every rule here lives in `references/`. This file is the workflow; read a reference when the step tells you to, not all of them up front.

## Core idea

A thing is easy to understand when the reader has to **hold little in mind at once** and **already has a hook to hang each new piece on**. Every decision below serves one of three moves:

1. **Reduce load** — about 4 chunks per unit, remove anything that does not serve the message.
2. **Give the hook first** — conclusion, big picture, and the familiar before the new and the detailed.
3. **Match the form to the shape of the content** — sequence → numbered steps, hierarchy → tree, comparison → table, trend → chart, relationships → diagram.

## Workflow

### 1. Gather the material

Collect everything the user pointed at: files, folders, URLs, code, pasted text, earlier conversation. Read it fully enough to explain it yourself. If you cannot explain the core in one sentence after reading, you have not understood it yet — keep reading or ask.

If the material is missing something the explanation needs (a number, a step, a definition), note it as a gap. Do not invent it. Mark it in the page as unknown, or ask the user if it is central.

### 2. Pin down reader, purpose, takeaway

Write these four lines for yourself before designing anything:

- **Reader (audience)**: who, and what they already know. Read `references/audience.md` and set two axes:
  - **Age** decides *how* it is said: `child`, `teen`, `adult`, `senior`.
  - **Role** decides *what* is said and which terms count as known: `general`, `ceo`, `planner`, `developer`, or any other role (build its profile with audience.md §4).
  - **Default when the user names no reader: `adult` + `general`, i.e. everyone.** Define every term a newspaper reader wouldn't know and use everyday examples.
  - Write down the profile's settings (known terms, what to lead with, example domain, sentence limit, tone). Steps 3–8 follow them.
- **Purpose**: what the reader should be able to *do or decide* after reading (decide / follow steps / understand a concept / compare options / see status / find their own case).
- **Takeaway**: the whole page in one sentence. This becomes the page title.
- **Language**: write the page in the user's language (Korean request → Korean page), even though this skill is written in English.

Don't write the reader into the page. Put a short reader tag in the file name instead (step 7), and set `<html data-audience="…">` when the profile has a template setting (audience.md §5).

Ask the user only if the reader or purpose is genuinely ambiguous and would change the page substantially. Otherwise pick sensible defaults and state them in your final message.

### 3. Diagnose what makes this hard

Look at the material from the reader's side and list the specific obstacles. Common ones:

| Obstacle | Fix |
|---|---|
| Jargon and acronyms | Define at first use; glossary tooltip |
| Many interacting parts | Big-picture diagram first, then one part at a time |
| No prior schema | Analogy or concrete example before the abstract rule |
| Missing causal links | State the "because / so" steps explicitly |
| Buried conclusion | Move it to the top |
| Too many numbers | Table or chart; add a comparison baseline |
| Expert writing for experts | Add the steps the writer skipped (curse of knowledge) |

See `references/principles.md` §1 for the full diagnosis table.

### 4. Choose the order

Pick the sequence by purpose. The default for almost everything is **conclusion → why it matters → structure → details**.

| Purpose | Order |
|---|---|
| Get a decision | Conclusion & ask → options compared → evidence → risks → details |
| Report status | One-line status → changes & issues → next actions → detailed numbers |
| Teach a concept | Why you need it → big picture → concrete example → principle → exceptions |
| Guide a task | Goal & result → prerequisites → numbered steps (one action each) → how to check → troubleshooting |
| Persuade | Relatable situation → problem → solution → evidence → objections → call to action |
| Incident report | Impact → current state → timeline → cause → prevention |
| Compare | Criteria → comparison table → recommendation → per-criterion detail |

Within the text: define a term right before its first use, keep one ordering logic per level (time *or* importance *or* structure), and put the known before the new. Details: `references/principles.md` §3.

### 5. Choose the form for each chunk

Break the content into chunks, then pick a form by the *shape* of each chunk:

| Content shape | Form | Read |
|---|---|---|
| Argument, reasons, conditions | Short prose paragraphs | `references/text.md` |
| Ordered steps | Numbered list | `references/text.md` |
| A short linear process (3–5 steps) where who does each step matters | Step line | `references/diagram.md` §"No diagram needed" |
| Unordered items (3–7) | Bullet list | `references/text.md` |
| Exact values, many attributes | Table | `references/table.md` |
| How the state of several items changes across a few ordered steps | State grid | `references/table.md` §8.1 |
| Trend, ranking, distribution, share | Chart | `references/chart.md` |
| Structure, flow, relationships, states | Diagram | `references/diagram.md` |
| One headline number | KPI tile with a baseline ("+12% vs last month") | `references/chart.md` §2.12 |
| Behavior that changes with inputs or conditions ("what if the rate doubles?", "what happens when X fails?") and that one static picture can't show | Simulator: a few controls, a live result, and a scenario table | `references/interactive.md` §9 |
| A process where each step changes the state of things (what is where, what holds what) and seeing that change is the point | Step simulator: a step list (controller) beside a stage (preview) that redraws per step | `references/interactive.md` §9.5 |

Read the reference file for each form you actually use. They contain the rules that make each form work (e.g. bar charts start at zero; tables put compared numbers in a column; diagrams label arrows with verbs).

Not everything needs a visual. A linear A → B → C is a numbered list, not a diagram. Two numbers are a sentence, not a table. Use a visual when it removes work the reader would otherwise do in their head.

### 6. Decide the interactivity

The page must work **fully static**: the takeaway, the key numbers, and the main structure are visible without clicking or hovering, and survive printing or a screenshot. Most readers never hover or click.

Then add interaction only where it serves a reader intent: find their own case (filter, search), check an exact value (tooltip), dig deeper (expand, drill-down), follow connections (hover-highlight), step through a process, try "what if" (simulator). If you cannot name the intent, leave the interaction out.

Read `references/interactive.md` for per-form behaviors and anti-patterns.

### 7. Build the HTML

Start from `assets/template.html`. Copy it, keep everything in `<head>` and the final `<script>`, and replace the demo content inside `.page-body`. Set `<html lang>` to the page language so the controls are labeled in it.

The template ships the visual system, so don't restyle it per page:

- **Light/dark theme** with a toggle at the top right. It follows the OS by default and remembers the reader's choice.
- **Colors**: Radix Colors slate/blue for the UI (text contrast 5.8–16:1 in both themes). Data colors `--c1…--c4` are Okabe-Ito/Tol hues tuned per theme so each stays ≥ 3:1 on its background.
- **Three pinned libraries from jsDelivr**:
  - Chart.js 4.6.3 for charts.
  - Mermaid 13.0.0 for diagrams, loaded only when the page has one.
  - simple-datatables 10.4.0 for table sort and search.

  Text, tables, and the Mermaid source stay readable if a library fails to load (e.g. offline). Only the enhancements drop.

| Need | Markup |
|---|---|
| Chart | `<figure>` with `.fig-title` (the conclusion), `<div class="chart-box"><canvas data-chart></canvas></div>`, a `<script type="application/json" class="chart-spec">` (schema below), and a `<details class="chart-data">` holding the same numbers as a table |
| Diagram | `<figure>` with `<pre class="mermaid">` Mermaid source. Optional JSON attributes keyed by node id: `data-links` (→ `data-link`), `data-tips` (tooltips), `data-steps` (step numbers). Mark the key node with `classDef accent stroke-width:2px` + `class X accent` |
| Sortable / searchable table | `<table class="data" data-sortable data-filter>` with a `<caption>` stating the conclusion; numeric `th`/`td` get `class="num"`; the key row gets `class="highlight"` |
| Comparison table (options as columns) | `<table class="data compare pick">`: criteria in the first column, candidates in the middle, the chosen option in the last column (`pick` highlights it; leave `pick` off for an open comparison with no recommendation). On narrow screens the first and last columns stay fixed and only the candidates scroll; the caption is moved above the table so it doesn't scroll away. Mark a cell `data-eval="pro"` or `data-eval="con"` when one option clearly wins or loses on that row; leave ties unmarked. The template then adds Pros / Cons toggles at the right end of the caption line, off by default: the table stays plain until a reader asks to see the trade-offs |
| State grid (items × steps) | `<table class="data states">`: one row per item with `<th scope="row">`, one column per step in order (points in time, stages, versions, scenarios). Each cell holds a word or two naming the item's state at that step; mark it with `data-state`: `key` (the state the takeaway is about, accent, use sparingly), `on` (active or in progress, gray), `partial` (partly there, pending, or not yet visible, dashed outline), `risk` (a problem or blocked, vermillion). Each chip is a ring in its state color around a pale fill of the same color. A cell with no state shows `—`. When comparing options, give each option its own grid with the same rows and columns |
| Step line (short linear process) | `<ol class="stepline">` with one `<li>` per step: `<span class="who">` (who does it), `<b>` (what happens), `<p>` (the result, one or two lines). Add `data-kind="auto"` to steps of a second kind, such as automatic or system steps; the dot fills with the accent and the `.who` text says the kind, so the fill is never the only cue. Horizontal on wide screens, vertical on phones. Use 3–5 steps; longer or branching processes are a numbered list or a diagram |
| Glossary tooltip | `<span class="term" tabindex="0" data-def="definition">term</span>` |
| Linked highlight | Same `data-link="key"` on text spans, table rows, and (via `data-links`) diagram nodes |
| Basic / expert toggle | Wrap expert-only content in `data-level="expert"` |
| Step-through | `<figure class="stepper">` containing a Mermaid diagram with `data-steps` (or any elements with `data-step`), plus `.stepper-caption` with `<p data-step="n">` captions |
| KPI tiles | `.kpis > .kpi` with `.k-label`, `.k-value`, `.k-delta.good` / `.k-delta.bad` |
| Callouts | `.callout.example` / `.callout.analogy` / `.callout.warn`, each with `<span class="label">` |
| Sources (last section) | `<section class="sources"><h2 id="sources">출처</h2><ol><li id="src-1">…</li></ol></section>`; cite with `<sup><a href="#src-1">1</a></sup>` |
| Simulator | `<figure class="sim" id="sim-…">` with `.sim-body` > `.sim-controls` (inputs with `data-sim="key"`, optional `data-unit`, `<output data-sim-show="key">` beside each; `data-sim-play="ms"` on one range adds a Play button) and `.sim-result` (`[data-sim-out="key"]` text, `.sim-meter > [data-sim-bar="key"]` width 0–100). Below it a `table.data` (no `data-sortable`) whose rows are `<tr data-sim-preset='{"key":value}'>` with `[data-sim-expect="key"]` cells. Register the model right after the figure: `<script>(window.easyhaeSims = window.easyhaeSims \|\| []).push(["sim-…", function (v) { return {key: …}; }]);</script>` |
| Step simulator | `<figure class="sim sim-steps" id="sim-…">` (optional `data-sim-play="ms"`, `data-start="n"`) (optional `data-layout="top|side"`; default: a step bar above the stage for ≤5 steps, the list beside a sticky stage for more) with `.sim-body` > `.sim-controls` holding `<ol class="sim-steplist">` (one `<li>` per step: `<b>Short label</b>` then one sentence on what happens) and `.sim-stage` holding the preview (e.g. `.sim-scene > .sim-node > b + …`, or inline SVG). Inside a node, use the part that matches the content's shape: `.sim-token` for a single value; `<ol class="sim-track">` for a fixed sequence of states (each `<li data-sim-hot="n">` is the current state at step n; earlier ones show as passed); `<ul class="sim-checklist">` for items that get ticked (`<li data-sim-done="3-">`; a count and progress bar are added); `.sim-msg` (`.sim-msg-from`, lines, `.sim-msg-meta`) for a chat or notification message. In the stage, `data-sim-at` shows an element only at those steps and `data-sim-hot` marks the box the step is about (use sparingly; what changed is marked automatically): `2`, `2-3`, `2-` (from 2), `-2` (up to 2), `1,3`. Give the elements that stand for **one object** across steps the same `data-sim-key` (e.g. a request token in Browser at step 1 and in Server at step 2): the template glides it from its old place to the new one, or morphs it in place when only its label changes. Previous/Next, a step counter, and Start over are added automatically. A compute function is optional (`v.step`) for values that change per step |
| Collapsible detail, TOC | `<details><summary>`; the TOC is automatic from `main h2[id]`, using `data-toc="Short label"` when present |

**Chart spec** (the template maps it to Chart.js with theme colors, direct value labels, and themed tooltips):

```json
{"type": "bar | line | doughnut | scatter", "labels": ["A", "B"],
 "series": [{"name": "Revenue", "data": [12, 30], "color": "c1 | c2 | c3 | c4 | accent | muted (optional)"}],
 "horizontal": false, "highlight": "B", "unit": "%", "stacked": false,
 "yMin": 0, "yMax": 100, "threshold": {"value": 85, "label": "Target 85"}, "valueLabels": true}
```

- `highlight` takes a label (one-series bar) or a series name (line). It colors that one in the accent and the rest gray.
- Bars always start at zero.
- Line charts with several series get direct end labels instead of a legend.
- A histogram is a vertical bar chart whose `labels` are the bins in order ("0–1 h", "1–2 h", …), one series, no `highlight` unless one bin is the point.
- Scatter: no `labels`; each series' `data` holds points as `[x, y]`, `[x, y, "label"]` or `{"x": 120, "y": 3, "label": "FR-12"}`. Add `"xLabel"`, `"yLabel"` (axis names, required in practice), optional `"xUnit"`, `"xMin"`, `"xMax"`. A point with a `label` is labelled on the chart, so label only the outliers or points the text talks about; `highlight` names one such label (or a series) to color it with the accent.

**Mermaid rules** (read `references/diagram.md` §5):
- Use `flowchart TD` (top-down) when a diagram has more than ~4 nodes or long labels. Wide `LR` diagrams shrink their text on narrow screens.
- Keep node ids simple (`A`, `cache`) so `data-links` / `data-steps` can reference them.
- Put verbs on edges (`A -->|calls| B`).

Rules for the build:

- **Simulators**: use one only when the point is how a result *changes* (step 5). Keep 1–3 inputs; the default values show the common case; the result box includes one sentence saying what the number means (`data-sim-out="note"`). The scenario table is required: it is what a printout or a reader who never touches the slider sees, and it is a self-check. The template compares every `data-sim-expect` cell with the function's output and logs a console error on any mismatch, so check the console in step 8. The function must be pure arithmetic on `v` (no network, no randomness, no DOM access). Return `link: "key"` to drive the linked highlight and `chart: {series: [{data: […]}]}` to redraw a chart inside the same figure. The registration `<script>` is the one piece of page JS allowed.
- **Step simulator vs. step-through diagram**: the step-through (`figure.stepper`) shows *where* in a flow you are, on one fixed diagram. The step simulator shows *what the system looks like* after each step: things appear, move, fill, or empty. Use it only when that change of state is what the reader needs to see. Keep 3–7 steps; every `<li>` must make sense on its own, because the list is what a printout shows. Don't put `data-link` on stage elements (linked highlight dims the rest of the stage).
- **Use only the template's libraries.** Don't add other external scripts, fonts, or styles; each one is another thing that can fail to load.
- **Don't patch the template's CSS or JS inside a page.** Extra `<style>` blocks drift from the template and break its behavior (for example, `overflow` on `.table-wrap` clips the table search box's focus ring). If something renders wrong, report it as a template problem in the final message instead.
- **Title is the takeaway sentence**, not a topic label. Same for chart and table titles: "Sales rebounded from Q3", not "Monthly sales".
- **A TL;DR box at the top** with 2–4 lines: conclusion, why it matters, what to do.
- **Headings are statements** a skimmer can read as the story, **and start with the section's topic word** ("핫픽스는 main에서 갈라져…", not "이번에는 핫픽스가…"): readers scan only the first words of a heading. The topic word is what the question the section answers is about, not the first noun in the sentence. A section explaining why release branches are cut at a point in time starts with that ("release를 시점으로 떼어내면…"), not with the rejected alternative it compares against ("cherry-pick으로 골라 옮기면…").
- **Give long headings a short TOC label**: `<h2 id="hotfix" data-toc="핫픽스">핫픽스는 main에서 갈라져 세 곳에 들어갑니다</h2>`. The sidebar TOC is for finding a section, so it shows 1–3 words naming the topic; the full sentence stays as the heading and as the TOC entry's tooltip. Add one when the heading is longer than about 24 characters in Korean or 40 in English; `lint` warns otherwise.
- **Comparison sections come in three kinds; the question the section answers decides which.** *Decided* ("why do we use this?"): the heading starts with the chosen option and its benefit, and the TOC label names it or the reason ("Redis를 쓰는 이유"). *Transition* ("what changed from before?"): heading and TOC go before → after ("cherry-pick에서 branch cut으로 바꿨습니다"). *Open* ("which should I pick?"): the heading states the criterion that splits the options ("트래픽이 월 1억을 넘으면 B가 싸집니다"), the TOC label is "A vs B". **In every comparison table the chosen option (the new one, or the recommendation) is the rightmost column** and the only highlighted one; criteria stay in the first column. Compare objectively: include the criteria where the other options win and what the chosen one costs, not only its strengths; if the chosen option wins every row, look for the missing criteria (flexibility, what it demands of the team, cost to adopt). A decided comparison also says what would reopen it. Details: `references/text.md` §4.4.
- **Subtitle = topic · date, nothing else**: `<p class="subtitle">Redis 캐시 도입안 · 2026년 12월</p>`. No reader ("for new developers", "대상: …"), no data source, no evidence.
- **Sources and evidence go at the very end**, in a last section `<section class="sources"><h2 id="sources">출처</h2><ol>…</ol></section>` (`Sources` in English). **List only external material**: web pages, papers, books, public docs, vendor documentation, external datasets, anything the reader could look up outside the user's machine. One item per source: what it is, date or version, and a link if there is one. **Don't list local material**: files and folders on the user's PC, the repo you were pointed at, pasted text, attachments, or the conversation itself. When it is unclear whether something is external (an internal wiki export saved locally, a file with no known origin), treat it as local and leave it out. Figure captions (`.fig-sub`) keep only units, period, and how to read the figure; where a figure or claim relies on a source, add a numbered marker `<sup><a href="#src-1">1</a></sup>` that points to `<li id="src-1">`. Omit the section when nothing needs citing.
- **One accent per view.** Never encode meaning by color alone; add labels or shapes.
- **Where to save**, in this order:
  1. A path the user named → use it.
  2. Otherwise the user's Downloads folder: `~/Downloads/easyhae/` on macOS and Linux (`~/다운로드/easyhae/` if only that exists), `%USERPROFILE%\Downloads\easyhae\` on Windows. Create the `easyhae/` subfolder if needed.
  3. If the Downloads folder doesn't exist, or writing there is blocked (sandbox, permission denied, remote or cloud environment where the user can't reach that disk), save to `./easyhae-output/` in the current working directory and say so in the report, with the reason.
- **File name**: `<slug>-<reader>.html`. `<reader>` is the short audience tag: `general` for the default, otherwise the non-default parts joined by `-` (`senior`, `ceo`, `senior-ceo`, `developer`, `designer`). Example: `redis-cache-proposal-ceo.html`.
- **Delivery.** Some viewers (file previews, remote IDE file links) serve HTML with a Content-Security-Policy that blocks inline styles and scripts. The page then looks completely unstyled: black diagram shapes, bare tables. If the user may open it through such a viewer, serve the folder over HTTP and give that URL. In bb, run `bb connect expose <port>` for remote viewers.

### 8. Score and revise (max 3 rounds)

Do not hand over a page you have not scored. Read `references/rubric.md` before the first scoring pass. It defines 12 items (A–L) scored 0/1/2, purpose weights, pass thresholds, and gates.

Map the step-2 purpose to a rubric purpose: `decision`, `status`, `teach`, `howto`, `persuade`, `incident`, `compare`, or `reference`. Thresholds run from 75 (reference) to 85 (decision, teach, howto, incident, compare).

**Each pass (v0, then up to v1–v3):**

1. **Lint**: `python3 <skill-dir>/scripts/easyhae_eval.py lint <page.html>`. Fix any `errors` immediately; they are mechanical (missing TL;DR, duplicate ids, leftover template content).
2. **Render check**: open the page in a browser if one is available (browser automation, Playwright, headless Chrome). Look at it at desktop width and at 390px, try the interactions, and check the console for errors. If no browser is available, run `node --check` on the extracted script and say so.
3. **Score**: write a score file in a temp directory (format in rubric.md §6). Give every item a 0/1/2 score with **quoted evidence**, or `null` if it doesn't apply. Grade strictly. When torn between two scores, take the lower one. Your scores must not contradict the lint output.
4. **Compute**: `python3 <skill-dir>/scripts/easyhae_eval.py score <scores.json>`. It prints the weighted score, the threshold, the gates, and `fix_next`, the items ranked by lost points.
5. **Decide**:
   - **Pass** (score ≥ threshold and all gates pass) → go to step 9.
   - **Fail** and fewer than 3 revisions done → revise. Fix failed gates first, then the top `fix_next` items, **at most 3 items per round**. Make real changes (restructure, rewrite, redraw), not cosmetic ones. Then start a new pass and **re-score every item from scratch**, because a fix can break something else.
   - **Fail after the 3rd revision** → stop. Ship the highest-scoring version and report what still keeps it below the threshold.

Why the cap: after three rounds, further self-revision mostly churns. A remaining gap usually needs information or a decision from the user, not more editing.

### 9. Report

In the final message, give:

- the file path as a clickable link, and an HTTP URL if you served it (see Delivery in step 7),
- the reader (age + role, and whether it was the default "everyone") and the purpose you assumed, one line each; if you used the default, add one line on how to ask for a specific reader (e.g. "부모님용으로", "개발자용으로"),
- the structure in one line (e.g. "TL;DR → architecture diagram → 4-step flow → comparison table → FAQ"),
- **the score log**: score per version and pass/fail against the threshold, e.g. `v0 72 → v1 81 → v2 88 ✓ (teach, threshold 85)`, plus one line on what each revision fixed,
- if it did not pass: the remaining weak items and what would fix them (often missing material),
- gaps or assumptions in the material,
- which render check you ran.

Keep the message short. The page is the deliverable.

## Reference files

| File | Read when |
|---|---|
| `references/audience.md` | Step 2, always: reader profiles (age × role), default "everyone", known terms, tone, sentence limits |
| `references/principles.md` | Always, for diagnosis, ordering frameworks, and the master checklist |
| `references/text.md` | Writing any prose: sentences, paragraphs, examples, analogies, numbers |
| `references/table.md` | Using a table: row/column orientation, column count and order, alignment |
| `references/chart.md` | Using a chart: per-type rules, color, labels, chart selection |
| `references/diagram.md` | Using a diagram: notation grammar, per-type rules, diagram selection |
| `references/interactive.md` | Adding any interaction: principles, per-form behaviors, anti-patterns |
| `references/rubric.md` | Step 8: scoring items, purpose weights and thresholds, gates, revision loop |
| `scripts/easyhae_eval.py` | Step 8: `lint` (mechanical checks) and `score` (weighted score, pass/fail, fix list) |
| `assets/template.html` | Step 7, as the starting point for every page |
| `assets/components.html` | To see every form above rendered with its markup. Generated from the template by `scripts/build_components.py`; rerun the script after changing the template |
