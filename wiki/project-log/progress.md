# 진행 기록

[로그 안내](./README.md) · [결정 기록](./decisions.md) · [리뷰 기록](./review-notes.md) · [출처 기록](./source-notes.md) · [실행 계획](../../docs/superpowers/plans/2026-06-27-shen-xiaolong-ai-discourse-papers.md)

## 현재 작업 위치

- 브랜치: `work/ai-discourse-papers`
- 워크트리: `/Users/jatu/test2/.worktrees/ai-discourse-papers`
- 계획 기준: [Shen Xiaolong AI Discourse Papers Implementation Plan](../../docs/superpowers/plans/2026-06-27-shen-xiaolong-ai-discourse-papers.md)
- 현재 완료 범위: Task 1 근거 원장, Task 2 공유 이론 프레임워크, Task 3 에이전트 정렬과 Task 9 프로젝트 로그

## 9단계 상태

| 단계 | 계획 작업 | 상태 | 근거 또는 다음 조건 |
| --- | --- | --- | --- |
| 1 | 근거 원장 구축 | 완료 | `239eceb`, `d1a3e3a`, `8c0b923`; 최종 리뷰 `APPROVED` |
| 2 | 공유 이론 프레임워크 작성 | 완료 | `1443897`; 사양 리뷰와 학술 품질 리뷰 모두 `APPROVED` |
| 3 | 일곱 에이전트의 이론 기준 정렬 | 완료 | `6509f8f`, `8a34b51`, `765e891`; 사양 리뷰와 최종 품질 리뷰 `APPROVED` |
| 4 | AI 담화 실험 키트 구축 | 미착수 | 승인된 `765e891` 역할 경계와 6개 채점 차원·3개 비채점 근거 열을 기준으로 12개 프롬프트와 수집·코딩 절차를 작성할 때 시작 |
| 5 | 장문 원고 작성 | 미착수 | Task 2와 Task 4 산출물이 준비된 뒤 실험 전 원고로 작성 |
| 6 | 저널 투고용 압축본 작성 | 미착수 | Task 5 장문 원고의 논증을 8,000∼10,000자로 압축 |
| 7 | 워크플로와 이전 초안 갱신 | 미착수 | 새 연구 링크를 추가하되 이전 초안 본문은 보존 |
| 8 | 최종 학술 검증 | 미착수 | Task 2∼7 완료 뒤 오귀속·가공 결과·링크·범위 점검 |
| 9 | 지속 가능한 프로젝트 로그 구축 | 완료 | 이 디렉터리의 다섯 기록 문서와 검증·커밋으로 확정 |

## 2026-06-27

### 연구 설계와 계획

- `47089d7` `Design Shen Xiaolong AI discourse study`: 신소룡 관점, 현대 중국어 대인 담화 범위, 이론-지표 구조와 실험 설계의 최초 명세를 작성했다.
- `d0543e8` `Strengthen AI discourse research design`: 72개 AI 담화와 36개 인간 비교 담화, 반복 실행, 블라인드 코딩, 연구 윤리와 실험 전 상태 표시를 강화했다.
- `d092910` `Plan Shen Xiaolong AI discourse manuscripts`: 근거 원장부터 최종 검증까지 기존 8개 Task의 실행 계획을 작성했다.
- `9f700d7` `Ignore isolated worktrees`: `.worktrees/`를 Git 추적에서 제외하고 격리 워크트리 운용 조건을 마련했다.
- 현재 브랜치 `work/ai-discourse-papers`와 워크트리 `/Users/jatu/test2/.worktrees/ai-discourse-papers`에서 계획 실행을 시작했다.

### Task 1 근거 원장

- `239eceb` `Add Shen Xiaolong research evidence ledger`: 다섯 신소룡 저작의 서지 감사, 신소룡 관련 1차·2차 후보, D/E 연구 17건과 근거 경계를 원장에 기록했다.
- 1차 사양 리뷰는 `APPROVED`였으나, 품질 리뷰는 출처 인증·귀속·용어·인간 코딩 근거 문제로 `CHANGES_REQUIRED`를 판정했다.

## 2026-06-28

### Task 1 리뷰 수정과 승인

- `d1a3e3a` `Correct evidence ledger attribution and terminology`: Scribd 스캔을 최종 A가 아닌 `잠정 A`로 낮추고, `문화문법`을 연구자 상위 약칭으로 한정했으며, C 등급의 동료평가 표현과 영형 용어, 인간 코딩 방법론 근거를 수정했다.
- 재리뷰에서 영형대명사, 영 조응어, 영 조응의 구분과 NLP 처리 단계 설명에 남은 용어 문제가 확인되어 `CHANGES_REQUIRED`가 유지됐다.
- `8c0b923` `Separate zero pronoun and zero anaphor terms`: 영형대명사 위치 탐지, 조응성 판별, 영 조응어의 선행사 해소를 분리했다.
- 최종 품질 리뷰는 Task 1을 `APPROVED`로 판정했다. 인증된 1차 팩시밀리를 확보했다는 주장은 하지 않으며, 해당 확보는 여전히 조건부 공개 항목이다.

### Task 2 공유 이론 프레임워크

- `1443897` `Document Shen Xiaolong cultural grammar framework`: 45,350자·270줄의 [공유 이론 프레임워크](../shen-xiaolong-cultural-grammar-framework.md)를 작성했다.
- 프레임워크는 교수의 확인된 주장, 공식 기관 설명, 학술적 2차 해석, 연구자 해석과 후대 조작적 지표를 분리하고, 최종 A가 없는 현재 상태와 `잠정 A`의 직접·간접 인용 금지를 정확히 유지했다.
- 사양 리뷰는 `APPROVED`, 별도 학술 품질 리뷰도 `APPROVED`였으며 수정 요구나 후속 교정 커밋은 없었다.
- Task 3은 일곱 에이전트가 승인된 `1443897` 프레임워크를 공통 이론 기준으로 참조하고, 역할별 승인 게이트와 오귀속 방지 규칙을 반영할 준비가 됐을 때 시작한다.

### Task 3 에이전트 정렬

- `6509f8f` `Align research agents with Shen Xiaolong framework`: 일곱 에이전트 카드에 공유 이론 우선순위, 귀속 경계와 역할별 게이트를 반영했다. 사양 리뷰는 `APPROVED`였고, 첫 학술 품질 리뷰는 여섯 Important 항목으로 `CHANGES_REQUIRED`였다.
- `8a34b51` `Clarify empirical agent handoffs and coding`: AI·인간 자료 수집 책임, 문화 분석의 실험 전·후 역할, 실제 인간 평가자, 10% 예비 코딩, 정확히 6개 채점 차원과 미생성 실험 키트 경로를 수정했다. 품질 재리뷰는 에이전트와 인간의 코딩 주체 모순 및 영형 관련 세 작업의 기록 구조가 남아 `CHANGES_REQUIRED`였다.
- `765e891` `Separate human coding and zero-expression evidence`: 오직 서로 다른 두 인간 평가자만 점수를 부여하게 하고, 결과 분석 에이전트는 조정·검증·분석만 하도록 분리했다. 영형 관련 세 작업은 서로 분리된 비채점 근거 열로 기록하되 `영형 성분 처리` 점수 하나로 종합하도록 통일했다.
- 최종 품질 리뷰는 `765e891`을 `APPROVED`로 판정해 Task 3을 완료했다.
- Task 4는 승인된 에이전트 역할 경계를 실험 키트의 12개 프롬프트, 72개 AI·36개 인간 자료 절차, 10% 예비 코딩, 6개 채점 차원과 3개 비채점 영형 근거 열에 일관되게 반영할 수 있을 때 시작한다.

### 프로젝트 기록

- 기존 설계, 계획, 근거 원장과 두 차례 수정 이력을 연결하는 지속 가능한 한국어 프로젝트 로그 구조를 추가했다.
- 이후 단계는 위 상태 표와 각 로그의 갱신 규칙에 따라 기록한다.

## 재사용 가능한 진행 항목 형식

아래 형식을 복제하고 실제 값으로 바꾼다.

```markdown
## YYYY-MM-DD

### 작업명

- 단계와 상태: Task 번호 · 상태 어휘
- 수행 내용: 변경한 산출물과 핵심 범위
- 근거: 관련 결정 ID, 리뷰 판정, 출처 항목
- 검증: 실행한 명령과 확인 결과
- 커밋: 실제 커밋 해시와 제목
- 다음 조건: 다음 작업을 시작할 수 있는 명시적 조건
```
