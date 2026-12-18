# Evaluation rubric

Score the page after building it, revise the weakest items, and score again. Each pass is recorded so the final report shows how the page improved.

## Contents
1. How scoring works
2. Items and criteria (A–L)
3. Purpose weights and pass thresholds
4. Gates
5. Revision loop
6. Score file format

---

## 1. How scoring works

- Twelve items, A–L. Each is scored **0, 1, or 2**:
  - **2** meets the criterion fully,
  - **1** partly (some violations, or the right idea done weakly),
  - **0** misses it.
- Items that don't apply (no table → G) are **N/A** and drop out of the total.
- Each applicable item is multiplied by its **purpose weight** (section 3).
- **Score = Σ(score × weight) / Σ(2 × weight) × 100.**
- The page **passes** when the score reaches the purpose threshold **and** every gate passes (section 4).

### Score honestly
You built the page, so you will be tempted to grade it kindly. Counter that:
- **Every score needs evidence**: quote the heading, sentence, or element, or cite the `lint` output. A score without evidence counts as 0.
- **When torn between two scores, pick the lower one.**
- Score the page as the target reader would meet it, not as you intended it.
- **Score against the audience profile** from step 2 (audience.md; default `adult` + `general` = everyone). The same sentence can be a 2 for developers and a 0 for seniors. In particular:
  - **B**: a term outside the profile's known terms used before it is defined → at most 1. Known terms over-explained (for example, defining "API" for developers) → at most 1.
  - **C**: load limits follow the profile (child ≤ 3 items per list, senior ≤ 4).
  - **D**: sentence length and tone follow the profile; lint applies the profile's limit from `data-audience`. Wrong register (반말 for seniors, 합니다체 stiffness for children) → at most 1.
  - **E**: examples and analogies come from the reader's world. Examples from the wrong world (code samples for a CEO, office scenarios for a child) → at most 1.
  - **A**: the TL;DR leads with what this role cares about (audience.md §3.2 "leads with"). A CEO TL;DR without the decision or cost → at most 1.
- Run `scripts/easyhae_eval.py lint` first. Its findings are facts; scores must not contradict them.

---

## 2. Items and criteria

### A. Takeaway and purpose
- **2**: `<h1>` is the takeaway as a sentence. The TL;DR (2–4 lines) gives the conclusion, why it matters, and the action or ask when the purpose needs one. A reader who stops after the TL;DR has the point.
- **1**: Takeaway present but buried (not the title, or not in the TL;DR), or the ask is missing.
- **0**: Topic-label title ("Overview of X"), no TL;DR, or no discernible point.

### B. Order
- **2**: The sequence follows the purpose order (principles.md §3.2). Conclusion first. Each term is defined before or at first use. Each level follows one ordering logic. Headings read as statements and tell the story on their own.
- **1**: Mostly right, with one or two lapses (a term used before its definition, label-style headings, a background section placed ahead of the point).
- **0**: Chronological or source-order dump; the conclusion sits at the end; headings are labels only.

### C. Load
- **2**: ≤ 5 chunks per unit (list items, KPI tiles, diagram nodes per view ≤ ~12). Nothing off-message. Length fits the purpose.
- **1**: One or two overloaded units, or some tangents.
- **0**: Walls of text, 10+ item lists, kitchen-sink diagrams, or substantial off-message content.

### D. Text clarity (text.md)
- **2**: One idea per sentence. Subject and verb close together. One term per concept. Causal connectives present. No nominalization chains or translationese (Korean). No double negatives. Paragraphs open with their claim.
- **1**: Several long sentences or term drift, but readable.
- **0**: Dense, jargon-heavy, or inconsistent text that needs rereading.

### E. Concreteness (text.md §5–7)
- **2**: Each abstract claim has an example. Any analogy states its mapping and where it breaks. Numbers carry a baseline and are rounded for comparison.
- **1**: Examples exist for some claims, or an analogy lacks its mapping or limits, or some numbers lack a baseline.
- **0**: Abstract throughout; bare numbers.

### F. Form fit (principles.md §4)
- **2**: Each chunk uses the form that matches its shape. No visual for linear content. No table for 2–3 values. Nothing that needs a visual is left as prose. A dependence on inputs that the reader must try to grasp gets a simulator; a simulator is not used for a one-way process or for 2–3 fixed values.
- **1**: One mismatch (a list that should be a table, an unneeded diagram).
- **0**: Several mismatches, or everything in one form.

### G. Table quality (table.md) — N/A if no table
- **2**: Larger dimension as rows. Compared numbers run vertically. ~5 core columns. Column order goes identifier → decision → related → derived → auxiliary. Purposeful default sort. Numbers right-aligned with consistent decimals. Units in headers. Caption or title states the conclusion.
- **1**: Two or three violations.
- **0**: Misoriented or unsorted, numbers left-aligned, units in cells, no caption.

### H. Chart quality (chart.md) — N/A if no chart
- **2**: Right chart for the question. Title states the conclusion. Bars start at zero. Sorted unless naturally ordered. One accent color. Direct labels. Not color-only. No dual axis or 3D. SVG has `<title>`. Coordinates are correct (largest value = longest bar).
- **1**: One or two violations.
- **0**: Wrong chart type, misleading scale, or wrong coordinates.

### I. Diagram quality (diagram.md) — N/A if no diagram
- **2**: Answers one question, with a one-line conclusion. ≤ ~12 nodes. One meaning per symbol and per arrow, with verb labels on arrows. Flows left → right or top → bottom. Few or no crossings. Same names as the text. Readable on a 390px-wide screen.
- **1**: One or two violations.
- **0**: Ambiguous arrows, overcrowded, or names that contradict the text.

### J. Interactivity (interactive.md)
- **2**: The static view carries the full message. Each interaction maps to a reader intent. Nothing essential is hover-only. Applied state is visible. No anti-patterns.
- **1**: One violation (a key fact only in a tooltip, an interaction with no clear intent).
- **0**: The message depends on interaction, or there are several anti-patterns.
- Simulator (interactive.md §9): cap at **1** if it has more than 3 inputs, no scenario table, defaults that show nothing meaningful, or a result with no sentence saying what it means. Step simulator: cap at **1** if it has more than 7 steps, step items that don't make sense without the preview, or a stage whose layout jumps between steps. Cap at **0** if a scenario row disagrees with the function (console mismatch error) or the key finding exists only inside the simulator.
- A deliberately static page with no interaction scores **2** if static is right for the purpose.

### K. Accuracy
- **2**: Every fact, number, and name traces to the material. Inferences are marked. Gaps are stated, not filled.
- **1**: Minor untraceable details (wording-level).
- **0**: Any invented or contradicted number, step, or claim.

### L. Rendering and accessibility
- **2**: `lint` reports no errors. The page renders without console errors when a browser is available. No horizontal overflow at 390px. Keyboard-reachable interactions. Contrast fine in **both themes** (toggle and look). No external resources beyond the template's pinned libraries. Charts render and their data table is present.
- **1**: Minor warnings (an SVG without `<title>`, small text in a diagram on mobile).
- **0**: Broken rendering, script errors, unreadable on mobile or in one theme, or extra external dependencies.

---

## 3. Purpose weights and pass thresholds

All weights are **1** unless listed. The higher weights put rigor where misunderstanding costs most for that purpose.

| Purpose (`--purpose`) | Higher weights | Threshold | Why |
|---|---|---|---|
| `decision` (get a decision) | A×3, B×2, F×2 | **85** | A misread conclusion leads to a wrong decision |
| `status` (status report) | A×2, G×2, H×2 | **80** | Readers scan the numbers |
| `teach` (explain a concept) | E×3, B×2, D×2, I×2 | **85** | Understanding is the whole point |
| `howto` (guide a task) | B×3, D×2, C×2 | **85** | A wrong step means a failed task |
| `persuade` | A×2, E×2, B×2 | **80** | The argument has to land |
| `incident` (incident report) | A×2, B×2, K×3 | **85** | Facts and order must be exact |
| `compare` (compare options) | G×3, F×2, A×2 | **85** | The comparison carries the decision |
| `reference` (lookup material) | G×2, C×2, F×2 | **75** | Findability matters more than narrative |

When a page serves two purposes, use the one the reader acts on (e.g. "explain, then decide" → `decision`).

---

## 4. Gates

A page fails, whatever its score, if any gate fails:

| Gate | Condition | Why |
|---|---|---|
| Accuracy | K = 2 | A clear page that is wrong is worse than an unclear one |
| Point | A ≥ 1 | Without a takeaway, nothing else matters |
| Renders | L ≥ 1 | The reader must be able to open and read it |

---

## 5. Revision loop

```
build v0 → lint → score → pass? ─yes→ report
                            │no
                            ▼
              revise (round 1..3) → lint → score → pass? …
```

1. **Score v0.** Run `lint`, fill in the score file, then run `score`.
2. **If it fails**, pick what to fix in this order:
   1. failed gates,
   2. items with the largest lost weighted points ((2 − score) × weight),
   3. items scored 0.

   Fix **at most 3 items per round** so changes stay traceable. Make real changes: restructure, rewrite, redraw. Don't just reword the evidence.
3. **Re-score from scratch** after each round. Don't carry scores over. A fix can break another item (e.g. adding examples raises E but can hurt C).
4. **Stop** when the page passes, or **after 3 revision rounds** (v0 plus at most v1–v3).
5. **If round 3 still fails**, ship the highest-scoring version (not necessarily the last). Report the score, the threshold, and what keeps it below, so the user can decide.
6. Keep only the shipped HTML at the output path. Score files go to a temp directory, not next to the page.

---

## 6. Score file format

The score file is JSON: one entry per item, `null` for N/A. `audience` records the profile you scored against (age and role, space-separated).

```json
{
  "purpose": "teach",
  "audience": "adult general",
  "version": 0,
  "scores": {
    "A": {"score": 2, "evidence": "h1 'OAuth hands your app a key, never your password'; TL;DR has the point + action"},
    "B": {"score": 1, "evidence": "'access token' used in §2 before its definition in §3"},
    "C": {"score": 2, "evidence": "max 4 items per list; diagram 5 nodes"},
    "D": {"score": 2, "evidence": "..."},
    "E": {"score": 1, "evidence": "valet-key analogy has no 'where it breaks'"},
    "F": {"score": 2, "evidence": "..."},
    "G": null,
    "H": null,
    "I": {"score": 2, "evidence": "..."},
    "J": {"score": 2, "evidence": "..."},
    "K": {"score": 2, "evidence": "all steps match RFC 6749 §4.1 in the material"},
    "L": {"score": 2, "evidence": "lint: 0 errors, 0 warnings; browser render OK"}
  }
}
```

Run `python3 scripts/easyhae_eval.py score <file.json>`. It prints the weighted score, the threshold, the gate results, pass/fail, and the items ranked by lost points, which is the fix list for the next round.
