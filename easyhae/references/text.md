# Writing text that is easy to understand

Text stacks in layers: word → sentence → paragraph → document. Fix top-down: if the document structure is wrong, polishing sentences won't help. **Revise document → paragraph → sentence → word.**

## Contents
1. Words
2. Sentences
3. Paragraphs and cohesion
4. Document structure
5. Examples
6. Analogies and metaphors
7. Numbers
8. Narrative
9. Limits of readability formulas
10. Checklist

---

## 1. Words

| Rule | Why | Example |
|---|---|---|
| Familiar words | Rare words lower fluency and make the whole text feel hard (Oppenheimer 2006) | "aforementioned" → "this" |
| One term per concept | A new term signals a new concept. "Avoid repetition" is bad advice for explanations. | Don't mix "user / customer / member" |
| Define jargon at first use | Pre-training principle (Mayer) | "MECE (mutually exclusive, collectively exhaustive)" |
| Concrete nouns | Concrete words are encoded verbally and visually (Paivio) | "system resources" → "memory" |
| Expand acronyms | Classic curse-of-knowledge symptom | |

### Turn nominalizations back into verbs
Williams (*Style*): make characters the subjects and actions the verbs.
- ✗ "There is a need for review of improvements to data processing speed."
- ✓ "We need to find ways to process data faster."

### Korean-specific problems (when writing Korean output)
| Problem | ✗ | ✓ |
|---|---|---|
| Chains of "~의" | 고객의 요청의 처리의 지연 | 고객 요청을 늦게 처리함 |
| Translationese | ~에 있어서, ~를 통해, ~에 대해 | ~에서, ~로, (delete) |
| Passive overuse | ~되어지다, ~하게 되었다 | ~했다 |
| "것이다" overuse | 중요한 것은 ~라는 것이다 | ~가 중요하다 |
| Stacked Sino-Korean nouns | 시스템 안정성 확보 방안 마련 | 시스템을 안정적으로 만들 방법을 정한다 |

---

## 2. Sentences

### 2.1 Length
- **One idea per sentence.**
- Plain-language guides suggest 15–20 words average in English; for Korean, about 40–60 characters **(heuristic)**.
- The real problem is **distance between subject and verb**. Korean puts the verb last, so a long middle hides the point until the end. Split long modifiers into a second sentence.
- Don't chop everything short: short sentences without connectives lose the logic (see §3).

### 2.2 Information placement (Gopen & Swan 1990)
- **Topic position (start)**: known info, linking back to the previous sentence.
- **Stress position (end)**: new or emphasized info. Readers weight what comes last.
- This makes a chain: the new info at the end of one sentence becomes the known start of the next (given-new, Clark & Haviland 1977).
  - "A cache keeps frequently used data **in memory**. Memory is **over 100× faster than disk**."

### 2.3 Positive and active
- Negatives are processed slower than positives; double negatives slower still (Clark & Chase 1972).
- Use active voice when the actor matters. Passive hides responsibility and causality.

### 2.4 Conditions and exceptions
- Several conditions → list or decision table, not a sentence.
- General rule first, exceptions after.

---

## 3. Paragraphs and cohesion

- **First sentence = the paragraph's claim.** Skimmers read only that.
- One claim per paragraph. 3–5 sentences on screen **(heuristic)**.
- **Keep causal and contrastive connectives** ("so", "because", "but", "for example").
- McNamara et al. (1996): low-knowledge readers understood far better with explicit cohesion; high-knowledge readers sometimes processed less-cohesive text more deeply (reverse cohesion effect). **When unsure of the reader, be explicit.**
- If "this" or "it" could refer to two things, repeat the noun.

---

## 4. Document structure

### 4.1 Write for skimming
- Web readers read roughly 20–28% of words on a page (Nielsen 2008), scanning in an F-pattern (Nielsen 2006).
- So:
  - Headings alone should tell the story. **Statement headings** ("Deploy moves to Friday") beat label headings ("Overview").
  - Front-load key words in paragraphs, list items, and headings. Readers often see only the first two words of a line (Nielsen 2009), so a heading starts with its topic: what the question the section answers is about, not whichever noun comes first in the sentence.
  - A sidebar TOC is for finding, not reading: long statement headings get a 1–3 word `data-toc` label (information scent, Pirolli & Card 1999). The statement stays in the heading, where it tells the story.
  - Keep list items grammatically parallel.

### 4.2 Hierarchy
- ≤ 3 levels deep **(heuristic)**. Need a 4th? Split the document.
- Long documents: summary and outline first (advance organizer).
- One document type per document (Diátaxis). Don't paste long reference tables into a tutorial.

### 4.3 Question headings
- Real reader questions as headings are easy to find: "When will I get my refund?"
- Only use FAQ format for genuine questions, not disguised talking points.

### 4.4 Comparison sections
A section that sets options side by side answers one of three questions. Decide which first: it fixes the heading and the TOC label, so they never need an exception.

| | Decided (justifies a choice) | Transition (what changed) | Open (reader chooses) |
|---|---|---|---|
| Reader's question | "Why do we do it this way?" | "What changed from before?" | "Which one should I pick?" |
| Example | why branch cut; why Redis | cherry-pick → branch cut; old → new pricing | pricing plans; use a feature flag or not |
| Heading | Starts with the **chosen option and its benefit**: "release를 시점으로 떼어내면 이력이 한 줄로 이어지고, cherry-pick으로 고르면 갈라집니다" | **Before → after**: "cherry-pick에서 branch cut으로 바꿔 이력이 한 줄로 이어집니다" | Starts with the **criterion that splits the options**: "트래픽이 월 1억을 넘으면 B가 싸집니다" |
| TOC label | The chosen option or the reason: "Redis를 쓰는 이유" | The change: "branch cut 전환" | "A vs B", "요금제 비교" |
| Table columns | criteria → rejected options → **chosen** (rightmost, highlighted) | criteria → before → **after** (rightmost, highlighted) | criteria → options → **recommendation** if any (rightmost, highlighted); otherwise no highlight |
| Other options | Objective: their real strengths get rows too, and the chosen option's costs are named | What the old way did well, if anything | One line each on when it fits |
| Extra | One line on what would reopen the decision ("배포가 매일로 바뀌면 다시 검토") | What readers must do differently now | — |

- The heading carries the section's topic (§4.1), so in a decided comparison it starts with the chosen option.
- The table always reads left to right toward the outcome: the chosen option sits to the right of what it was weighed against, like a result column to the right of its inputs (`table.md` §4). The same place in every comparison table means readers learn where to look.
- Weakening the rejected option (a straw man) costs trust with readers who have used it. Saying it was considered and why it lost is the usual shape of a decision record (ADR).
- A table where the chosen option wins every row is usually missing criteria, not proof. Look for what the alternatives do better (flexibility, speed to start, fewer rules for the team) and what the choice demands; a trade-off the reader can see is what makes the choice believable. `lint` warns when `data-eval` marks show a one-sided table.

---

## 5. Examples

| Technique | What | Source |
|---|---|---|
| Prototypical first | First example = most typical; edge cases later | Rosch (prototype theory) |
| Vary examples | 2–3 examples, different surface, same structure → reader extracts the rule. One example → surface mistaken for principle | Gick & Holyoak 1983 |
| Include non-examples | "This counts, this doesn't" side by side sets the boundary | Bransford & Schwartz (contrasting cases) |
| Worked examples | Show step-by-step solutions to novices; gradually blank steps (fading) | Sweller; Renkl |
| Concrete → abstract | Concrete case → simplified model → formula | Fyfe et al. 2014 |

Placement: **claim → example → restate claim.** A pile of examples alone loses what they exemplify.

---

## 6. Analogies and metaphors

### 6.1 When analogies work (Gentner 1983, structure mapping)
Analogies work when **relations** map, not surface features.
- ✓ "Voltage is water pressure, current is flow, resistance is a narrow pipe." Same relational structure as Ohm's law.
- ✗ "An atom is like a solar system." Surface similarity; electrons don't orbit. Creates misconceptions.

### 6.2 Procedure (Glynn, Teaching-With-Analogies)
1. Introduce the target.
2. Cue the familiar analog.
3. Identify relevant features.
4. **Map them explicitly**: "A corresponds to B."
5. **Say where the analogy breaks.**
6. Draw conclusions.

Skipping 4 and 5 lets readers transfer wrong properties.

### 6.3 Metaphors frame thinking
- Lakoff & Johnson: abstract concepts are understood through concrete experience ("time is money").
- Thibodeau & Boroditsky (2011): describing crime as a "beast" vs a "virus" shifted policy choices toward enforcement vs prevention.
- Metaphors are **not neutral**. Check for unintended implications.

### 6.4 When not to use analogies
- The reader already knows the target (expertise reversal).
- Precision documents (contracts, specs, references).
- The reader doesn't know the analog either. Pick analogs from the reader's world.

---

## 7. Numbers

| Technique | What | Source |
|---|---|---|
| Natural frequencies | "90 out of 100 people" beats "90%" for probabilistic reasoning | Gigerenzer & Hoffrage 1995 |
| Give absolute risk | Not just "risk up 50%" but "2 → 3 in 10,000" | Gigerenzer |
| Round | Keep only the digits needed to compare: "~12.3M" | Ehrenberg 1977 (2 effective digits) |
| Baseline | vs last month / industry average / target | |
| Familiar units | "about 3 per day", "10 football fields" | |
| Consistent units | Don't mix units or formats in one text | |
| % vs %p | 10% → 12% is "+2 percentage points" and "+20%". Don't mix. | |

More than 3 numbers in a sentence → move them to a table **(heuristic)**.

---

## 8. Narrative
- Narrative text is read faster and remembered better than expository text (Graesser et al.).
- Skeleton: **character → goal → obstacle → action → result.** Works for incident reports, case studies, product intros.
- Narrative is chronological, so the conclusion drifts to the end. For decision documents, state the conclusion first and use the story as evidence.

---

## 9. Limits of readability formulas
- Formulas (Flesch etc.) count sentence and word length only; they ignore order, cohesion, background knowledge.
- Chopping sentences to hit a score removes connectives and can make text harder.
- Use them as a warning light; the real test is a reader explaining it back.

---

## 10. Checklist
- [ ] Do the headings alone tell the story (statement headings)?
- [ ] Comparison sections: kind decided by the question (decided / transition / open); heading and TOC follow that kind; chosen option in the rightmost table column?
- [ ] Does each paragraph open with its claim?
- [ ] One term per concept?
- [ ] Sentences go known → new?
- [ ] Subject and verb close together?
- [ ] Causal connectives present?
- [ ] Nominalizations turned back into verbs?
- [ ] No double negatives?
- [ ] Example for each abstract claim; multiple examples vary in surface?
- [ ] Analogies: mapping stated and breaking point stated?
- [ ] Numbers have a baseline; many numbers moved to a table?
