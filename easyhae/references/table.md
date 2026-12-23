# Tables: rows, columns, order, numbers

## Contents
1. When to use a table
2. Row/column orientation
3. Column count
4. Column order
5. Row order
6. Alignment and number formatting
7. Visual design
8. Visualization inside tables
9. Small screens
10. Checklist

---

## 1. When to use a table (Few, *Show Me the Numbers*)

| Table is better | Chart is better |
|---|---|
| Look up individual values precisely | See patterns, trends, shape |
| Compare individual values | See overall relationships at a glance |
| Need exact values | Approximate magnitude is enough |
| Mixed units of measure | Many values in the same unit |

**Need both?** Chart on top (conclusion), table below or behind a `<details>` (verification).

Skip the table when there are only 2–3 values (write a sentence) or only one dimension (use a list).

---

## 2. Row/column orientation

### 2.1 Default
**Rows = the things being compared (entities). Columns = attributes (criteria).**
- Entity counts grow; vertical scrolling is natural, horizontal is not.
- Attributes are usually fixed, so they make good headers.
- Reading a row left to right gives a full picture of one entity.

### 2.2 Direction of comparison (Ehrenberg 1977)
**Numbers to be compared go in a column.** Stacked vertically, digits align and magnitudes are easy to compare. Across a row, other content sits between them.
Decide the **most frequent comparison** first and make it vertical.

### 2.3 Exception: comparison tables (pricing, product comparisons)
When there are only 2–4 entities and many attributes, **entities as columns, attributes as rows** (e.g. 3 plans × 15 features). Entities side by side let the eye compare one attribute across a single line, and 15 attribute columns would scroll horizontally.

### 2.4 Decision rule
1. The dimension with more items → rows.
2. The small, fixed dimension → columns.
3. The most frequent numeric comparison → vertical.
4. If these conflict, sketch both orientations and pick.

---

## 3. Column count

- **No experimental number exists**; the following combines evidence and practice.
- People hold about 4 attributes in mind while comparing (Cowan 2001). For comparison tables keep **4–5 core columns** **(heuristic)**.
- The practical ceiling is **no horizontal scroll** on the target screen.
- More than ~7 columns **(heuristic)**, do one of:
  1. **Group headers** (e.g. "Revenue | Cost | Profit", each with "This year · Last year").
  2. **Split by purpose.** A table answering two questions grows columns.
  3. **Hide secondary columns** behind expansion or a column toggle.
  4. **Drop derivable columns.** Do you need both total and percentage?
- Conversely, 1–2 columns may just be a list or sentence.

---

## 4. Column order

Left to right is reading order, so it is priority order.

1. **Identifier (name, ID) leftmost**, sticky when scrolling.
2. **The decision column next.** If the question is "which branch missed target?", put attainment % right after the name.
3. **Related columns adjacent** (target next to actual) — spatial contiguity.
4. **Compared columns in comparison order**: past → present; plan → actual → variance.
5. **Derived columns (difference, ratio, total) to the right** of their inputs.
6. **Auxiliary info (notes, owner, updated) rightmost.**
7. **Options compared side by side** (entities as columns, §2.3): criteria in the first column, candidates in the middle, and the **chosen option rightmost** (the new way in a transition, the recommendation in an open comparison), highlighted alone. The outcome sits to the right of what it was weighed against, like a derived column (rule 5), and readers learn one place to look (`text.md` §4.4). Markup: `<table class="data compare pick">`; with many candidates the criteria and chosen columns stay fixed while the middle scrolls. Mark clear wins and losses per row with `data-eval="pro|con"` (ties unmarked); readers turn the tints on with the Pros / Cons toggles, so the default view stays plain.

---

## 5. Row order

Always choose a default sort; avoid "insertion order".

| Purpose | Sort | Note |
|---|---|---|
| Ranking, top/bottom | Key metric descending | Size order reveals patterns (Ehrenberg) |
| Lookup | Alphabetical, by ID | Reference tables |
| Time | Chronological | Be consistent about newest on top vs bottom |
| Natural order exists | That order | Weekdays, stages, grades, regions |
| Groups | Group, then sort within | Group header rows or heavier separators |

**Totals row**: accounting convention is bottom. Dashboards may put it on top when the total is the headline. Be consistent; separate it with bold or a rule.

---

## 6. Alignment and number formatting

| Rule | Why |
|---|---|
| Text left-aligned | Common starting edge |
| Numbers right-aligned (decimal-aligned) | Digits line up for magnitude comparison |
| Header aligned like its column | Header and values on the same edge |
| Tabular numerals | Proportional digits misalign. CSS `font-variant-numeric: tabular-nums` |
| Same decimals within a column | 12.5 and 8.25 break alignment |
| Thousands separators | 1234567 → 1,234,567 |
| Units in the header | "Revenue (KRW 10k)", not per cell |
| Round to 2–3 significant digits | Only what comparison needs (Ehrenberg) |
| Consistent negatives | -1,200 or (1,200); never color alone |
| Distinguish empties | 0 (zero), — (not applicable), blank (no data); explain in a note |

---

## 7. Visual design
- **Fewer rules.** Vertical lines are rarely needed; alignment and whitespace separate columns. Horizontal rules only under the header and above totals (Few; Tufte data-ink).
- **Zebra striping**: popular belief, but experiments found small or no effect (Enders 2008). Consider only for long, wide rows.
- **One highlight.** Bold or color only the cell/row that carries the conclusion. Painting every negative red is noise.
- **Title = conclusion**: "Only Gangnam missed target", not "Sales by branch".
- **A one-line summary above the table** (Ehrenberg) tells readers what to look for.

---

## 8. Visualization inside tables

| Technique | Use |
|---|---|
| In-cell bars | Fast magnitude comparison within a column |
| Heatmap table (color intensity) | Find high/low regions in matrix data. Sequential for magnitude; diverging around a meaningful midpoint |
| Sparklines (Tufte) | A trend per row |
| Status icons | Status with shape or text, not color only (color-blind safe) |

### 8.1 State grid (items × steps)
Also called a status matrix; with time as the columns, a swimlane timeline. Rows are items (people, teams, services, orders, platforms, features), columns are a few steps in a fixed order (points in time, stages, versions, scenarios), and each cell names the item's state at that step ("Done", "In review", "Blocked", "—"). Reading a row shows how one item's state changes; reading a column shows where every item stands at one step.

| Fits | Use something else |
|---|---|
| Progress of several items through the same stages (tickets, applications, students) | Durations and overlaps that matter (start, end, length) → Gantt |
| A plan or rollout per team, service or platform over a few dates | Numbers in the cells → plain table or heatmap table |
| Scenario comparison: what each option does to the same items (one grid per option) | One item only → numbered list or timeline |
| Before / during / after a change, per component | Columns with no order (unrelated attributes) → plain table |
| | More than ~6 columns on a phone → split the steps |

Rules:
- **Columns in order.** Left to right is the order the steps happen in, so a row reads as a sequence of changes.
- **Steps fine enough to show the change.** If the point is *when within* a period something happens (Tuesday deploy, Thursday cutoff), use days as columns and group them under their period with a second header row (`<th colspan>`), not one column per period.
- **States are few and named.** Up to four states plus empty; the word in the chip says the state, the fill only repeats it.
- **One `key` state.** Fill only the state the takeaway is about (reached, launched, changed); everything else stays soft or outlined.
- **Caption = what changes**, e.g. "Mobile catches up with web by week 3", not "Status by week".
- **Options as separate grids, same axes.** Stack them so the eye compares the same cell across options (small multiples). Put the chosen option last, as with comparison tables (§4 rule 7), and add one line under each on when it fits.

Markup and states: SKILL.md, "State grid" row. The first column stays fixed when the grid scrolls sideways.

---

## 9. Small screens
- Convert to a **card list**: one card per row, "attribute: value" inside.
- Cards hurt cross-row comparison. If comparison is the point, keep a reduced table with 2–3 key columns.
- Keep the identifier column sticky on horizontal scroll.

---

## 10. Checklist
- [ ] Is a table the right form (lookup vs pattern)?
- [ ] The larger dimension is rows?
- [ ] The most frequent numeric comparison runs vertically?
- [ ] ~5 core columns; grouped or split if more?
- [ ] Order: identifier → decision → related → derived → auxiliary?
- [ ] Option columns: criteria first, chosen option rightmost and the only highlight?
- [ ] Purposeful default sort?
- [ ] Numbers right-aligned, tabular, consistent decimals?
- [ ] Units in headers?
- [ ] Zero / N/A / no-data distinguished?
- [ ] State grid: columns in order, few named states, one `key`, same axes across option grids?
- [ ] Single highlight; title states the conclusion?
