# Audience profiles

Who reads the page decides which words need explaining, which examples land, what to put first, and how long a sentence can be. This file turns a stated reader into concrete settings.

Read it in step 2. Use the result in every later step, and score against it in step 8.

## 1. Two axes

An audience has up to two parts:

| Axis | Controls | Values |
|---|---|---|
| **Age** | *How* it is said: sentence length, vocabulary register, tone, font size, how much is hidden behind clicks | `child`, `teen`, `adult` (default), `senior` |
| **Role** | *What* is said: which terms count as known, what to lead with, which details matter, which examples land, the likely purpose | `general` (default), `ceo`, `planner`, `developer`, or any other role (§4) |

They combine. "부모님께 보여 드릴 은퇴 자금 설명" is `senior` + `general`. "60대 대표님 보고용" is `senior` + `ceo`. When the two pull in different directions, age wins for wording and presentation, and role wins for content and emphasis.

### Default: everyone

If the user names no reader, use **`adult` + `general`**. Write for anyone: a careful adult with no background in the topic.

- Define every term that a newspaper reader wouldn't know, at first use.
- Draw examples from daily life, not from the field.
- Don't assume the reader will click anything.

Say in the final message that you assumed this default, and how to ask for a different reader.

## 2. Recognizing the reader in a request

Map what the user says to the axes. Examples:

| User says | Age | Role |
|---|---|---|
| (nothing about the reader) | adult | general |
| "초등학생도 알게", "아이에게", "for my 10-year-old" | child | general |
| "중학생용", "고등학생에게", "for teens" | teen | general |
| "부모님께", "어르신용", "할머니도 알게", "60대 이상" | senior | general |
| "대표님 보고용", "경영진", "임원", "CEO", "투자자에게" | adult | ceo |
| "기획자에게", "PM용", "PO", "서비스 기획" | adult | planner |
| "개발자용", "엔지니어", "신입 백엔드 개발자", "for devs" | adult | developer |
| "디자이너에게", "마케터용", "영업팀", "간호사", "변호사" | adult | other role (§4) |

The user may also write it explicitly, e.g. `독자: 개발자, 30대` or `audience: senior ceo`.

If the request names a role at a specific level ("신입 개발자", "시니어 기획자"), keep the role and adjust the known-terms list (§3.2, §4) by experience: a junior knows the basics of the field, a senior knows its jargon.

If the reader is vague and the guess would change the page a lot (for example "팀에 공유할 거야" for a mixed team), use the default and say so instead of asking.

## 3. Profiles

### 3.1 Age

| | `child` (about 8–12) | `teen` (about 13–18) | `adult` (default) | `senior` (about 60+) |
|---|---|---|---|---|
| **Sentence length** (lint limit) | Korean ≤ 40 chars, English ≤ 15 words | Korean ≤ 60 chars, English ≤ 20 words | Korean ≤ 80 chars, English ≤ 30 words (role may tighten) | Korean ≤ 60 chars, English ≤ 20 words |
| **Vocabulary** | Everyday words only. No jargon; if a term is unavoidable, explain it in the sentence, not only in a tooltip. | Plain words. Subject terms are OK if defined at first use. | Per role. | Plain words. Use native Korean words over English loanwords and acronyms ("앱 설치" not "APK 설치", "비밀번호" not "PW"); if an English term is unavoidable, give the Korean meaning right next to it. |
| **Tone (Korean)** | 해요체, friendly, "우리" | 해요체 or 한다체 | 한다체 or 합니다체 | 합니다체, respectful, no slang or trend words |
| **Examples and analogies** | School, home, games, animals, food | School, phones, games, sports, part-time jobs | Per role | Household, bank, hospital, market, family; things they have done for decades |
| **Load** | 1 idea per section, ≤ 3 items per list, 1 visual per idea | ≤ 4 items per unit | ≤ 5 items per unit | ≤ 4 items per unit |
| **Forms** | Pictures and numbered steps over tables. Tables ≤ 3 columns. Charts only as simple bars. | As adult, simpler charts | Any | Prefer prose and numbered steps. Tables ≤ 4 columns. Large, labeled charts. |
| **Interaction** | No expert toggle. Nothing essential behind hover. | Normal | Normal | Fewer controls. Put definitions inline (in parentheses) as well as in tooltips. No hover-only meaning. |
| **Template** | `<html data-audience="child">` (larger text) | — | — | `<html data-audience="senior">` (larger text, bigger buttons) |

### 3.2 Role

| | `general` (default) | `ceo` (executives, owners, investors) | `planner` (PM, PO, service planner) | `developer` (engineers) |
|---|---|---|---|---|
| **Leads with** | What it is and why it matters to them | The decision, its cost, and the risk: money, time, people, customers | What changes for users, scope, priority, dependencies, schedule | How it works and what to do: interfaces, data, constraints, edge cases |
| **Known terms** (don't define) | Words a newspaper reader knows | Business terms: 매출, 이익, ROI, KPI, 시장, 경쟁사, 투자 | Product terms: 사용자 흐름, MVP, 백로그, 스프린트, A/B 테스트, 와이어프레임, KPI | Engineering terms: API, DB, 캐시, 배포, 리팩터링, 테스트, 큐; framework names |
| **Translate** | Every field term | Technical terms into business impact ("캐시 도입" → "같은 화면을 다시 열 때 10배 빨라져 이탈이 줄어든다") | Technical terms into user-visible behavior and effort | Business and product terms into system requirements; don't over-explain basics |
| **Detail level** | Concept and consequence | One screen: conclusion, options, numbers, ask. Technical detail goes in `data-level="expert"` or is cut | Flows and edge cases users will hit; technical internals only where they change scope or schedule | Precise: names, versions, code, data shapes, failure modes. Expert content is the main content |
| **Examples** | Daily life | Comparable business cases, money and time figures | User scenarios, screens, journeys | Code snippets, request/response, logs, commands |
| **Likely purpose** | `teach` | `decision` or `status` | `compare`, `decision`, or `howto` | `teach`, `howto`, or `reference` |
| **Favored forms** | Prose + one diagram | KPI tiles with baselines, option comparison table, one chart | User-flow diagram, comparison table, stepper | Sequence/architecture diagram, code blocks, reference table |
| **Sentence length** | Age default | Age default, tighter is better: Korean ≤ 60 chars, English ≤ 20 words | Age default | Age default |
| **Template** | — | — | — | `<html data-audience="developer">` (page opens in the expert level) |

Role defaults are starting points. If the user's material or request contradicts them (a CEO who asks "how does the cache work internally?"), follow the request.

## 4. Any other role

For a role not in the table (designer, marketer, sales, nurse, lawyer, teacher, student of X…), build the same five lines before writing:

1. **Leads with**: what this person needs to do their job with this information.
2. **Known terms**: the vocabulary of their field. Use it; don't define it.
3. **Translate**: terms from *other* fields into their terms (for a designer: "API 응답 지연" → "버튼을 눌러도 1~2초 동안 화면이 멈춰 보임").
4. **Examples**: situations from their daily work.
5. **Likely purpose** and **favored forms**.

Write these five lines into your notes (step 2) so the scoring pass can check against them.

## 5. Show the audience on the page

Don't write the reader into the page (not in the title, subtitle, or body). The page should simply read right for them. Record the reader only as a short tag at the end of the file name: `<slug>-general.html` for the default, otherwise the non-default parts joined by `-`, e.g. `-senior`, `-ceo`, `-senior-ceo`, `-developer`, `-designer`.

For `child` and `senior` in Korean, label the summary box `핵심 요약` instead of `TL;DR`: `<div class="tldr"><strong>핵심 요약</strong>…`.

Set `data-audience` on `<html>` when the profile has a template setting (`child`, `senior`, `developer`). Combine with spaces for two axes: `data-audience="senior ceo"`. Lint reads it to pick the sentence-length limit.

## 6. Checklist (used in scoring)

- [ ] Every term outside the profile's known-terms list is defined at first use, in words the reader already has.
- [ ] No term inside the known-terms list is over-explained (developers don't need "API는 프로그램끼리 대화하는 창구").
- [ ] Examples and analogies come from the reader's world (§3 examples row).
- [ ] The page leads with what this reader cares about (§3 "leads with").
- [ ] Sentence length fits the profile (lint uses `data-audience`).
- [ ] Tone and register fit the age (Korean 해요체/합니다체/한다체).
- [ ] Forms and load fit the profile (child: no wide tables; ceo: one-screen conclusion).
- [ ] The reader is not named on the page; the file name carries the reader tag, and the final message states the reader.
