# easyhae

[English](README.md) · **한국어**

자료 더미를 **정한 독자가 한 번 읽고 이해하는 HTML 페이지 한 장**으로 바꾸는 [Claude Code](https://claude.com/claude-code) 스킬입니다. 다 만든 페이지는 채점하고, 기준을 넘을 때까지 고칩니다.

파일, 폴더, 링크, 붙여 넣은 글을 알려 주고 "이해하기 쉽게 설명해줘", "쉽게 풀어서 설명해줘", "한눈에 보이게 정리해줘", "explain this simply"처럼 말하면 동작합니다.

## 결과 페이지

- **결론이 먼저 나옵니다.** 제목이 곧 결론 한 문장이고, 맨 위에 TL;DR 상자가 있습니다. 소제목도 주장 문장이라 소제목만 훑어도 흐름이 읽힙니다.
- **내용의 모양에 맞는 형식을 씁니다.** 이유는 문단, 단계는 번호 목록, 정확한 값은 표, 추세는 차트, 구조는 다이어그램으로 보여 줍니다.
- **라이트/다크 테마**를 오른쪽 위 아이콘 버튼으로 바꿉니다. 고른 테마는 다음에 열어도 유지됩니다.
- **인터랙션은 독자가 하려는 일이 있을 때만 넣습니다.** 용어 툴팁, 글·다이어그램·표 사이 연결 강조, 단계 넘기기 다이어그램, 정렬·검색 표, 기본/자세히 전환이 있습니다.
- **아무것도 누르지 않아도 읽힙니다.** 결론, 핵심 숫자, 큰 구조는 항상 화면에 보이고, 인쇄해도 남습니다.

예시는 [`easyhae-output/easyhae-skill-guide.html`](easyhae-output/easyhae-skill-guide.html)입니다. 이 스킬이 자기 자신을 설명한 페이지입니다.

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

저장소를 받아서 스킬 폴더를 Claude Code 스킬 폴더에 링크합니다.

```sh
git clone https://github.com/drawhale/easyhae.git
ln -s "$(pwd)/easyhae/easyhae" ~/.claude/skills/easyhae
```

그다음 Claude Code에 *"이 폴더 내용을 이해하기 쉽게 설명해줘"*, *"이 RFC를 신입 프론트엔드 개발자용으로 쉽게 풀어줘"*처럼 요청합니다. 결과는 `./easyhae-output/<slug>.html`에 저장됩니다.

### 페이지가 깨져 보일 때

브라우저로 HTML을 엽니다. 글씨가 안 보이거나, 다이어그램이 검게 칠해지거나, 표 테두리가 없으면 보는 쪽이 콘텐츠 보안 정책(CSP)으로 인라인 스타일과 스크립트를 막고 있을 가능성이 큽니다. 이때는 HTTP로 띄워서 엽니다.

```sh
cd easyhae-output && python3 -m http.server 8000
```

## 폴더 구성

```
easyhae/                 스킬
  SKILL.md               작업 흐름 (9단계)
  references/            형식별 규칙: principles, text, table, chart, diagram, interactive, rubric
  assets/template.html   테마가 적용된 페이지 템플릿 (CSS, JS, 라이브러리 로딩)
  scripts/easyhae_eval.py  lint + 채점
  evals/evals.json       테스트 프롬프트
docs/                    스킬의 바탕이 된 조사 노트
easyhae-output/          결과 예시
```

## 배경

규칙은 [`docs/`](docs/README.md)의 조사 노트에서 왔습니다. 인지 부하 이론, Mayer의 멀티미디어 원칙, 피라미드 원칙·BLUF·SCQA, 구정보→신정보 순서, Cleveland & McGill의 그래프 지각 순위, Moody의 *Physics of Notations*, Yi 외의 인터랙션 의도 분류를 참고했습니다. 경험칙은 노트에 따로 표시했습니다.
