# 진행 기록

[로그 안내](./README.md) · [결정 기록](./decisions.md) · [리뷰 기록](./review-notes.md) · [출처 기록](./source-notes.md) · [실행 계획](../../docs/superpowers/plans/2026-06-27-shen-xiaolong-ai-discourse-papers.md)

## 현재 작업 위치

- 브랜치: `work/ai-discourse-papers`
- 워크트리: `/Users/jatu/test2/.worktrees/ai-discourse-papers`
- 계획 기준: [Shen Xiaolong AI Discourse Papers Implementation Plan](../../docs/superpowers/plans/2026-06-27-shen-xiaolong-ai-discourse-papers.md)
- 현재 완료 범위: Task 1 근거 원장, Task 2 공유 이론 프레임워크, Task 3 에이전트 정렬, Task 4 실험 키트, Task 5 장문 원고, Task 6 저널 투고용 압축본, Task 7 워크플로·레거시 초안 갱신, Task 8 최종 학술 검증과 Task 9 프로젝트 로그

## 9단계 상태

| 단계 | 계획 작업 | 상태 | 근거 또는 다음 조건 |
| --- | --- | --- | --- |
| 1 | 근거 원장 구축 | 완료 | `239eceb`, `d1a3e3a`, `8c0b923`; 최종 리뷰 `APPROVED` |
| 2 | 공유 이론 프레임워크 작성 | 완료 | `1443897`; 사양 리뷰와 학술 품질 리뷰 모두 `APPROVED` |
| 3 | 일곱 에이전트의 이론 기준 정렬 | 완료 | `6509f8f`, `8a34b51`, `765e891`; 사양 리뷰와 최종 품질 리뷰 `APPROVED` |
| 4 | AI 담화 실험 키트 구축 | 완료 | `0796ae5`∼`cdf69ab`; 최종 사양·방법론 품질 리뷰 `APPROVED` |
| 5 | 장문 원고 작성 | 완료 | `5ef2ffc`, `eb5c906`, `986e3ab`; 사양 재리뷰와 학술·문서 품질 리뷰 `APPROVED` |
| 6 | 저널 투고용 압축본 작성 | 완료 | `ad75cad5ff3c15af1411ce046959d08ade319086`; 사양 리뷰와 학술·문서 품질 리뷰 `APPROVED` |
| 7 | 워크플로와 이전 초안 갱신 | 완료 | `c95b49b431dceaaa9e2525037c8d3fefa089f521`; 사양 리뷰와 품질 리뷰 `APPROVED` |
| 8 | 최종 학술 검증 | 완료 | `958b495` 기준 최종 리뷰 `APPROVED`; 가공 결과 주장 없음, 테스트 4건 통과, 핵심 문서 존재와 작업트리 청결 확인 |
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

## 2026-06-29

### Task 4 실험 키트 초안

- `0796ae5` `Add controlled AI discourse experiment kit`: 12개 프롬프트, 72개 AI·36개 인간 자료 매니페스트, 두 인간 평가자, 6개 채점 차원·3개 비채점 영형 근거 열과 10% 파일럿을 포함한 실험 전 키트를 만들었다.
- 초기 사양 리뷰는 상황 통제와 AI·인간 매니페스트 검증의 네 항목을 `CHANGES_REQUIRED`로 판정했다.

## 2026-06-30

### Task 4 사양 수정과 방법론 리뷰

- `bc42ee6` `Correct experiment scenarios and manifests`: 대면 매체를 고정하고 연령 비교의 친숙도 혼입을 제거했으며, AI 72행과 인간 36행의 완전한 셀 행렬을 검사하는 버전 매니페스트 검증기를 추가했다.
- 사양 재리뷰는 AI provenance와 인간 메타데이터 검증의 두 잔여 항목을 `CHANGES_REQUIRED`로 판정했다.
- `1e5ebb8` `Require complete experiment manifest metadata`: AI 생성 설정·원문·수집자 provenance와 인간 가명 ID·인구통계·운영자·형식 메타데이터를 완전하게 검사하도록 했다. 최종 사양 리뷰는 `APPROVED`였다.
- 한 차례 방법론 리뷰 실행은 사용량 중단으로 결과를 반환하지 못했다. 이는 판정이 아니며, 뒤의 성공한 리뷰 결과만 상태에 반영했다.
- 성공한 방법론 품질 리뷰는 블라인딩 문맥, 의미 검증기, 가명처리, 재현 가능한 무작위화, 점수별 훈련 예시 18개와 카파 분석 집합 97/11/108의 여섯 항목을 `CHANGES_REQUIRED`로 판정했다.
- `c6ab1b1` `Strengthen experiment blinding and reliability design`: 동결 프롬프트 레지스트리와 출처 중립 평가 패킷, 의미 검증, 가명처리·비식별화, 무작위화 감사, 18개 훈련 예시와 주·보정·민감도 카파 분석을 반영했다.

## 2026-07-01

### Task 4 실행성 수정과 최종 승인

- 후속 품질 리뷰에서 일정 재생, 모델·프롬프트·반복 셀별 seed와 파일럿 선택의 비현실적 전수 열거 문제가 확인됐다.
- `c87b554` `Make experiment schedules and pilot selection executable`: AI·인간 일정을 동결하고 셀별 seed 또는 안정적 `UNAVAILABLE` 규칙을 도입했으나, 실제 생성기 재생과 파일럿 조합 열거 문제는 추가 수정이 필요했다.
- `13fcac7` `Add reproducible experiment schedule generator`: [일정 생성기](../research/scripts/generate_experiment_schedules.py)와 [생성기 테스트](../research/scripts/test_generate_experiment_schedules.py)를 추가하고 canonical replay, 실제 생성기 provenance와 결정론적 제한 파일럿 선택을 구현했다.
- 최종 provenance 리뷰는 완성 키트를 여전히 계획 경로로 표시한 에이전트 카드가 운영 추적을 끊는다고 지적했다.
- `cdf69ab` `Link agents to completed experiment kit`: 일곱 에이전트 카드를 완성된 [AI 담화 실험 키트](../research/ai-discourse-experiment-kit.md)에 연결했다.
- 현재 키트는 217,245자·3,981줄, 일정 생성기는 12,821자·349줄, 테스트는 7,107자·211줄이다. 생성기 테스트 4건이 통과했으며 최종 사양 및 방법론 품질 리뷰는 `APPROVED`다.
- Task 5는 승인된 프레임워크와 키트의 근거·역할·재현성 경계를 사용하고, 실제 AI·인간 자료와 점수·카파가 아직 없음을 명시한 실험 전 장문 원고로 시작한다.

## 2026-07-08

### Task 5 장문 원고 작성과 리뷰

- `5ef2ffc` `Draft long-form Shen Xiaolong AI discourse paper`: [장문 원고](../shen-xiaolong-ai-discourse-full-paper.md)의 첫 전체 초안을 작성했다. 이후 로컬 점검에서 `wc`의 바이트 수를 원고 길이로 착각한 문제가 확인됐다.
- 첫 사양 리뷰는 `CHANGES_REQUIRED`였다. 수정 전 컨트롤러 계수는 `{"codepoints":24155,"nonspace":19350,"kozh":11260,"bytes":47400}`로, 실제 유니코드 코드포인트와 공백 제외 길이가 38,000∼48,000자 목표에 미달했다.
- `eb5c906` `Expand Shen Xiaolong manuscript to target length`: 원고를 실제 목표 길이로 확장했다. 확장 뒤 컨트롤러 점검은 `{"codepoints":41950,"nonspace":32685,"kozh":23607,"bytes":90051}`였다.
- `eb5c906` 사양 재리뷰는 `APPROVED`였다. 독립 계수 41,950자, 필수 구조, 실험 전·무결과 상태, `문화문법`의 연구자 약칭 처리, 2002년 자료의 `잠정 A`, 여섯 차원과 Z1∼Z3, 72/36 설계, 실제 두 인간 평가자, 11/97/108 신뢰도 설계, 링크, 금지 표현 부재가 확인됐다.
- `eb5c906` 학술·문서 품질 리뷰도 `APPROVED`였다. 논문 구성의 일관성, 신소룡 귀속 규율, 비경험적 사례 표시, 실행 가능하고 윤리적인 방법, 여섯 차원의 내부 응집성, 한중 초록 정렬이 강점으로 기록됐다.
- 잔여 위험으로 제목의 `문화문법` 표현이 검증된 신소룡 술어처럼 읽힐 수 있음이 확인되어, `986e3ab` `Clarify Shen manuscript title attribution`가 제목을 `신소룡 문화문법 관점...`에서 `신소룡 문화언어학 기반 연구자 조작화...`로 바꿨다.
- `986e3ab` 이후 로컬 검증은 `{"codepoints":41958,"nonspace":32691,"bytes":90071}`였고, 금지된 실증 결과 주장과 TODO 표지 검색에서 일치 항목이 없었다.
- Task 6은 이 승인된 장문 원고를 저널 투고용 8,000∼10,000자 압축본으로 줄이되, 확장보다 압축이 핵심 작업임을 전제하고 제목 귀속, `잠정 A`, 실험 전·무결과 경계를 유지할 때 시작한다.

### Task 6 저널 투고용 압축본 작성과 리뷰

- `ad75cad5ff3c15af1411ce046959d08ade319086` `Add condensed journal submission draft`: 승인된 장문 원고를 [저널 투고용 압축 초안](../shen-xiaolong-ai-discourse-journal-submission.md)으로 압축했다.
- 원고 계수는 코드포인트 9,418자, 공백 제외 7,437자, 19,874바이트이며, 국문초록은 605자였다. 제목에는 `문화문법`이 포함되지 않았고, 예시 사례 표제는 정확히 두 개였다.
- 사양 리뷰는 `APPROVED`였다. 9,418 유니코드 코드포인트, 국문초록 605자, 필수 구조, 실험 전·무결과 상태와 비특정 저널 상태, 여섯 차원과 Z1∼Z3 처리, 72/36 및 11/97/108 방법 수치, 정확히 두 개의 비경험적 사례, TODO/TBD/플레이스홀더 부재가 확인됐다.
- 학술·문서 품질 리뷰도 `APPROVED`였다. 독립적으로 읽히는 압축 논문 구조, 안전한 제목, 정렬된 초록, 귀속 경계를 유지한 이론 압축, 재현 가능한 방법, 비경험적 사례 표시, 2002년 자료의 `잠정 A` 유지가 강점으로 기록됐다.
- 잔여 위험은 중국어 초록이 한국어 초록보다 약간 짧은 점과, 실제 최종 투고 전 대상 학술지 양식에 맞춘 참고문헌 정규화가 필요하다는 점이다. 둘 다 현재 승인에는 차단 사유가 아니었다.
- Task 7은 [워크플로 문서](../chinese-ai-language-culture-journal-workflow.md)와 [이전 논문 초안](../chinese-ai-language-culture-paper-draft.md)이 승인된 [장문 원고](../shen-xiaolong-ai-discourse-full-paper.md) 및 [저널 압축 초안](../shen-xiaolong-ai-discourse-journal-submission.md)을 가리키게 하되, 레거시 본문을 보존할 때 시작한다.

### Task 7 워크플로와 레거시 초안 갱신

- `c95b49b431dceaaa9e2525037c8d3fefa089f521` `Update wiki workflow for AI discourse study`: [저널 워크플로](../chinese-ai-language-culture-journal-workflow.md)와 [레거시 논문 초안](../chinese-ai-language-culture-paper-draft.md)을 갱신했다.
- 워크플로는 번역·문화 맞춤 사례 중심의 이전 방향에서 신소룡 이론을 참조한 현대 중국어 대인 담화 생성 연구로 초점을 옮겼다.
- 다섯 단계 워크플로는 신소룡 이론, 인간 비교군, 반복 AI 생성, 평가자 합의와 신뢰도 논리를 연결하고, 72개 AI·36개 인간 자료, 반복 생성, 두 평가자 채점, 파일럿·본 코딩 분리와 일치도 점검을 반영한다.
- 레거시 초안 본문은 삭제하지 않고 보존했으며, 상단 공지에서 현재 승인된 [장문 원고](../shen-xiaolong-ai-discourse-full-paper.md)와 [저널 압축 초안](../shen-xiaolong-ai-discourse-journal-submission.md)을 안내한다.
- 사양 리뷰는 `APPROVED`였다. 요구된 `rg` 검색이 통과했고 링크가 존재했으며, 현재 워크플로에는 가공 점수·카파·순위·자료 수집 완료 주장이 없었다.
- 품질 리뷰도 `APPROVED`였다. 현재 프로젝트 초점, 충분한 아카이브 공지, 유용한 링크, 다섯 단계 워크플로와 72/36·반복 생성·인간 비교·두 평가자·파일럿/본 코딩·신뢰도 논리의 대응이 강점으로 기록됐다.
- 잔여 위험은 레거시 초안 내부에 여전히 현재형처럼 읽히는 문장이 남아 있다는 점과 TDD·에이전트 표현이 연구 자체보다 프로젝트 관리 언어라는 점이다. 상단 역사 공지와 워크플로 지도 목적 때문에 둘 다 차단 사유는 아니었다.
- Task 8은 Task 2∼7의 핵심 파일 전체를 대상으로 최종 학술 검증을 실행할 때 시작한다.

### Task 8 최종 학술 검증

- `958b495` 상태에서 근거 원장, 공유 이론 프레임워크, 에이전트 카드, 실험 키트, 일정 생성기와 테스트, 장문 원고, 저널 압축본, 워크플로, 레거시 초안, 프로젝트 로그 전체를 최종 검토했다.
- 컨트롤러 검증에서 `git diff --check`가 통과했고, 핵심 연구 문서 다섯 개가 모두 존재하며 비어 있지 않음을 확인했다.
- 가공 완료 주장 검색 `rg -n "실험 결과 나타났다|통계적으로 유의|AI는 .*확인되었다|참여자들은 .*응답했다" wiki/shen-xiaolong-ai-discourse-*.md`는 일치 항목이 없었다.
- `python` 명령은 로컬에 없고 `python3`에는 `pytest`가 설치되어 있지 않았으나, 테스트 파일이 `unittest` 기반임을 확인해 `python3 -m unittest wiki.research.scripts.test_generate_experiment_schedules`를 실행했다. 결과는 4개 테스트 `OK`였다.
- 최종 학술 검증 리뷰는 `APPROVED`였다. 신소룡 관점은 우선 렌즈로 유지되지만 과장되지 않았고, `문화문법`은 연구자 약칭으로 유지됐으며, 2002년 자료는 계속 `잠정 A`였다. 72개 AI 자료, 36개 인간 비교 자료, 반복 생성과 두 실제 인간 평가자 설계가 장문·압축본·에이전트·워크플로에 일관되게 남아 있음이 확인됐다.
- 남은 위험은 인증된 신소룡 1차 팩시밀리와 단행본 전문 미확보, 레거시 초안 내부의 역사적 현재형 문장, 실제 대상 학술지 선정 전 참고문헌 양식 미정이다. 모두 현재 실험 전 설계 문서의 차단 사유는 아니며 후속 연구 조건으로 남긴다.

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
