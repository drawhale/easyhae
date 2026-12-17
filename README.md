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
- **Readable without clicking.** The takeaway, the key numbers, and the main structure are visible statically and survive printing.

See [`easyhae-output/easyhae-skill-guide.html`](easyhae-output/easyhae-skill-guide.html) for an example: the skill explaining itself, in Korean.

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

Clone the repo and link the skill folder into your Claude Code skills directory:

```sh
git clone https://github.com/drawhale/easyhae.git
ln -s "$(pwd)/easyhae/easyhae" ~/.claude/skills/easyhae
```

Then ask Claude Code something like *"이 폴더 내용을 이해하기 쉽게 설명해줘"* or *"explain this RFC simply for a new frontend dev"*. Pages are saved to `./easyhae-output/<slug>.html`.

### Viewing the page

Open the HTML in a browser. If it looks unstyled (invisible text, black diagrams, tables without borders), the viewer is probably blocking inline styles and scripts with a Content Security Policy. Serve it over HTTP instead:

```sh
cd easyhae-output && python3 -m http.server 8000
```

## Repository layout

```
easyhae/                 the skill
  SKILL.md               workflow (9 steps)
  references/            rules per form: principles, text, table, chart, diagram, interactive, rubric
  assets/template.html   themed page template (CSS, JS, library loading)
  scripts/easyhae_eval.py  lint + score
  evals/evals.json       test prompts
docs/                    research notes the skill is based on (Korean)
easyhae-output/          example output
```

## Background

The rules come from the research notes in [`docs/`](docs/README.md). They draw on cognitive load theory, Mayer's multimedia principles, the pyramid principle / BLUF / SCQA, the given–new contract, Cleveland & McGill's graphical perception ranking, Moody's *Physics of Notations*, and Yi et al.'s interaction intents. Rules of thumb are marked as such in the notes.
