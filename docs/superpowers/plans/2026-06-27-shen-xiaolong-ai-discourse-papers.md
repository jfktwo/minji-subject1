# Shen Xiaolong AI Discourse Papers Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 신소룡 교수의 문화문법 관점에서 생성형 AI의 현대 중국어 대인 담화 생성 능력을 분석하는 약 30쪽 분량의 실험 전 장문 초고와 저널 투고용 압축본을 작성한다.

**Architecture:** 교수의 1차 저작과 현대 중국어 담화 연구를 분리해 근거 장부를 만들고, 이를 모든 에이전트가 공유하는 이론 문서로 제공한다. 장문 초고는 이론·연구방법·예비 예문 분석까지 완결하되 수집되지 않은 실험 결과를 주장하지 않으며, 저널 투고용 압축본은 장문 초고에서 핵심 논증만 추려 독립된 문서로 만든다.

**Tech Stack:** Markdown, `rg`, `wc`, Git, 학술 데이터베이스와 출판사·대학 공식 자료

---

## File Structure

- Create: `wiki/shen-xiaolong-cultural-grammar-framework.md`
  - 신소룡 교수의 이론 명제, 출처, 연구자의 해석과 AI 담화 지표를 관리한다.
- Create: `wiki/research/shen-xiaolong-evidence-ledger.md`
  - 모든 학술 근거와 인용 가능 범위를 기록한다.
- Create: `wiki/research/ai-discourse-experiment-kit.md`
  - 12개 프롬프트, 실행 기록 형식, 인간 비교 담화 지침과 코딩 기준을 제공한다.
- Create: `wiki/shen-xiaolong-ai-discourse-full-paper.md`
  - A4 11포인트, 줄간격 160% 기준 약 30쪽을 목표로 하는 장문 초고다.
- Create: `wiki/shen-xiaolong-ai-discourse-journal-submission.md`
  - 장문 초고를 8,000∼10,000자 수준으로 압축한 저널 투고 준비본이다.
- Modify: `wiki/chinese-ai-language-culture-journal-workflow.md`
  - 기존 번역 중심 흐름을 AI 중국어 담화 생성 연구로 변경한다.
- Modify: `wiki/chinese-ai-language-culture-paper-draft.md`
  - 기존 초안 상단에 새 연구로 대체되었음을 표시하고 새 원고 링크를 제공한다.
- Modify: `wiki/agents/integrated-manager-agent.md`
- Modify: `wiki/agents/source-collection-agent.md`
- Modify: `wiki/agents/chinese-culture-analysis-agent.md`
- Modify: `wiki/agents/ai-experiment-design-agent.md`
- Modify: `wiki/agents/result-analysis-agent.md`
- Modify: `wiki/agents/draft-writing-agent.md`
- Modify: `wiki/agents/evaluation-agent.md`
  - 모든 에이전트가 신소룡 교수의 관점을 최우선 기준으로 사용하되 이론 귀속과 실험 결과를 조작하지 않도록 한다.

### Task 1: Build The Evidence Ledger

**Files:**
- Create: `wiki/research/shen-xiaolong-evidence-ledger.md`

- [ ] **Step 1: Define evidence classes**

문서 첫 부분에 다음 근거 등급을 기록한다.

```markdown
## 근거 등급

- A: 신소룡 교수의 1차 저작에서 판본과 쪽수를 확인한 명제
- B: 푸단대학교 등 공식 기관이 소개한 교수의 연구 관점
- C: 동료평가 논문이 해석하거나 비판한 신소룡 교수의 관점
- D: 현대 중국어 담화언어학의 조작적 개념
- E: 생성형 AI와 문화 적합성 평가 연구
```

- [ ] **Step 2: Record foundational works**

다음 저작별로 `서지정보`, `확인된 명제`, `직접 인용 가능 범위`, `연구자 해석`, `AI 담화 지표와의 연결`을 기록한다.

```text
申小龙, 《中国句型文化》
申小龙, 《文化语言学》
申小龙, 《汉语与中国文化》
申小龙, 《汉语语法学：一种文化的结构分析》
申小龙 주편, 《现代汉语》
```

원문을 확보하지 못한 저작은 서지정보와 접근 경로만 기록하고 직접 인용문을 만들지 않는다.

각 확인된 명제는 `원문 명제`, `판본과 쪽수`, `연구자의 해석`, `조작적 지표`, `귀속 수준` 열을 가진 `이론 근거표`에도 한 행씩 등록한다.

- [ ] **Step 3: Add discourse and AI studies**

화제 연쇄, 영형 회귀어, 의합, 담화 응집성, 중국어 문화 적합성 AI 평가를 다룬 동료평가 연구를 최소 12편 기록한다. 각 항목에는 DOI 또는 안정적인 출판사 URL을 포함한다.

- [ ] **Step 4: Verify evidence boundaries**

Run:

```bash
rg -n "직접 인용|연구자 해석|조작적 지표|DOI|https://" wiki/research/shen-xiaolong-evidence-ledger.md
```

Expected: 모든 자료 항목에 인용 범위 또는 연구자 해석 표시가 있고, 검증 가능한 링크가 출력된다.

- [ ] **Step 5: Commit**

```bash
git add wiki/research/shen-xiaolong-evidence-ledger.md
git commit -m "Add Shen Xiaolong research evidence ledger"
```

### Task 2: Create The Shared Theoretical Framework

**Files:**
- Create: `wiki/shen-xiaolong-cultural-grammar-framework.md`

- [ ] **Step 1: Write the theory structure**

다음 목차로 작성한다.

```markdown
# 신소룡 교수의 문화문법과 AI 담화 연구

## 목차
## 1. 연구자와 학문적 배경
## 2. 한어 인문성
## 3. 언어 구조와 문화 구조의 관련성
## 4. 의미 중심성과 문맥
## 5. 화자 주관성과 관계
## 6. 중국어 자체에 근거한 분석
## 7. 교수 이론과 조작적 지표의 구분
## 8. AI 담화 평가에 적용하는 방법
## 9. 적용상의 주의점
## 10. 참고문헌
```

- [ ] **Step 2: Add the theory-indicator matrix**

각 이론 명제를 `교수의 확인된 주장`, `연구자의 해석`, `현대 담화 개념`, `관찰 항목`, `오귀속 방지 문구`와 연결한다.

- [ ] **Step 3: Add academic cautions**

지역·세대·장르 차이, 중국 문화의 본질화 위험, 서구 이론과의 불필요한 대립, 1차 문헌 없이 교수에게 주장을 귀속하는 오류를 별도 절에서 설명한다.

- [ ] **Step 4: Verify framework**

Run:

```bash
rg -n "^## |교수의 확인된 주장|연구자의 해석|오귀속|본질화" wiki/shen-xiaolong-cultural-grammar-framework.md
```

Expected: 10개 본문 절과 이론 귀속 안전장치가 모두 출력된다.

- [ ] **Step 5: Commit**

```bash
git add wiki/shen-xiaolong-cultural-grammar-framework.md
git commit -m "Document Shen Xiaolong cultural grammar framework"
```

### Task 3: Align Every Agent With The Professor's Framework

**Files:**
- Modify: `wiki/agents/integrated-manager-agent.md`
- Modify: `wiki/agents/source-collection-agent.md`
- Modify: `wiki/agents/chinese-culture-analysis-agent.md`
- Modify: `wiki/agents/ai-experiment-design-agent.md`
- Modify: `wiki/agents/result-analysis-agent.md`
- Modify: `wiki/agents/draft-writing-agent.md`
- Modify: `wiki/agents/evaluation-agent.md`

- [ ] **Step 1: Add shared priority rules**

각 에이전트에 다음 규칙을 역할에 맞게 포함한다.

```markdown
## 최우선 이론 기준

1. 신소룡 교수의 문화언어학과 문화문법 관점
2. 실제 현대 중국어 담화 자료
3. 중국어 모어 화자와 전공 평가자의 판단
4. 현대 담화언어학 및 AI 연구
5. 서구 언어학은 비교와 보조 설명에 사용

교수의 직접 주장, 연구자의 해석, 현대 담화언어학의 조작적 지표를 반드시 구분한다.
```

- [ ] **Step 2: Add role-specific gates**

```text
통합 관리자: 교수 관점 정합성 승인과 사용자 인터뷰
자료수집: 1차 저작 우선, 판본·쪽수 기록
문화 분석: 이론-지표 대응표 유지
실험 설계: 관계·맥락·길이·반복 실행 통제
결과 분석: 블라인드 독립 코딩과 불일치 기록
초안 작성: 미수집 결과 및 인용 조작 금지
평가: 과잉 일반화, 오귀속, 평가자 일치도 검사
```

- [ ] **Step 3: Verify all seven agents**

Run:

```bash
for f in wiki/agents/*.md; do
  rg -q "신소룡|申小龙" "$f" || { echo "missing: $f"; exit 1; }
done
echo "all agent cards aligned"
```

Expected: `all agent cards aligned`

- [ ] **Step 4: Commit**

```bash
git add wiki/agents
git commit -m "Align research agents with Shen Xiaolong framework"
```

### Task 4: Build The Experiment Kit

**Files:**
- Create: `wiki/research/ai-discourse-experiment-kit.md`

- [ ] **Step 1: Write 12 controlled prompts**

여섯 발화 상황마다 관계 조건 두 개를 적용한다. 모든 프롬프트에는 다음 고정 문구를 포함한다.

```text
다음 상황에 맞는 현대 표준중국어 대화를 작성하시오.
대화는 4∼6회의 발화 교환과 중국어 150∼250자로 구성하시오.
설명이나 분석을 덧붙이지 말고 대화문만 제시하시오.
화자 관계와 발화 목적에 자연스럽게 맞추시오.
```

- [ ] **Step 2: Add execution records**

두 AI 모델에 12개 프롬프트를 각각 세 번 실행해 생성할 72개 AI 담화를 대상으로 모델명, 표시 버전, 실행 일시, 대화 초기화 여부, 생성 설정, 프롬프트 번호, 반복 번호와 원문 출력을 기록하는 표를 작성한다.

- [ ] **Step 3: Add human comparison instructions**

`연구 윤리` 절을 만들고, 세 명의 현대 표준중국어 모어 화자가 12개 상황에 응답해 작성할 36개 인간 비교 담화를 대상으로 동의 안내, 익명화 방식, 작성 지침과 철회 방법을 작성한다.

- [ ] **Step 4: Add the coding manual**

여섯 지표마다 0점, 1점, 2점의 판정 기준과 예시를 제공하고, 10% 예비 코딩과 가중 Cohen의 카파 계산 절차를 기록한다.

- [ ] **Step 5: Verify experiment completeness**

Run:

```bash
rg -c "^### 프롬프트 [0-9]+" wiki/research/ai-discourse-experiment-kit.md
rg -n "150∼250자|세 번|익명|0점|1점|2점|Cohen" wiki/research/ai-discourse-experiment-kit.md
```

Expected: 프롬프트 수는 `12`이고 모든 통제 및 평가 항목이 출력된다.

- [ ] **Step 6: Commit**

```bash
git add wiki/research/ai-discourse-experiment-kit.md
git commit -m "Add controlled AI discourse experiment kit"
```

### Task 5: Write The Long-Form Manuscript

**Files:**
- Create: `wiki/shen-xiaolong-ai-discourse-full-paper.md`

- [ ] **Step 1: Write front matter**

제목, 600∼800자 국문초록, 중국어 초록, 국문·중문 핵심어 5∼7개와 상세 목차를 작성한다. 초록에는 실제 실험이 완료되지 않았음을 숨기는 결과 문장을 넣지 않는다.

- [ ] **Step 2: Write the introduction**

다음 논증을 4,000∼5,000자로 작성한다.

```text
AI 중국어 생성의 확산
문법적 정확성과 문화문법적 적합성의 차이
기존 문화 벤치마크와 담화 생성 연구의 간극
신소룡 교수 관점의 적용 필요성
연구 질문 네 개와 연구 범위
```

- [ ] **Step 3: Write the theoretical background**

다음 절을 총 10,000∼12,000자로 작성한다.

```markdown
## 2. 신소룡 문화언어학의 이론적 기반
### 2.1 문화언어학의 형성과 문제의식
### 2.2 한어의 인문성
### 2.3 언어 구조와 문화 구조
### 2.4 의미 중심성, 맥락과 화자 주관성
### 2.5 이론에 대한 비판과 본 연구의 제한적 수용

## 3. 현대 중국어 담화와 조작적 지표
### 3.1 화제 연쇄
### 3.2 영형 성분
### 3.3 의합적 연결
### 3.4 맥락 응집성과 관계적 적합성
### 3.5 문화문법과 담화 지표의 대응
```

- [ ] **Step 4: Write related AI research**

생성형 AI의 중국어 능력 평가, 문화 적합성 벤치마크, 담화 관계 이해 연구의 성과와 한계를 4,000∼5,000자로 정리한다.

- [ ] **Step 5: Write the complete methodology**

설계서의 12개 프롬프트, 두 모델, 각 3회 실행, 인간 담화 36개, 블라인드 코딩, 가중 Cohen의 카파, 윤리와 재현성 절차를 5,000∼6,000자로 기술한다.

- [ ] **Step 6: Write preliminary illustration analyses**

실제 실험 결과가 아니라 분석 방법을 보여주는 연구자 작성 예시임을 명시하고 다음 세 유형을 분석한다.

```text
교수에게 과제 연장을 요청하는 대화
직장 상사의 제안을 완곡하게 거절하는 대화
성과에 대한 칭찬에 응답하는 대화
```

각 사례에서 화제 연쇄, 생략, 접속 방식, 주관성, 관계적 적합성을 분석하되 AI 성능에 대한 결과로 일반화하지 않는다.

- [ ] **Step 7: Write discussion and conclusion**

실증 결과 대신 검증 가능한 분석 가설, 예상되는 해석 갈래, 이론적 기여, 중국어 교육과 AI 평가에 대한 함의, `예상 제한`과 후속 실험 조건을 5,000∼6,000자로 작성한다.

- [ ] **Step 8: Add references and integrity notice**

본문에서 실제 사용한 문헌만 참고문헌에 포함한다. 원문을 확인하지 못한 직접 인용은 제거한다. 문서 말미에 실험 전 초고이며 실제 결과 수집 후 결과·논의 절을 갱신해야 한다는 연구 상태를 명시한다.

- [ ] **Step 9: Verify length and structure**

Run:

```bash
wc -m wiki/shen-xiaolong-ai-discourse-full-paper.md
rg -n "^## (1\\. 서론|2\\. 신소룡|3\\. 현대 중국어 담화|4\\. 생성형 AI|5\\. 연구 방법|6\\. 예비 분석|7\\. 논의|8\\. 결론|참고문헌)" wiki/shen-xiaolong-ai-discourse-full-paper.md
rg -n "실험 전 초고|연구자 작성 예시|실제 결과" wiki/shen-xiaolong-ai-discourse-full-paper.md
```

Expected: 공백 포함 38,000∼48,000자이며 필수 절과 연구 상태 문구가 모두 출력된다.

- [ ] **Step 10: Commit**

```bash
git add wiki/shen-xiaolong-ai-discourse-full-paper.md
git commit -m "Draft long-form Shen Xiaolong AI discourse paper"
```

### Task 6: Produce The Journal Submission Version

**Files:**
- Create: `wiki/shen-xiaolong-ai-discourse-journal-submission.md`

- [ ] **Step 1: Define submission framing**

장문 원고의 주제를 유지하되 제목, 초록, 연구 질문과 기여를 더 직접적으로 제시한다. 저널명과 투고 규정이 확정되지 않았으므로 특정 학회의 편집 형식을 꾸며내지 않고 일반적인 언어학 학술지 구조를 사용한다.

- [ ] **Step 2: Compress theory**

신소룡 교수의 핵심 관점을 2,000∼2,500자로 압축하고, 교수의 직접 주장과 조작적 지표의 차이를 이론-지표 표 하나로 제시한다.

- [ ] **Step 3: Compress methods and examples**

연구방법을 재현 가능한 수준으로 유지하면서 예비 예시 분석은 대표 사례 두 개로 제한한다. 실제 실험이 완료되기 전에는 결과표나 통계값을 생성하지 않는다.

- [ ] **Step 4: Write journal abstract and conclusion**

국문초록은 600∼800자, 중국어 초록은 같은 논지로 작성한다. 결론은 확인된 이론적 논증과 향후 실증 절차를 구분한다.

- [ ] **Step 5: Verify journal length**

Run:

```bash
wc -m wiki/shen-xiaolong-ai-discourse-journal-submission.md
rg -n "^## |국문초록|中文摘要|핵심어|关键词|참고문헌|투고 전 확인" wiki/shen-xiaolong-ai-discourse-journal-submission.md
```

Expected: 공백 포함 8,000∼10,000자이며 초록, 핵심어, 본문, 참고문헌과 투고 전 확인 사항이 모두 출력된다.

- [ ] **Step 6: Commit**

```bash
git add wiki/shen-xiaolong-ai-discourse-journal-submission.md
git commit -m "Add condensed journal submission draft"
```

### Task 7: Update Workflow And Legacy Draft

**Files:**
- Modify: `wiki/chinese-ai-language-culture-journal-workflow.md`
- Modify: `wiki/chinese-ai-language-culture-paper-draft.md`

- [ ] **Step 1: Replace the workflow focus**

번역 중심 권고를 AI의 현대 중국어 대인 담화 생성 연구로 변경하고, 신소룡 이론, 인간 비교군, 반복 생성과 평가자 일치도를 5단계 워크플로우에 연결한다.

- [ ] **Step 2: Preserve the legacy draft**

기존 초안을 삭제하지 않고 문서 맨 앞에 다음 안내를 추가한다.

```markdown
> 이 문서는 이전 연구 방향의 초안이다. 현재 연구는
> [신소룡 문화문법 기반 AI 담화 장문 초고](./shen-xiaolong-ai-discourse-full-paper.md)로 대체되었다.
```

- [ ] **Step 3: Verify cross-links**

Run:

```bash
rg -n "신소룡|인간 비교|반복 생성|평가자" wiki/chinese-ai-language-culture-journal-workflow.md
rg -n "현재 연구|shen-xiaolong-ai-discourse-full-paper" wiki/chinese-ai-language-culture-paper-draft.md
```

Expected: 새 연구 요소와 장문 초고 링크가 모두 출력된다.

- [ ] **Step 4: Commit**

```bash
git add wiki/chinese-ai-language-culture-journal-workflow.md wiki/chinese-ai-language-culture-paper-draft.md
git commit -m "Update wiki workflow for AI discourse study"
```

### Task 8: Final Scholarly Verification

**Files:**
- Verify: `wiki/shen-xiaolong-cultural-grammar-framework.md`
- Verify: `wiki/research/shen-xiaolong-evidence-ledger.md`
- Verify: `wiki/research/ai-discourse-experiment-kit.md`
- Verify: `wiki/shen-xiaolong-ai-discourse-full-paper.md`
- Verify: `wiki/shen-xiaolong-ai-discourse-journal-submission.md`
- Verify: `wiki/agents/*.md`

- [ ] **Step 1: Scan for fabricated completion claims**

Run:

```bash
rg -n "실험 결과 나타났다|통계적으로 유의|AI는 .*확인되었다|참여자들은 .*응답했다" wiki/shen-xiaolong-ai-discourse-*.md
```

Expected: 실제 수집 전 결과를 완료형으로 주장하는 문장이 없다.

- [ ] **Step 2: Scan citation integrity**

Run:

```bash
rg -n "\\[[0-9]+\\]|[（(][12][0-9]{3}[）)]|https?://" \
  wiki/shen-xiaolong-cultural-grammar-framework.md \
  wiki/shen-xiaolong-ai-discourse-full-paper.md \
  wiki/shen-xiaolong-ai-discourse-journal-submission.md
```

Expected: 모든 본문 인용을 근거 장부와 대조할 수 있다.

- [ ] **Step 3: Check Markdown and links**

Run:

```bash
git diff --check
for f in wiki/shen-xiaolong-cultural-grammar-framework.md \
         wiki/research/shen-xiaolong-evidence-ledger.md \
         wiki/research/ai-discourse-experiment-kit.md \
         wiki/shen-xiaolong-ai-discourse-full-paper.md \
         wiki/shen-xiaolong-ai-discourse-journal-submission.md; do
  test -s "$f" || exit 1
done
echo "all research documents present"
```

Expected: 공백 오류가 없고 `all research documents present`가 출력된다.

- [ ] **Step 4: Review scope compliance**

다음 조건을 문서별로 확인한다.

```text
교수 관점이 최우선 이론 기준인가
교수의 주장과 연구자의 조작화가 구분되는가
현대 중국어 대인 담화로 범위가 제한되는가
인간 비교군과 반복 생성이 설계에 포함되는가
미수집 결과를 만들어내지 않았는가
장문과 저널 압축본의 논지가 일치하는가
```

- [ ] **Step 5: Commit final corrections**

```bash
git add wiki docs/superpowers/plans/2026-06-27-shen-xiaolong-ai-discourse-papers.md
git commit -m "Verify Shen Xiaolong AI discourse manuscripts"
```
