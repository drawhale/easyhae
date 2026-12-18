# Interactivity: how static output should respond

The other references assume static output. This one covers what changes when the output becomes interactive, and **how each form should respond** so that understanding improves rather than suffers.

## Contents
1. When interaction helps and when it hurts
2. Interaction intents (Yi et al. 2007)
3. Shared response rules
4. Per form: static → interactive (text, table, chart, diagram)
5. Narrative structures
6. Purpose → interaction pick
7. Anti-patterns
8. Checklist
9. Simulators (what-if explorers, step simulators)

---

## 1. When interaction helps and when it hurts

### 1.1 Helps
- **Reader controls complexity**: progressive disclosure and "overview first, details on demand" (Shneiderman 1996) done by the reader.
- **Reader controls pace**: Mayer's segmenting principle — learner-paced units improve understanding.
- **Answers the reader's own question**: "What about my branch?", "At my age?"
- **Predict, then reveal**: NYT "You Draw It" (2015) had readers draw the trend before revealing data; prediction improves recall.

### 1.2 Hurts
- **Hidden content mostly goes unseen.** NYT graphics editor Archie Tse (2016 talk) reported that most readers don't use buttons or hover: "If you make a tooltip or rollover, assume no one will ever see it." (Exact percentages: verify against the source.)
- **Control burdens novices.** Learner-control research found little or negative benefit for low-prior-knowledge learners (Scheiter & Gerjets 2007 review). Without knowing what to press, exploration becomes wandering.
- **Operating the UI is cognitive load.** More controls → more working memory spent on the interface.

### 1.3 First rule
> **The static state alone must deliver the key message. Interaction is for depth, personalization, and exploration.**

- Conclusions sit in the default view, never only in tooltips or behind tabs.
- The default state is the most important view; design it first.
- It must still make sense printed, as a PDF, or as a screenshot.

---

## 2. Interaction intents (Yi, Kang, Stasko & Jacko 2007)

Pick interactions by **what the reader is trying to do**.

| Intent | Reader thinks | Examples |
|---|---|---|
| Select | "Mark this" | Click to pin a highlight; check to add to compare |
| Explore | "Show me something else" | Pan, scroll, next page |
| Reconfigure | "Arrange it differently" | Sort, reorder columns, swap axes |
| Encode | "Show it differently" | Bar ↔ line, absolute ↔ percent, linear ↔ log |
| Abstract/Elaborate | "More overview / more detail" | Expand, drill down, tooltip, zoom |
| Filter | "Only matching items" | Range slider, category checkboxes, search |
| Connect | "Show related items" | Hover-highlight related items; brushing & linking across views |

If an interaction maps to none of these, remove it.

---

## 3. Shared response rules

### 3.1 Response time
| Time | Feels like | Source |
|---|---|---|
| ≤ 0.1 s | Direct manipulation. Hover and highlight must be this fast | Card, Moran & Newell 1983; Nielsen 1993 |
| ≤ 1 s | Flow uninterrupted. Filter and sort results | same |
| 10 s | Limit of attention; show progress beyond | same |
| 0.4 s | Productivity rises sharply below this (Doherty threshold) | Doherty & Thadani 1982 |

### 3.2 Make state visible
- **Always show what is applied.** Filter chips plus a count ("showing 4 of 12"). Prevents conclusions drawn from filtered data unknowingly.
- **Reset button.** Exploration needs a way home.
- **Undoable.** Exploration is experimentation.
- **State in the URL** (hash) so a view can be shared, when practical.

### 3.3 Shape of the response
- **Highlight = emphasize target + dim the rest.** Dimming others creates more contrast than brightening the target, and keeps context (focus + context).
- **Hover previews, click pins.** Hover highlights temporarily; click keeps it until clicked again or Escape.
- **Animate changes.** Teleporting elements on sort/filter/encoding change lose the reader. Moving elements can be tracked (Heer & Robertson 2007).
  - Keep the same element for the same datum (object constancy, Bostock).
  - Stage simultaneous changes: first axes, then marks.
  - ~200–500 ms **(heuristic)**.
- **Respect `prefers-reduced-motion`**: disable or replace with fades.

### 3.4 Discoverability
- Clickable things look clickable (underline, button shape, cursor).
- State key interactions in text: "Click a bar to see monthly detail."
- Start with an example state (e.g. one item pre-selected) so the result of interacting is visible upfront.

### 3.5 Touch and mobile
- **No hover.** Everything available on hover must be available on tap/focus.
- Touch targets ≥ 44×44 pt (Apple HIG) / 48×48 dp (Material). Make hit areas larger than small chart dots.
- Fitts's law: small, distant targets are slow; frequent controls should be large and close.
- Fingers cover tooltips; place them above the finger or in a fixed panel.

### 3.6 Accessibility (WCAG)
- Everything keyboard-operable (Tab, Enter/Space, arrow keys between data points).
- Visible focus.
- State not by color alone (selected = color + outline + check).
- Announce updates (result counts) with `aria-live`.
- Provide a data table alternative for charts.

---

## 4. Per form: static → interactive

### 4.1 Text
| Static | Interactive response | Solves | Caution |
|---|---|---|---|
| Long document | **TOC with current-section highlight** (scrollspy) | Getting lost | |
| Everything expanded | **Collapsible sections** (`<details>`), summary visible | Overload; progressive disclosure | Never collapse the key conclusion; summaries must be readable alone |
| Definitions mixed in | **Hover/tap term → definition popover** | Curse of knowledge; pre-training | Dotted underline signals a definition; define core terms in the body too |
| One depth | **Level toggle** (basic / expert) | Expertise reversal | Default to basic; show current level |
| Footnotes | **Sidenotes** on wide screens or inline expand | Eye travel | |
| One example | **"Another example" switcher** | Surface features mistaken for principle | |
| Fixed numbers | **Reactive document**: drag a number in the text, dependent numbers and sentences update (Bret Victor, *Explorable Explanations* 2011) | "What if…?" | Default values must already make the point |
| Text and figure separate | **Hover a sentence → highlight the figure part, and vice versa** | Split attention | One of the highest-value links **(speculative)** |
| Code samples | Copy button | | |

### 4.2 Table
| Static | Interactive response | Solves | Caution |
|---|---|---|---|
| Fixed sort | **Click header to sort**, ▲▼ shows key and direction | Different questions | Purposeful default sort; animate row movement when practical |
| All rows | **Filter** (checkboxes, range, search) with "15 of 120" | Irrelevant rows are noise | Show filter chips; message for zero results |
| All columns | **Show/hide and reorder columns** | >7 columns | ~5 core columns visible by default |
| Big table scroll | **Sticky header and identifier column** | Forgetting which column/row | Almost always include |
| Everything in a row | **Row expand** to a detail area (chart, notes) | Column limit vs detail | |
| Reading along rows | **Row hover highlight**, optionally row+column crosshair | Losing the line | |
| Comparing distant rows | **Select rows → side-by-side compare** (2–4) | Distant comparison | Use the comparison-table layout |
| One big table | **Tabs per view** (region, period) | One table answering many questions | **Don't use tabs when views must be compared** — tabs can't be seen together; use filters or column groups |
| Group separators | **Collapse/expand groups** with subtotals | Hierarchical data | Subtotals visible while collapsed |
| Long cell text | Truncate + full text on hover/focus | Column width | |
| Static totals | **Totals recompute with filters** | | State whether totals reflect filtered or all data |
| Many rows | Pagination or virtual scroll | | Sort and filter must apply to all data, not just the page |
| Density fixed | Compact / comfortable toggle | Scan vs read | |

### 4.3 Chart
| Static | Interactive response | Solves | Caution |
|---|---|---|---|
| Few value labels | **Tooltip** with exact value + context (change, rank, share) | Exact values | Give meaning, not just the value: "1,240 (+8% MoM, #3)" |
| Small points | **Respond to the nearest point** (Voronoi) | Hard-to-hit targets | |
| Several lines | **Vertical crosshair at x + values of all series** | Same-time comparison | Sort tooltip values by size |
| Several series | **Hover a series → highlight it, dim others** | Spaghetti | Static state already highlights the key series |
| Legend | **Legend hover → highlight; click → isolate/hide** | | Indicate hidden series |
| Multiple charts | **Brushing & linking**: selection in one chart highlights in others and in tables | Connecting views | Same color for same entity (Roberts 2007) |
| Long period | **Zoom/pan + overview mini-chart** (overview + detail) | Detail and context together | Show zoom state; reset |
| Fixed period | **Period presets** (1M, 3M, 1Y, All) | | Presets easier than free ranges **(heuristic)** |
| Yearly bars | **Drill-down** year → month → day with breadcrumb | Abstract/elaborate | Always show the way back up |
| One encoding | **Encoding switch** (absolute ↔ %, linear ↔ log) | Different questions | Animate; state mode in axis label |
| Result only | **Predict first** (draw the line, then reveal) | Memory, misconceptions | Story content; overkill for dashboards |
| Fixed assumptions | **Parameter slider** ("if rate = x%") | What-if | Default = realistic value; realistic range |
| Small multiples | **Hover one panel → crosshair at the same x in all** | Cross-panel comparison | |
| Annotations | Annotations persist through interaction; hide when their target is filtered out | | |
| Uncertainty range | **Cycle through possible outcomes** (HOPs, Hullman 2015) | Feeling uncertainty | |

### 4.4 Diagram
| Static | Interactive response | Solves | Caution |
|---|---|---|---|
| All nodes and edges | **Hover node → highlight neighbors and edges, dim the rest** | Untraceable connections | Distinguish incoming vs outgoing |
| Everything on one canvas | **Collapse/expand group nodes** | Node limits | Mark expandable nodes (+, shadow) |
| Separate figures per level | **Semantic zoom**: zoom in reveals internals, zoom out shows names | C4 level switching | Breadcrumb of current level |
| Large canvas | **Pan/zoom + minimap** | Orientation | |
| Whole flow | **Scenario path highlight** ("on payment failure" → only that path) | Following one path through branches | List scenarios beside the diagram |
| Process figure | **Step-through**: Next highlights one step with a caption | Segmenting; sequence comprehension | Reader-advanced, not autoplay (Tversky 2002; Mayer) |
| Sequence diagram | Messages appear in order, highlighting participants | | Allow switching to the full view |
| State machine | **Click a state → highlight possible transitions**; event buttons simulate | "What can happen now?" | Explain why a transition is impossible |
| Two nodes | **Select two → highlight path between** | Dependency tracing | |
| Many node types | **Filter by type/layer** | | Indicate hidden items |
| Names only | **Detail panel** on hover/click (role, owner, links) | Keeps diagram light | Fixed position; don't cover the diagram |
| Text and diagram separate | **Paragraph ↔ node two-way highlight**; scroll highlights the current step (scrollytelling) | Split attention | |
| Finding a node | **Search** → pan to and highlight | | |

---

## 5. Narrative structures (Segel & Heer 2010)

| Structure | How | Fits |
|---|---|---|
| **Martini glass** | Author-driven sequence through the key points (the stem), then open free exploration (the bowl) | Report + exploration. **Safest default** |
| Interactive slideshow | Author-led steps with manipulation inside each step | Teaching, presentations |
| Drill-down story | Overview; the reader picks which item's story to see | Readers with different interests |

**Scrollytelling** (figure changes as you scroll)
- Pros: scrolling is the only control, zero learning cost; text and figure stay in sync.
- Cons: hard to look back; heavy on mobile; accessibility often suffers.
- Rules: one figure change per scroll step; text boxes don't cover the key part of the figure.

**Author-driven ↔ reader-driven**: delivering a message → author-driven; analysis and exploration → reader-driven. The less background the reader has, the more author-driven (see 1.2).

---

## 6. Purpose → interaction pick

| Reader wants to | Add | Don't add |
|---|---|---|
| Get the key message | Almost nothing; at most step-through | Filters, free exploration |
| Find their own case | Search, filter, selection highlight, personal input | |
| Check exact values | Tooltips, table view, sort | |
| Dig into causes | Drill-down, linked highlight, detail panel | |
| Compare | Select-and-compare, series highlight | Tabs |
| Ask "what if" | Parameter slider, reactive numbers | |
| Understand a process | Step-through, scenario path | Autoplay animation |
| Understand a structure | Neighbor highlight, collapse/expand, semantic zoom | All nodes at once |
| Remember it | Predict-then-reveal | |

---

## 7. Anti-patterns

| Anti-pattern | Problem | Instead |
|---|---|---|
| Conclusion only in a tooltip | Most never see it | Title and body |
| Hover-only | Lost on touch and keyboard | Also tap and focus |
| Empty default ("select a filter") | No message at first sight | Start with the most meaningful state |
| Invisible filter state | Partial data mistaken for whole | Chips and counts |
| Teleporting sort/switch | Can't track what moved | Transitions |
| Autoplay animation | No pace control, hard to revisit | Reader-advanced steps |
| More controls than content | UI learning load | 2–3 key controls **(heuristic)**, rest in "advanced" |
| Tabs split things to compare | No simultaneous view | Side by side, small multiples |
| No way back after zoom | Lost | Reset, breadcrumb, minimap |
| Everything highlighted | Nothing stands out | Highlight target, dim rest |

---

## 8. Checklist
- [ ] Key message visible with zero interaction?
- [ ] Makes sense printed or as a screenshot?
- [ ] Each interaction maps to one of the 7 intents?
- [ ] Hover ≤ 0.1 s, filter ≤ 1 s?
- [ ] Highlights dim the rest and keep context?
- [ ] Sort/filter/switch transitions animated; reduced-motion respected?
- [ ] Applied filters visible; reset available?
- [ ] Everything reachable without hover (tap, keyboard)?
- [ ] Touch targets ≥ 44 pt?
- [ ] No tabs splitting things that must be compared?

---

## 9. Simulators (what-if explorers)

A simulator lets the reader change an input and watch the result change. Use it when the idea *is* the change: one static figure can show a single state, but the reader needs to see how the outcome moves with an input or a condition.

### 9.1 When to use one
| Use a simulator | Use something static instead |
|---|---|
| The result depends on a number the reader can vary (rate, size, count, threshold) and the *shape* of the dependence is the point (linear, cliff, diminishing returns) | Only 2–3 values matter → a scenario table or a sentence |
| Behavior changes by situation (on/off, mode, failure case) and readers ask "what happens if…?" | One path through a flow → step-through diagram |
| Readers hold a wrong intuition that trying values corrects (e.g. "50% hit rate halves the time") | The reader only needs the conclusion → state it in the title |
| Readers need to find *their own* case among many combinations | Exact lookups across many records → filterable table |

If you can't name the "what if" question the reader would ask, don't build one.

### 9.2 Design rules
- **One question per simulator.** Title it with the finding the reader should reach ("Every 10 points of hit rate saves about 38 ms"), not "Simulator".
- **1–3 inputs.** Each extra control multiplies the states a reader must make sense of. Hold the others fixed and say so in `.fig-sub`.
- **Defaults show the common or current case**, so the page makes its point before anyone touches it (§1.3).
- **Immediate feedback** (≤ 0.1 s, §3.1): update on `input`, not on release or a "Run" button.
- **Show the model.** Put the formula or rule in `.fig-sub` in plain words, so the result is explainable, not magic.
- **Say what the number means.** The result box carries a sentence that changes with the state ("Most requests still go to the server…"), not just a number.
- **Scenario table under the controls.** 3–5 key cases (extremes, the current case, the tipping point) with their results. It is the static and print view, a set of one-click presets, and a self-check: the template logs a console error when a row's `data-sim-expect` value disagrees with the function.
- **Reset to the default** is always available (the template adds it). **Play** (sweeping one input) is optional and reader-started, never autoplay (§7).
- **Mark the boundaries.** Clamp inputs to the range where the model holds; state what the model ignores ("ignores network latency").
- **Deterministic model only.** Pure arithmetic or rules on the inputs; no random numbers (each try must give the same answer) and no network calls.

### 9.3 Forms
| Situation | Controls | Result |
|---|---|---|
| Continuous dependence | Range slider (+ Play) | Big number + meter; or a line chart whose highlighted point moves |
| Discrete modes or conditions | Radio buttons or select | Sentence + which diagram path is active (`link`) |
| Toggles (feature on/off, failure injected) | Checkboxes | Before/after numbers side by side |
| Two inputs interacting | Two sliders | Number + one sentence naming which input dominates now |

Prediction first (optional): ask the reader to guess before revealing (the "predict-then-reveal" row in §6). A committed guess makes the result stick, especially when it corrects a wrong intuition **(heuristic)**.

Why this works: interactive simulations with immediate, visible feedback help learners build a working model of a concept (PhET; Wieman et al. 2008), and letting the reader change the numbers in an explanation turns a claim into something they can check (Victor 2011).

### 9.4 Anti-patterns
| Anti-pattern | Problem | Instead |
|---|---|---|
| A sandbox with many knobs | Reader doesn't know what to try; no message | One question, ≤ 3 inputs, a scenario table |
| Blank until the reader acts | No message at first sight | Meaningful defaults |
| Number without meaning | Reader sees a change but not why it matters | A state-dependent sentence |
| Hidden model | Feels like magic; can't be checked | Formula or rule in plain words |
| Key result only inside the simulator | Lost in print and for readers who never touch it | Title + scenario table carry it |
| Simulating a one-way process | Extra UI for nothing | Step-through or numbered list |

### 9.5 Step simulator (controller | preview)
Use when a process has distinct steps **and each step changes the state of the system**: a request moving between parts, a queue filling and draining, a cache slot going from empty to filled, a lock being taken and released. A static diagram shows the parts; it can't show that the copy *appears* in the cache at step 3.

| Area | Holds | Rules |
|---|---|---|
| Controller | Numbered step list (each item a short label plus one sentence), Previous / Next, step counter, Play (optional), Start over | The list is always visible and clickable; it is also the static and print view, so each item must stand alone |
| Preview (stage) | The same parts at every step; only their state changes | Keep the layout fixed between steps so the eye compares like with like; the template marks what this step changed, so `data-sim-hot` is only for the one box the step is about |

- **Layout follows the step count.** Up to 5 steps: the list becomes a horizontal step bar above a full-width stage, and the current step's sentence shows in a note under the stage (`layout-top`). 6–7 steps: the list stays beside the stage and the stage sticks in view while the list scrolls. Override with `data-layout="top"` or `"side"` on the figure. A stage squeezed into half the width forces its parts into cramped rows; give it the width.
- **Give each step a short label** (2–3 words: a time, a phase, an actor) so the step bar can show it. Start the `<li>` with `<b>Label</b>`, or set `data-label`, or write `Label: sentence` (a lead of up to 16 characters before `: `). On phones the bar shows numbers only and the note carries the label.
- **Draw each part in its own shape.** A box with a label in it fits a single value; other contents read faster in their natural form:

  | Content | Part | Shows at a glance |
  |---|---|---|
  | One value (a status word, a file) | `.sim-token` | The value |
  | A fixed sequence of states (draft → review → live) | `.sim-track` | Where it is, what came before, what's left |
  | Items that get ticked (repos reported, tasks done) | `.sim-checklist` | Which are done, plus a count and bar |
  | A message someone sees (chat post, notification) | `.sim-msg` | What the reader of that message actually gets |

  The track's current state and ticked items carry their own colour, so they need no extra mark.
- **Mark only what changed, briefly.** The template compares each step with the one before. An object that shows a new state (same `data-sim-key`, new value) and a value that changed get a tint that fades out over about a second; things that merely appear only fade in. A lasting ring on every change turns into decoration and competes with the content; the step note under the stage says in words what changed. With reduced motion the tint stays, quietly. Don't mark every box `data-sim-hot`: when most boxes are emphasized, none stands out (the lint warns above 50% per step).

- **3–7 steps.** More than 7: split into stages, each with its own simulator.
- **Change one or two things per step.** If everything changes at once, the reader can't tell what the step did.
- **Reader-advanced.** Previous/Next first; Play is optional and stops at the last step (see the step-through row in §4.4).
- **Show continuity.** When the same object moves or changes (a request travels to the server, a slot goes from empty to filled), mark its per-step versions with one `data-sim-key`; the template animates it from the old position or morphs it in place, so the reader sees one thing changing instead of one thing vanishing and another appearing. The step highlight slides between steps and numbers count to their new value. All motion is off under `prefers-reduced-motion`.
- **A changing number belongs in the stage**, e.g. "Visitor waits 420 ms in total", via a compute function on `v.step`.
- **Narrow screens**: in the side layout the stage moves above the controls; scene boxes stack vertically, so the preview and the Previous/Next buttons stay close together.

Not a step simulator: a linear process where nothing visible changes except "which step" → numbered list or `figure.stepper`.

Sources: Bret Victor, *Explorable Explanations* (2011), https://worrydream.com/ExplorableExplanations/ · Wieman, Adams & Perkins, "PhET: Simulations That Enhance Learning", *Science* 322 (2008).
