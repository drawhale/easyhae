# Charts: rules and pitfalls by type

## Contents
1. Principles for every chart
2. By chart type (bar, line, pie, area, scatter, distribution, uncertainty, comparison, part-to-whole, flow, maps, KPI, small multiples)
3. Question → chart quick pick
4. SVG implementation notes
5. Checklist

---

## 1. Principles for every chart

### 1.1 Accuracy of visual encodings (Cleveland & McGill 1984)
Most to least accurately read:
1. Position on a common scale
2. Position on non-aligned scales (small multiples)
3. Length
4. Angle, slope
5. Area
6. Volume, curvature
7. Color saturation / lightness

**Encode the most important comparison with the most accurate channel (position, length).** Use color for secondary distinctions.

### 1.2 Pre-attentive attributes (Ware; Healey)
Hue, size, orientation, motion pop out within ~200 ms. So **highlight one thing with one attribute.** Multiple highlights cancel out.

### 1.3 Reading order
Readers go **title → axes/labels → shape → details**.
- **Title states the conclusion** ("Sales rebounded from Q3"), not the topic (Knaflic).
- Subtitle carries units and period. The data source goes in the page's final Sources section, with a numbered marker in the subtitle if needed.
- Label axes unless the title/labels already say it.

### 1.4 Color
| Data | Palette | Rule |
|---|---|---|
| Categories | Categorical hues | 6–8 max **(heuristic)**; beyond that color the key few, gray the rest |
| Ordered magnitude | Sequential (one hue, light → dark) | Light = less |
| Above/below a reference | Diverging (two hues + neutral middle) | Only when the midpoint (0, average) means something |
| Emphasis | One accent + gray | Most effective technique (Knaflic) |

- ~8% of men have color-vision deficiency. **Don't rely on red–green alone**; add labels, shapes, or position.
- Same entity = same color across the whole page.

### 1.5 Labels
- **Direct labels over legends** (spatial contiguity).
- Label only values the conclusion needs; labeling everything turns the chart into a table.
- **Annotate why** the shape changes ("policy change here").

### 1.6 The chartjunk debate
- Tufte: erase non-data ink.
- Bateman et al. (2010): illustrated charts did not hurt comprehension and improved long-term recall.
- Resolution: **remove 3D, shadows, meaningless gradients (they distort)**; a thematic illustration that doesn't cover data may aid memory.

### 1.7 Familiarity
For general readers, **familiar charts (bar, line, simple pie) beat novel ones.** Violin, beeswarm, Sankey: only for graph-literate readers, or add one line on how to read it **(heuristic)**.

---

## 2. By chart type

### 2.1 Bar
**When:** comparing magnitudes across categories. Most accurate and familiar; default when unsure.
- **Value axis starts at zero.** Bars are read by length; truncating exaggerates.
- **Sort by value**, unless categories have a natural order (weekdays, age bands).
- **Horizontal bars** for long names or many categories.
- Gap ≈ half the bar width **(heuristic)**.
- More than ~15 categories → top N + "Other", or a table **(heuristic)**.

| Variant | Comparable | Caution |
|---|---|---|
| Grouped | Items within a group | >3–4 per group gets hard |
| Stacked | Totals, and **only the bottom segment** | Middle segments lack a common baseline; put the key segment at the bottom |
| 100% stacked | Composition | Loses absolute amounts |
| Diverging | Agree/disagree, gain/loss | Good for Likert scales |
| Lollipop | Many bars with less ink | Same rules as bars |

### 2.2 Line
**When:** change over continuous time; trend, slope, turning points.
- **Zero baseline not required** (read by position and slope); mark a truncated axis.
- **≤ 4–5 lines** **(heuristic)**. Otherwise highlight one and gray the rest, or use **small multiples**.
- **Aspect ratio**: average slope near 45° gives the most accurate slope judgments (Cleveland 1988, banking). Distorting it fakes a surge or a plateau.
- **Break the line at missing data.** Connecting invents values.
- Show points when there are few (≤ ~5) or irregular intervals.
- Never connect non-ordinal categories with a line; a line implies in-between values.

**Avoid dual-axis charts.** Two arbitrary scales can manufacture any correlation. Alternatives: two vertically stacked charts sharing the x-axis, or index both to 100 at a base date.

### 2.3 Pie, donut
**When:** part-to-whole with **2–3 slices** and a rough impression ("more than half") is enough.
- Angle and area are inaccurate (Cleveland & McGill); similar slices can't be compared.
- ≤ 5 slices **(heuristic)**; otherwise bars.
- Start at 12 o'clock, largest first, clockwise.
- Only if parts sum to 100%.
- Don't compare multiple pies side by side; use 100% stacked bars.
- A donut can hold the total or key number in the center; no accuracy gain.

### 2.4 Area
- **Stacked area**: total and composition over time; only the bottom layer reads accurately. ≤ 4–5 layers **(heuristic)**.
- **Streamgraph**: strong impression, hard to read values. For exploration or mood.

### 2.5 Scatter
**When:** relationship between two numeric variables (correlation, clusters, outliers).
- Presumed cause on x, effect on y.
- Overplotting → transparency, jitter, hexbin, density contours.
- A trend line summarizes; it doesn't prove causation.
- **Label only outliers or points of interest.**
- Bubble size (third variable) is read as area, inaccurate; for impressions only.
- General readers may find scatters unfamiliar; add "further up and right means…".
- Template: `"type": "scatter"` with named axes (`xLabel`, `yLabel`); give `label` only to the points the text mentions (SKILL.md step 7).

### 2.6 Distribution
| Chart | Strength | Caution |
|---|---|---|
| Histogram | Intuitive shape (skew, peaks) | **Bin width changes the shape**; try 2–3 widths |
| Box plot | Compact group comparison | General readers don't know how to read it; hides bimodality |
| Dot plot / beeswarm | Shows every point | Overlaps with lots of data |
| Violin | Shape + group comparison | Expert readers |
| Ridgeline | Compare many distribution shapes | Shape, not values |

**Template:** a histogram is a vertical `bar` chart with the bins as `labels`, in order, equal width. Say the bin width in `.fig-sub`. The other distribution charts aren't available; describe the spread in a sentence (median, range, where most values fall) next to the histogram.

**Don't show only the mean.** Same mean, very different distributions (Anscombe 1973; Datasaurus, Matejka & Fitzmaurice 2017).

### 2.7 Uncertainty
- Error bars are misread even by researchers (Belia et al. 2005).
- Bars with error bars invite "values inside the bar are likelier" (within-the-bar bias, Newman & Scholl 2012).
- Alternatives:
  - **Quantile dotplots**: "x out of 20" frequency framing (Kay et al. 2016).
  - **Hypothetical Outcome Plots**: animate possible outcomes one at a time (Hullman et al. 2015).
  - A shaded band plus a sentence: "90% likely within this range".

### 2.8 Comparison-focused charts
| Chart | Use | Rule |
|---|---|---|
| Slopegraph | Change and rank change between two points | Exactly two time points; direct labels at both ends |
| Dumbbell | Gap between two values (last vs this year) | Sort by gap |
| Bump chart | Rank changes over many points | Shows rank only, discards values |
| Bullet chart (Few) | Actual vs target vs bands | Replaces gauges; compact and accurate |
| Waterfall | Decompose start → end into increases/decreases | Color up vs down; start/end bars distinct |

### 2.9 Part-to-whole
| Chart | When |
|---|---|
| 100% stacked bar | Compare composition across groups |
| Treemap | Hierarchical share with many items; area → low accuracy |
| Marimekko | Two categorical dimensions at once (market size × share) |
| Waffle (10×10) | Share as natural frequency |

### 2.10 Flow and relationships
| Chart | When | Caution |
|---|---|---|
| Sankey | Quantity flow between stages | Tangled with many nodes; color main flows only |
| Chord | Mutual flows among items | Hard to read; exploration |
| Heatmap | Values in a 2-D categorical matrix | **Order rows/columns by value or cluster**; alphabetical hides patterns |

### 2.11 Maps
- **Choropleths must use rates** (per capita, per 100k). Raw totals just map population.
- Large areas dominate visually; for population-driven topics use cartograms or hex tile maps.
- If location isn't central to the conclusion, use bars.

### 2.12 KPI tile
- One big number + **baseline** (vs last month / target) + direction (▲▼) + short sparkline.
- Color by meaning, not direction: rising cost is ▲ but bad.
- Gauges waste space; use a bullet chart (Few).

### 2.13 Small multiples
- Same chart type, **same scales**, in a grid (Tufte).
- Easier than 10 overlapping lines; compare by shape.
- Different scales distort comparisons; align them or state it.

---

## 3. Question → chart quick pick

| Question | First choice | Second | Avoid |
|---|---|---|---|
| Which is bigger? | Sorted bar | Lollipop, dot plot | Many-slice pie, 3D |
| How did it change over time? | Line | Bar (few periods) | Many-layer stacked area |
| What changed between two points? | Slopegraph, dumbbell | Grouped bar | |
| What's the composition? | Stacked / 100% stacked bar | Pie (2–3), treemap, waffle | Side-by-side pies |
| How is it distributed? | Histogram | Box plot, dot plot | Mean-only bar |
| Are two variables related? | Scatter | Heatmap (categorical) | Dual-axis line |
| How does it compare to a reference? | Diverging bar, bullet | Waterfall | Gauge |
| Where does it flow? | Sankey | Funnel (linear stages) | |
| Where does it happen? | Rate choropleth | Tile map | Total choropleth |
| How certain is it? | Quantile dotplot, band | Error bars + sentence | Point estimate only |

---

## 4. Implementation (Chart.js via the template)

- Write a chart spec, not Chart.js code. The template turns the spec into a Chart.js chart with theme colors, direct value labels, themed tooltips, and a redraw when the theme changes. Schema: SKILL.md step 7.
- Map the rules above onto the spec:
  - **one accent**: `highlight` colors one bar or series with the accent and grays the rest; without it, series take `c1…c4`.
  - **zero baseline**: bars always start at zero; for lines set `yMin` only when the range matters.
  - **direct labels**: on by default (bar values, line end labels); legends appear only where direct labels can't work (multi-series bars, doughnut).
  - **reference line**: `threshold: {value, label}` for a target or limit.
  - **sorting**: order `labels`/`data` yourself (by value unless there's a natural order).
- Pick the height class by content: `chart-box h-sm` (≤ 3 bars), default (most charts), `h-lg` (many categories).
- The template covers bar (including histograms), line, doughnut, and scatter. For other chart types (slopegraph, dumbbell, waterfall, small multiples), approximate with a supported type (a slopegraph is a two-point line chart; a dumbbell can be a table with in-cell values), or say in the report that the ideal chart type wasn't available.
- **Always include the numbers as a table** in `<details class="chart-data">`. It is the accessible alternative, the offline fallback (the template opens it automatically when Chart.js can't load), and where readers verify the values.
- `.fig-title` states the conclusion; `.fig-sub` gives units and period. Sources go in the final `section.sources` (SKILL.md step 7).

## 5. Checklist
- [ ] Title states the conclusion?
- [ ] Key comparison encoded by position or length?
- [ ] Bar value axis starts at zero?
- [ ] Sorted by value (when no natural order)?
- [ ] ≤ ~5 lines, ≤ ~7 category colors?
- [ ] One accent color?
- [ ] Direct labels instead of legend?
- [ ] Not color-only (color-blind safe)?
- [ ] No dual axes, 3D, truncated bar axes?
- [ ] Maps use rates?
- [ ] Distribution or uncertainty shown when the mean alone would mislead?
