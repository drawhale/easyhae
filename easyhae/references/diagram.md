# Diagrams: shared grammar and per-type rules

## Contents
1. Why diagrams help (sometimes)
2. Shared grammar
3. Per-type rules
4. Content shape → diagram quick pick
5. SVG implementation notes
6. Checklist

---

## 1. Why diagrams help (sometimes)

Larkin & Simon (1987, "Why a Diagram is (Sometimes) Worth Ten Thousand Words"):
- **Location groups information**, so search is cheaper.
- **Perception replaces inference**: "A connects to B, B to C" must be inferred from text but is simply seen in a picture.

The key word is *sometimes*: diagrams help only when the reader knows the notation and the picture matches the content structure.

---

## 2. Shared grammar

### 2.1 One symbol, one meaning (Moody 2009, *Physics of Notations*)
| Principle | Meaning | Apply |
|---|---|---|
| Semiotic clarity | One symbol ↔ one meaning | If rectangles mean "system" and rounded ones "person", keep it throughout |
| Perceptual discriminability | Different meanings must look clearly different | Don't encode meaning in subtle dash differences |
| Semantic transparency | Shape should suggest meaning | Cylinder for databases, person icon for people |
| Complexity management | Split and layer instead of one giant picture | See 2.4 |
| Cognitive integration | When split, show how pieces connect | "This box is expanded in Figure 2" |
| Dual coding | Pair symbols with text labels | No icon-only nodes |
| Graphic economy | Few symbol types | Many types force legend memorization |

### 2.2 Arrows
Arrows are the most used and most ambiguous symbol. One drawing often mixes "next step", "data flow", "depends on", "calls", "contains" (Tversky et al. 2000).
- **One arrow meaning per diagram.** If you need two, distinguish by line style and add a legend.
- **Label arrows with verbs**: "calls", "stores", "if approved".
- Arrowhead only when direction matters.

### 2.3 Layout
- **Follow reading direction**: left → right, top → bottom. Backward arrows only for loops/exceptions.
- **Spatial metaphors** (Tversky 2001): up = more/better/higher; left → right = time; center = core.
- **Minimize edge crossings** — the aesthetic with the largest effect on understanding (Purchase 1997).
- **Snap to a grid.** Misalignment looks meaningful.
- **Happy path in a straight line**; exceptions branch off to the side.
- **Group with enclosing boxes** (Gestalt common region); borders group more clearly than color.

### 2.4 Size limits
- 7–12 nodes per view reads comfortably **(heuristic)**; beyond ~25 it barely reads **(heuristic)**.
- Beyond that, **split by level**: an overview of ~5 boxes, then one box zoomed (C4 model, Simon Brown).
- **One diagram answers one question.** Don't combine "how a request is processed" with "where it is deployed".

### 2.5 Pairing with text
- A one-line conclusion above the diagram: "Payments pass through three services."
- Text and diagram use the **same names** for the same things.
- Number the steps; the text follows the same numbers (spatial contiguity, signaling).

### 2.6 Animation is not a cure-all
Tversky, Morrison & Bétrancourt (2002): most studies showing animation beats static pictures compared unequal information. With equal information the advantage often vanished; animations are fleeting and easy to miss.
→ For processes, default to **step-by-step static frames the reader advances**. Animate only when the change itself is the point.

---

## 3. Per-type rules

### 3.1 Flowchart
**When:** a process with order and branching; decision rules.
- One clear start and end.
- **Label decision exits** ("yes/no" or the condition).
- Phrase decisions as yes/no questions: "Approved?" not "Status?"
- Normal path straight top-to-bottom; exceptions to the side.
- >~15 nodes → subprocesses **(heuristic)**.
- Many loops → consider a state machine.

### 3.2 Swimlane
**When:** several actors (people, teams, systems) in one process; "who does what".
- Lanes ordered by **first appearance**.
- Arrows crossing lanes are **handoffs**, where problems cluster; emphasize them if relevant.
- >6 lanes → merge actors **(heuristic)**.

### 3.3 Sequence diagram
**When:** messages exchanged over time (API calls, auth flows).
- Participants left to right in order of first interaction, so most arrows point right.
- Time flows down.
- Requests solid, responses dashed (UML convention).
- Number messages for reference from the text.
- Use alt/loop/opt frames sparingly; split if many.
- ~7 participants max **(heuristic)**.

### 3.4 State machine
**When:** one object changing state (order status, approval status).
- State names are nouns/adjectives ("Pending", "Approved"); transitions are events ("click approve").
- Transition label: `event [guard] / action`.
- Mark initial and final states.
- The value is showing **which transitions are impossible**. Pair with a state × event table to verify completeness.
- >10 states → hierarchical states **(heuristic)**.

### 3.5 Architecture diagram
**When:** components of a system and their connections.
- One **C4 level** per diagram: 1) context (system, users, external systems), 2) containers (apps, DBs, queues), 3) components inside a container, 4) code (usually skip).
- Every box: **name + type + one-line role** ("Order API [Node.js] creates and reads orders").
- Arrows: **purpose + protocol** ("stores orders [SQL]").
- Include a legend for colors/shapes.
- Title with scope and date.

### 3.6 ER / data model
- Only entities relevant to the question; full schema belongs in a reference.
- Crow's-foot notation is widely readable; verb labels on relationships ("order contains product").
- Core entities central, lookup tables at the edges.

### 3.7 Tree, org chart, mind map
- Wide (many siblings) → indented tree (file-explorer style) is more space-efficient than top-down.
- Deep → collapse/expand, or one figure per level.
- Same level on the same row or indent.
- Mind maps are good for generating ideas but don't show relations between branches; for explaining to others, prefer a tree or concept map **(speculative)**.

### 3.8 Concept map
- Novak: nodes are concepts; **edges carry linking phrases** ("causes", "is a kind of"). Node + link + node = a proposition.
- Unlike mind maps: edges have meaning and cross-links are allowed.
- Meta-analysis found concept-map use effective for learning (Nesbit & Adesope 2006).

### 3.9 Timeline, Gantt
- Proportional time scale by default; mark breaks with a squiggle.
- Distinguish milestones (◆) from durations (bars).
- Gantt: draw a **today line**, emphasize the critical path, show only key dependencies.
- Dense timelines: alternate labels above/below.

### 3.10 Venn
- **≤ 3 sets.** From 4, not all intersections can be shown readably.
- 4+ sets → **UpSet plot** (Lex et al. 2014): intersections as a matrix, sizes as bars.
- Circle sizes are rarely accurate; say so or write numbers.

### 3.11 2×2 matrix
- Axes must be **independent**; correlated axes pile items on the diagonal.
- **Label both ends of each axis** (low ↔ high).
- Name each quadrant and its prescription.
- Convention: **top-right = good**.

### 3.12 Pyramid, funnel, layer stack
- **A pyramid claims hierarchy and a broad foundation.** Use only if that hierarchy is real; a plain list inside a pyramid asserts a false one.
- **A funnel claims stage-by-stage decline.** Put numbers and conversion rates on each stage; if drop-off paths matter, a Sankey is more accurate.
- **Layer stacks** (OSI, tech stack): upper layers depend on lower ones; state the direction.

### 3.13 Cycle, flywheel, causal loop
- **Only for things that truly cycle.** Drawing a non-repeating process as a circle misleads.
- Mark the starting point at 12 o'clock.
- Causal loop diagrams: mark links +/− and loops R (reinforcing) / B (balancing).

### 3.14 Fishbone (Ishikawa)
- Head = problem; large bones = cause categories; small bones = specific causes.
- 4–6 categories **(heuristic)**. Good for structuring analysis; for communicating the result, a "top 3 causes" list is faster **(speculative)**.

### 3.15 Customer journey map
- Horizontal = stages over time; vertical layers = actions, thoughts, emotions, touchpoints, pain points, opportunities.
- The emotion curve shows the conclusion at a glance; highlight the lowest point.

---

## 4. Content shape → diagram quick pick

| To show | First choice | Alternative |
|---|---|---|
| Steps and branches | Flowchart | Numbered list (no branches) |
| Who does what | Swimlane | RACI table |
| Messages over time | Sequence | Numbered architecture diagram |
| State rules | State machine | State transition table |
| System composition | Architecture (one C4 level) | |
| Data structure | ER | Field table |
| Hierarchy, taxonomy | Tree | Indented list |
| Meaningful relations among concepts | Concept map | |
| Schedule | Gantt, timeline | Table |
| Set overlap | Venn (≤3) | UpSet (4+) |
| Classify on two criteria | 2×2 | Scatter (numeric) |
| Cycles, feedback | Cycle, causal loop | |
| Root causes | Fishbone | Cause tree |
| Experience flow | Journey map | |

**No diagram needed** when connections are purely linear (A → B → C); a numbered list is faster. Diagrams earn their place with **branches, parallelism, cycles, or many-to-many relations**.

In between sits the **step line** (`ol.stepline`): a linear process of 3–5 steps where each step has an actor and a short result, such as "item owner decides → chapter lead moves issues → automatic: not re-added → automatic: announced". It reads left to right like a timeline, names who acts at each step, and marks automatic steps with a filled dot. Use it when the hand-offs between people and systems are the point; use a numbered list when the steps are all done by the reader.

---

## 5. Implementation (Mermaid via the template)

- Write Mermaid source in `<pre class="mermaid">`. The template loads Mermaid 13 only when the page has one, themes it through CSS variables (light/dark switches without re-rendering), and adds hover behavior. Hovering a node highlights it, its neighbors, and the edges between them, and dims the rest.
- **Direction**: `flowchart TD` for more than ~4 nodes or long labels. `LR` scales down on narrow screens and its text shrinks. Sequence diagrams are naturally vertical.
- **Node ids** are short and stable (`A`, `cache`, `api`). The JSON attributes reference them:
  - `data-links='{"api":"api"}'` sets `data-link` on the node, so text spans and table rows with the same key highlight together.
  - `data-tips='{"api":"Handles 1.2k req/s"}'` adds a tooltip.
  - `data-steps='{"A":1,"B":2}'` assigns step numbers for a `.stepper` figure; edges get the later step of their two ends.
- **Accent**: one node, via `classDef accent stroke-width:2px` and `class X accent`. Don't add other `classDef` colors; the theme handles color.
- **Labels**: verbs on edges (`A -->|stores| B`). Node text ≤ ~4 words; put detail in `data-tips` or the prose.
- **Groups**: avoid `subgraph` + `direction LR` for phases. Mermaid ignores a subgraph's direction when an edge crosses its border, so the diagram turns into one tall column; if you link the subgraphs instead, the LR rows shrink to ~8 px text at 390 px. Use one node per phase with a two-line markdown label instead: ``P1["`**1–3 Understand**\nGather · Reader · Diagnose`"]`` (a real line break inside the backticks).
- **Types**: flowchart, sequenceDiagram, stateDiagram-v2, erDiagram, gantt, journey, timeline, mindmap, quadrantChart, sankey, and more. Hover highlighting and `data-links`/`data-steps` work on flowcharts (nodes and edges); on other types the diagram renders and themes but has no neighbor highlighting.
- Keep diagrams within the size limits in §2.4. Mermaid will happily render 40 nodes, but readers won't read them.
- If Mermaid fails to load, the source text shows instead. So write the source readably: one edge per line, meaningful ids.

## 6. Checklist
- [ ] One diagram, one question; one-line conclusion above?
- [ ] ≤ ~12 nodes, or split by level?
- [ ] One symbol = one meaning; legend present?
- [ ] One arrow meaning, verb labels?
- [ ] Flow left → right, top → bottom?
- [ ] Crossings minimized; grid-aligned?
- [ ] Same names in text and diagram?
- [ ] Shape (pyramid, circle, funnel) doesn't claim a false meaning?
