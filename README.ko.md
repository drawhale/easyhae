# easyhae

[English](README.md) · **한국어**

자료 더미를 **정한 독자가 한 번 읽고 이해하는 HTML 페이지 한 장**으로 바꾸는 [Claude Code](https://claude.com/claude-code) 스킬입니다. 다 만든 페이지는 채점하고, 기준을 넘을 때까지 고칩니다.

파일, 폴더, 링크, 붙여 넣은 글을 알려 주고 "이해하기 쉽게 설명해줘", "쉽게 풀어서 설명해줘", "한눈에 보이게 정리해줘", "explain this simply"처럼 말하면 동작합니다.

## 결과 페이지

- **결론이 먼저 나옵니다.** 제목이 곧 결론 한 문장이고, 맨 위에 TL;DR 상자가 있습니다. 소제목도 주장 문장이라 소제목만 훑어도 흐름이 읽힙니다.
- **내용의 모양에 맞는 형식을 씁니다.** 이유는 문단, 단계는 번호 목록, 정확한 값은 표, 추세는 차트, 구조는 다이어그램으로 보여 줍니다.
- **라이트/다크 테마**를 오른쪽 위 아이콘 버튼으로 바꿉니다. 고른 테마는 다음에 열어도 유지됩니다.
- **인터랙션은 독자가 하려는 일이 있을 때만 넣습니다.** 용어 툴팁, 글·다이어그램·표 사이 연결 강조, 단계 넘기기 다이어그램, 정렬·검색 표, 기본/자세히 전환이 있습니다.
- **그림 한 장으로 부족하면 시뮬레이터를 넣습니다.** 입력값이나 상황에 따라 결과가 달라지는 내용("적중률이 50%로 떨어지면?")은 조절 장치 1~3개, 바로 바뀌는 결과와 그 뜻을 풀어 주는 한 문장, 주요 경우를 모은 표로 보여 줍니다. 이 표 덕분에 인쇄해도 내용이 남고, 계산이 표와 어긋나면 바로 드러납니다. 단계마다 상태가 바뀌는 과정은 단계 목록(조작 영역)과 단계별로 다시 그려지는 미리보기 영역을 나눠 보여 주는 단계형 시뮬레이터로 만듭니다.
- **아무것도 누르지 않아도 읽힙니다.** 결론, 핵심 숫자, 큰 구조는 항상 화면에 보이고, 인쇄해도 남습니다.

## 독자 정하기

페이지는 읽는 사람에 맞춰 용어와 설명 방식을 바꿉니다. 요청에 독자를 말로 적으면 되고, 적지 않으면 **누구나** 읽을 수 있게 만듭니다.

| 기준 | 선택지 | 바뀌는 것 |
|---|---|---|
| 연령대 | 어린이 · 청소년 · 성인(기본) · 시니어 | 문장 길이, 어휘와 외래어, 말투, 예시를 가져오는 분야, 글자와 버튼 크기 |
| 직군 | 일반(기본) · CEO/경영진 · 기획(PM) · 개발자 · 그 밖의 직군 | 맨 앞에 둘 내용, 설명 없이 쓰는 용어와 풀어 쓰는 용어, 자세한 정도, 자주 쓰는 차트·다이어그램 |

두 기준은 함께 쓸 수 있습니다. 예를 들어 "60대 대표님 보고용"은 시니어 + CEO입니다.

- *"우리 부모님도 알게 설명해줘"* → 시니어: 짧은 문장, 설명 없는 영어 약어 금지, 큰 글자
- *"대표님 보고용으로 정리해줘"* → CEO: 결정·비용·위험을 먼저, 기술 내용은 사업 영향으로 바꿔 설명
- *"신입 개발자용으로 풀어줘"* → 개발자: 개발 용어는 그대로, 코드와 다이어그램 중심, '자세히' 모드로 열림
- *"디자이너에게 설명해줘"* → 그 밖의 직군: 스킬이 그 직군의 필요, 쓰는 용어, 업무 속 예시를 정리한 뒤 맞춰 씀

채점도 정한 독자를 기준으로 하고, `lint`는 그 독자의 문장 길이 기준을 적용합니다. 독자별 설정은 [`easyhae/references/audience.md`](easyhae/references/audience.md)에 있습니다.

## 동작 방식

9단계를 세 묶음으로 진행합니다.

| 묶음 | 단계 |
|---|---|
| 이해하기 | 1. 자료 모으기 · 2. 독자, 목적, 결론 한 문장 정하기 · 3. 그 독자에게 어려운 지점 찾기 |
| 설계하기 | 4. 목적에 맞는 순서 정하기 · 5. 덩어리마다 형식 고르기 · 6. 필요한 인터랙션만 넣기 |
| 만들고 확인하기 | 7. 템플릿으로 HTML 만들기 · 8. 채점하고 고치기(최대 3번) · 9. 보고 |

### 채점과 수정

버전마다 12개 항목(A~L)을 0/1/2점으로 채점합니다. 점수마다 근거를 인용해야 하고, 근거가 없으면 0점입니다.

> A 결론 · B 순서 · C 정보량 · D 문장 · E 예시와 비유 · F 형식 선택 · G 표 · H 차트 · I 다이어그램 · J 인터랙션 · K 정확성 · L 화면과 접근성

문서 목적에 따라 항목별 가중치와 기준 점수가 다릅니다.

| 목적 | 기준 점수 | 가중치를 높인 항목 |
|---|---:|---|
| decision (의사결정) | 85 | A ×3, B ×2, F ×2 |
| teach (개념 설명) | 85 | E ×3, B, D, I ×2 |
| howto (따라 하기) | 85 | B ×3, C, D ×2 |
| incident (장애 보고) | 85 | K ×3, A, B ×2 |
| compare (비교) | 85 | G ×3, A, F ×2 |
| status (상태 보고) | 80 | A, G, H ×2 |
| persuade (설득) | 80 | A, B, E ×2 |
| reference (레퍼런스) | 75 | C, F, G ×2 |

점수와 상관없이 지켜야 하는 필수 조건이 세 개 있습니다. 정확성(K)은 2점이어야 하고, 결론(A)은 1점 이상, 화면(L)도 1점 이상이어야 합니다.

기준에 못 미치면 잃은 점수가 큰 항목부터 한 번에 최대 3개를 고친 뒤, 모든 항목을 처음부터 다시 채점합니다. 세 번 고쳐도 못 넘으면 점수가 가장 높은 버전을 내고, 무엇이 모자라는지 보고합니다.

기계적으로 할 수 있는 부분은 `scripts/easyhae_eval.py`가 맡습니다.

```sh
python3 easyhae/scripts/easyhae_eval.py lint page.html     # TL;DR 누락, 라벨형 소제목, 긴 문장, 번역투, 차트 스펙 오류, 가로로 넓은 다이어그램 등
python3 easyhae/scripts/easyhae_eval.py score scores.json  # 가중 점수, 필수 조건, 통과 여부, 다음에 고칠 항목
```

## 라이브러리

템플릿은 버전을 고정한 라이브러리 세 개를 jsDelivr에서 불러옵니다. 용량이 작고 인터랙션이 좋은 것으로 골랐습니다.

| 용도 | 라이브러리 | 크기 (gzip) |
|---|---|---|
| 차트 | Chart.js 4.6.3 | 약 73KB |
| 다이어그램 | Mermaid 13.0.0 (ESM, 다이어그램이 있을 때만 로드) | 시작 약 33KB + 필요할 때 추가 로드 |
| 표 | simple-datatables 10.4.0 | 약 26KB |

화면 색은 [Radix Colors](https://www.radix-ui.com/colors)의 slate·blue를 씁니다. 데이터 색은 Okabe-Ito와 Paul Tol 팔레트를 테마마다 조정해서, 두 배경 모두에서 대비가 충분하게 했습니다.

라이브러리를 CDN에서 불러오므로 처음 열 때 인터넷이 필요합니다.

## 설치

스킬은 `easyhae/` 폴더 하나입니다. 공개 표준인 [Agent Skills](https://agentskills.io) 형식(`name`과 `description`이 들어간 `SKILL.md`가 있는 폴더)을 따르므로, 아래 에이전트 모두에서 같은 폴더를 그대로 씁니다. 저장소의 다른 파일은 실행에 필요 없습니다.

필요한 것: 채점 스크립트를 돌릴 `python3`(표준 라이브러리만 사용), 그리고 만들어진 페이지를 열 때의 인터넷 연결(Chart.js, Mermaid, simple-datatables를 jsDelivr에서 불러옴).

Claude Code는 GitHub에서 바로 설치할 수 있습니다(다음 절). 그 밖의 설치는 먼저 폴더를 받습니다.

```sh
git clone https://github.com/drawhale/easyhae.git
cd easyhae
```

그다음 에이전트의 스킬 폴더에 복사(`cp -r`)하거나 링크(`ln -s`)합니다. 링크하면 `git pull`만으로 스킬이 업데이트됩니다.

### Claude Code

**GitHub에서 바로 설치 (추천).** 이 저장소는 Claude Code 플러그인 마켓플레이스라서 clone할 필요가 없습니다. Claude Code 세션에서 입력합니다.

```
/plugin marketplace add drawhale/easyhae
/plugin install easyhae@easyhae
```

Claude Code 2.1.275 이상에서는 한 줄로도 됩니다: `/plugin install easyhae --marketplace drawhale/easyhae`. 터미널에서는 `claude plugin marketplace add drawhale/easyhae`, `claude plugin install easyhae@easyhae`를 씁니다. 프로젝트 설정으로 팀과 공유하려면 `--scope project`를 붙입니다.

플러그인 스킬에는 플러그인 이름이 앞에 붙으므로 직접 부를 때는 `/easyhae:easyhae`를 씁니다. 평소처럼 말로 요청해도 됩니다. 업데이트는 `claude plugin update easyhae@easyhae` 또는 `/plugin` → Installed에서 합니다. 외부 마켓플레이스는 기본으로 자동 업데이트되지 않습니다.

**직접 설치.** 폴더를 복사하거나 링크합니다.

```sh
# 내 모든 프로젝트에서 쓰기
mkdir -p ~/.claude/skills && ln -s "$(pwd)/easyhae" ~/.claude/skills/easyhae
# 한 프로젝트에서만 쓰기 (커밋하면 팀과 공유됨)
mkdir -p .claude/skills && cp -r easyhae .claude/skills/easyhae
```

새 세션을 열고 *"이 폴더 내용을 이해하기 쉽게 설명해줘"*, *"이 RFC를 신입 프론트엔드 개발자용으로 쉽게 풀어줘"*처럼 요청하거나, `/easyhae`(직접 설치) 또는 `/easyhae:easyhae`(플러그인 설치)로 직접 부릅니다.

### Claude 앱 (claude.ai, Claude Desktop)

`easyhae/`가 압축 파일의 맨 위에 오도록 압축한 뒤 **Settings → Capabilities → Skills**에서 올립니다. 채점 스크립트가 돌려면 코드 실행이 켜져 있어야 합니다.

```sh
zip -r easyhae.zip easyhae
```

### 다른 에이전트

| 에이전트 | 개인용 (모든 프로젝트) | 프로젝트용 |
|---|---|---|
| OpenAI Codex | `~/.agents/skills/easyhae` (이전 버전: `~/.codex/skills/easyhae`) | `.agents/skills/easyhae` |
| Gemini CLI | `~/.gemini/skills/easyhae` | `.gemini/skills/easyhae` 또는 `.agents/skills/easyhae` |
| GitHub Copilot | `~/.copilot/skills/easyhae` | `.github/skills/easyhae` |
| Cursor | `~/.cursor/skills/easyhae` | `.cursor/skills/easyhae` |
| OpenCode | `~/.agents/skills/easyhae` | `.agents/skills/easyhae` |

Codex 예:

```sh
mkdir -p ~/.agents/skills && ln -s "$(pwd)/easyhae" ~/.agents/skills/easyhae
```

Gemini CLI는 `gemini skills link ./easyhae`로 링크를 대신 만들 수 있습니다. 스킬이 아직 실험 기능인 버전에서는 설정에서 먼저 켜야 합니다.

스킬 폴더 위치는 에이전트 버전에 따라 바뀝니다. 위 표는 2026년 12월 기준 각 에이전트 문서를 따른 것입니다. 스킬이 보이지 않으면 쓰는 에이전트 문서에서 현재 스킬 폴더 위치를 확인하세요.

### 스킬을 지원하지 않는 에이전트

폴더를 프로젝트 안 아무 곳에 두고, 에이전트 지침 파일(`AGENTS.md`, `.cursorrules`, `CLAUDE.md` 등)에서 가리키게 합니다.

```md
쉽게 설명해 달라거나 이해하기 쉽게 정리해 달라고 하면
`easyhae/SKILL.md`를 읽고 그 작업 흐름을 따른다. 안의 경로는 `easyhae/` 기준이다.
```

### 쓰는 법

자료(파일, 폴더, 링크, 붙여 넣은 글)를 알려 주고 "이해하기 쉽게 설명해줘", "한눈에 보이게 정리해줘", "explain this simply", "ELI5"처럼 말하면 됩니다. 결과는 다운로드 폴더의 `~/Downloads/easyhae/<slug>-<독자>.html`에 저장됩니다(예: `dns-general.html`, `redis-cache-ceo.html`). 다운로드 폴더가 없거나 에이전트가 거기에 쓸 수 없으면(샌드박스, 원격 접속) 작업 폴더의 `./easyhae-output/`에 저장하고, 마지막 메시지에서 알려 줍니다. 다른 곳에 저장하려면 요청에 경로를 적습니다. 독자는 파일 이름에만 남고 페이지에는 적지 않습니다. 출처는 외부 자료(웹 페이지, 논문, 공개 문서)를 참고했을 때만 문서 맨 끝에 모아 두고, 로컬 파일이나 붙여 넣은 자료는 적지 않습니다. 마지막 메시지에 점수 기록이 함께 나옵니다.

### 페이지가 깨져 보일 때

브라우저로 HTML을 엽니다. 글씨가 안 보이거나, 다이어그램이 검게 칠해지거나, 표 테두리가 없으면 보는 쪽이 콘텐츠 보안 정책(CSP)으로 인라인 스타일과 스크립트를 막고 있을 가능성이 큽니다. 이때는 HTTP로 띄워서 엽니다.

```sh
cd ~/Downloads/easyhae && python3 -m http.server 8000   # 또는 페이지가 저장된 폴더
```

## 폴더 구성

```
.claude-plugin/
  marketplace.json       Claude Code 플러그인 마켓플레이스 (플러그인 하나: easyhae/)
easyhae/                 스킬
  SKILL.md               작업 흐름 (9단계)
  references/            독자 설정(audience)과 형식별 규칙: principles, text, table, chart, diagram, interactive, rubric
  assets/template.html   테마가 적용된 페이지 템플릿 (CSS, JS, 라이브러리 로딩)
  scripts/easyhae_eval.py  lint + 채점
  evals/evals.json       테스트 프롬프트
```

## 배경

규칙은 인지 부하 이론, Mayer의 멀티미디어 원칙, 피라미드 원칙·BLUF·SCQA, 구정보→신정보 순서, Cleveland & McGill의 그래프 지각 순위, Moody의 *Physics of Notations*, Yi 외의 인터랙션 의도 분류를 참고했습니다.
