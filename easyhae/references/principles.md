# Principles of understandability

Sources are cited as (Author Year). **(heuristic)** marks practitioner rules of thumb without direct experimental evidence.

## Contents
1. Why people find things hard
2. General principles
3. Ordering
4. Form selection overview
5. Master checklist

---

## 1. Why people find things hard

### 1.1 Mechanisms

| Cause | What happens | Source |
|---|---|---|
| Working-memory overload | People hold about 4 chunks at once (not 7±2). Beyond that, earlier content is lost. | Miller 1956, Cowan 2001 |
| Extraneous load | Effort caused by presentation, not content: flipping between legend and chart, shifting terms, decoration. | Sweller, Cognitive Load Theory |
| Intrinsic load | Elements that only make sense together. Cannot be removed, only sequenced. | Sweller (element interactivity) |
| Missing schema | With no prior knowledge to attach to, facts stay isolated. | Bartlett, Ausubel |
| Curse of knowledge | Experts cannot imagine not knowing; they skip steps and definitions. | Camerer et al. 1989, Heath & Heath |
| Missing links | The reader must infer "because / so". Low-knowledge readers stall. | Kintsch; McNamara et al. 1996 |
| Given-new violation | Starting with the unknown forces readers to hold it without a place to attach it. | Clark & Haviland 1977 |
| Unclear purpose | Without knowing why they read, readers cannot weight importance. | Minto; BLUF |
| Too abstract | Principles without examples do not stick. | Paivio (dual coding), Bruner |
| Form–task mismatch | Chart for exact lookup, table for trend → mental conversion. | Vessey 1991 (Cognitive Fit) |
| Low processing fluency | Small type, low contrast, long sentences, rare words feel hard and less credible. | Oppenheimer 2006 |

### 1.2 Diagnose by symptom

| Reader says | Likely cause | Fix |
|---|---|---|
| "So what's the point?" | Conclusion buried | Conclusion first (BLUF, pyramid) |
| "Why is this here?" | Details before big picture | Advance organizer: map or outline first |
| "Wait, what was before?" | Overload | 3–5 chunks, summary per step |
| "Is this term the same as that one?" | Inconsistent terms | One term per concept, define at first use |
| "I get the words but not the feel" | Too abstract | Concrete example, analogy, numeric case |
| "Why does that happen?" | Missing causal step | Spell out the intermediate step |
| Stops at a chart or table | Wrong form or extraneous load | Change form; direct labels instead of legend |

---

## 2. General principles

### Mayer's multimedia principles
| Principle | Rule |
|---|---|
| Coherence | Remove interesting-but-irrelevant extras and decoration. |
| Signaling | Use headings, bold, arrows to cue structure and key points. |
| Spatial contiguity | Put text next to the graphic it explains; direct labels over legends. |
| Temporal contiguity | Present words and pictures together. |
| Segmenting | Split into reader-paced units. |
| Pre-training | Introduce key terms and parts first. |
| Redundancy | Don't repeat identical content in text, narration, and image at once. |
| Multimedia | Words + pictures beat words alone. |

### Others
- **Chunking**: 3 groups × 2–3 items beats a flat list of 7.
- **Concreteness fading**: concrete example → pattern → abstract rule (Fyfe et al. 2014).
- **Known → unknown**: analogies work only when *relations* map, not surface features (Gentner 1983).
- **Worked examples**: novices learn more from worked solutions; experts get less or negative benefit (expertise reversal, Kalyuga et al. 2003). Adjust to the reader.
- **Gestalt**: proximity and similarity create grouping; layout alone can carry structure.
- **Plain language**: one idea per sentence, active voice, everyday words, lists.
- **SUCCESs** (Heath & Heath): simple, unexpected, concrete, credible, emotional, stories.

**Not supported by evidence**: matching "learning styles" (visual/auditory learners) (Pashler et al. 2008). Choose form by the *content's shape*, not the reader's supposed style.

---

## 3. Ordering

### 3.1 Frameworks
| Framework | Sequence | Fits |
|---|---|---|
| Pyramid principle (Minto) | Conclusion → ~3 supporting points → details; each level MECE | Reports, proposals, decisions |
| BLUF | Bottom line and ask in the first line | Email, chat, short updates |
| SCQA (Minto) | Situation → Complication → Question → Answer | Intros when reader has no sense of the problem |
| Inverted pyramid | Most important → least; cuttable anywhere | Announcements, release notes |
| Advance organizer (Ausubel) | Frame/analogy first, then details | Unfamiliar topics, long documents |
| Visual information-seeking mantra (Shneiderman 1996) | Overview → zoom & filter → details on demand | Dashboards, exploration |
| Progressive disclosure | Basics visible, advanced behind expansion | Docs, settings, onboarding |
| Given-new | Each sentence/paragraph starts with known info, ends with new | Sentence-level flow |
| ADEPT (BetterExplained) | Analogy → Diagram → Example → Plain English → Technical definition | Concept explanations |
| Problem → cause → solution → effect | Causal chain | Incident reports, improvement proposals |
| Diátaxis (Procida) | Keep tutorial, how-to, reference, explanation separate | Technical documentation |

### 3.2 Order by purpose
| Purpose | Order |
|---|---|
| Decision | Conclusion & ask → options → evidence → risks → details |
| Status | One-line status → changes & issues → next actions → numbers |
| Teach | Why needed → big picture → example → principle → exceptions |
| How-to | Goal & result → prerequisites → numbered steps → verification → troubleshooting |
| Persuade | Relatable situation → problem → solution → evidence → objections → CTA |
| Incident | Impact → current state → timeline → cause → prevention |
| Compare | Criteria → table → recommendation → detail per criterion |
| Reference | Fixed, findable structure (alphabetical, by category) |

### 3.3 Rules
1. Answer the reader's first question first ("So what?", "What do you need from me?").
2. Define a term right before its first use, not in a block at the top.
3. One ordering logic per level (time, importance, or structure — not mixed).
4. In long flows, add signposts: "We've seen A; now B."

---

## 4. Form selection overview

| Content | Form | Why |
|---|---|---|
| Argument, reasons, conditions | Prose | Causality and conditions need sentences |
| Ordered steps | Numbered list | Shows order and progress |
| Unordered items (3–7) | Bullets | Scannable |
| Exact lookup, multi-attribute comparison | Table | Best for value lookup (Vessey 1991) |
| Patterns, trends, shares, magnitudes | Chart | Shape is perceived instantly |
| Structure, relations, flow, space | Diagram | Shows non-linear connections at once |
| A single headline number | KPI tile + baseline | Always add "vs last month" etc. |

---

## 5. Master checklist

**Before**
- [ ] Who is the reader and what do they already know?
- [ ] What should they do or decide after reading?
- [ ] Can the whole thing be said in one sentence?

**Structure**
- [ ] Conclusion or ask on the first screen?
- [ ] ≤ 3–5 chunks per unit?
- [ ] Each level MECE and following one ordering logic?

**Sentences**
- [ ] One term per concept, defined at first use?
- [ ] Known → new within sentences?
- [ ] Example for each abstract claim? No skipped causal steps?

**Visuals**
- [ ] Form matches content shape?
- [ ] Chart/table titles state the conclusion? One highlight? Direct labels?

**Validation**
- [ ] Could a reader with no background explain it back? (teach-back)
