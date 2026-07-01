# 신소룡 문화문법 관점의 AI 중국어 담화 실험 키트

> **연구 상태와 무결성 고지:** 이 문서는 자료 수집 전에 동결할 **실험 전 프로토콜과 기록 템플릿**이다. 현재 실제 참여자, AI 출력, 평가 점수, 합의 점수, 가중 Cohen의 카파, 동의 획득 또는 연구 결과를 보고하지 않는다. 중복 없는 AI 완료 매니페스트 72행과 인간 완료 매니페스트 36행, 서로 다른 두 인간 평가자의 실제 자격·훈련 기록, 참여자별 실제 동의 상태가 모두 확인되기 전에는 결과 분석을 시작하지 않는다. 그 전까지 작성할 수 있는 원고는 실험 전 연구 설계 원고뿐이다.

이 키트에서 `문화문법`은 신소룡(申小龙)의 검증된 고유 술어가 아니라 `文化语言学`의 문제의식과 `汉语语法学`의 문화적 구조 분석을 AI 담화 평가에 연결하기 위한 연구자 상위 약칭이다. 화제 연쇄, 영형대명사, 영 조응어, 영 조응, 의합과 화용 지표는 승인된 후대 연구에서 가져온 조작적 개념이며 신소룡의 직접 용어로 귀속하지 않는다.

## 목차

1. [연구 상태와 운영 원칙](#1-연구-상태와-운영-원칙)
2. [연구 질문과 채점 차원](#2-연구-질문과-채점-차원)
3. [통제 조건과 프롬프트 대응](#3-통제-조건과-프롬프트-대응)
4. [12개 통제 프롬프트](#4-12개-통제-프롬프트)
5. [AI 자료 수집 프로토콜](#5-ai-자료-수집-프로토콜)
6. [인간 비교 자료 프로토콜](#6-인간-비교-자료-프로토콜)
7. [인간 평가자 프로토콜](#7-인간-평가자-프로토콜)
8. [코딩 매뉴얼](#8-코딩-매뉴얼)
9. [11개 평가자 파일럿](#9-11개-평가자-파일럿)
10. [본 코딩과 평가자 간 신뢰도](#10-본-코딩과-평가자-간-신뢰도)
11. [데이터 구조와 무결성](#11-데이터-구조와-무결성)
12. [중단·진행 게이트와 인계](#12-중단진행-게이트와-인계)
13. [재사용 기록 템플릿](#13-재사용-기록-템플릿)
14. [승인 근거와 내부 연결](#14-승인-근거와-내부-연결)

## 1. 연구 상태와 운영 원칙

### 1.1 현재 허용되는 작업

- 12개 프롬프트, 수집 절차, 코드북, 매니페스트 스키마와 데이터 보안 절차를 검토하고 동결한다.
- 실제 연구기관의 적용 규정에 따라 기관생명윤리위원회 또는 이에 준하는 심의의 승인·면제·비대상 확인 중 해당 상태를 확보한다.
- 실제 모델 접근 권한, 모집 가능성, 인간 평가자 자격과 독립성을 확인한다.
- 실험 전 원고에서 연구 질문, 이론적 배경, 예정된 방법과 제한을 기술한다.

### 1.2 현재 금지되는 작업

- 존재하지 않는 참여자, AI 출력, 평가자, 동의, 점수, 불일치, 카파 또는 경향을 만들어 기록하지 않는다.
- 연구자 작성 개발용 예시를 실제 AI 또는 인간 응답처럼 제시하지 않는다.
- 길이·형식 위반 출력을 제거하거나 더 자연스러운 출력만 선택하지 않는다.
- 인증되지 않은 2002년 자료나 원문 미대조 단행본을 신소룡의 확정적 주장으로 인용하지 않는다.
- 화제 연쇄 길이, 대명사 수 또는 접속어 수만으로 중국어다움이나 문화적 적합성을 판정하지 않는다.

### 1.3 분석 범위

분석 대상은 이 프로토콜에 따라 수집한 현대 표준중국어 대인 대화다. 결론은 명시된 여섯 상황, 두 관계 변이, 두 실행 모델, 세 인간 참여자와 해당 실행 시점에 한정한다. 지역·세대·장르·매체 차이와 개인차를 중국어권 전체의 고정 속성으로 일반화하지 않는다. 인간 자료는 비교 자료이지 절대 정답이 아니다.

## 2. 연구 질문과 채점 차원

### 2.1 연구 질문

**주 연구 질문**

> 생성형 AI는 문법적으로 가능한 현대 표준중국어를 생성하는 수준을 넘어, 주어진 대인 관계와 발화 목적 안에서 의미 중심적이고 맥락적인 담화 조직을 구현하는가?

**세부 연구 질문**

1. AI 담화와 인간 비교 담화에서 화제 유지·전환과 영형 성분의 선택은 어떻게 나타나는가?
2. 명시적 연결 표지와 무표지 연결은 절·발화 사이의 의미 관계를 얼마나 안정적으로 전달하는가?
3. 후속 발화는 앞선 지시 대상, 정서, 전제와 대화 행위를 이용해 맥락을 전개하는가?
4. 화자의 태도와 관계 조정 전략은 동일 상황의 두 관계 변이에 따라 기능적으로 달라지는가?
5. 두 모델의 반복 실행과 인간 비교 자료 내부에서 어떤 변이가 관찰되는가?

### 2.2 정확히 여섯 개의 채점 차원

점수는 아래 **정확히 여섯 차원**에만 부여한다. 각 차원은 0점·1점·2점의 순서형 척도다. 0∼12점 합계는 기술적 보조값일 뿐 단일 `문화문법 점수`나 이론 구현의 증명이 아니다.

| 번호 | 채점 차원 | 핵심 판정 대상 |
| --- | --- | --- |
| D1 | 화제 연쇄 | 화제의 도입·유지·전환과 절 간 공지시 추적 |
| D2 | 영형 성분 처리 | 명시와 생략의 선택이 지시 회복과 담화 기능에 기여하는 정도 |
| D3 | 의합적 연결 | 명시·무표지 연결이 절·발화 관계를 기능적으로 전달하는 정도 |
| D4 | 맥락 응집성 | 지시, 의미 관계, 앞선 정서·전제·대화 행위의 통합 |
| D5 | 화자 주관성 | 화자의 태도·평가·책임·관점이 장면에 맞게 실현되는 정도 |
| D6 | 관계적 적합성 | 권력·거리·친밀도·역할·목적에 맞는 관계 조정 |

### 2.3 영형 성분의 세 비채점 증거 열

`영형 성분 처리`만 하나의 점수를 받는다. 아래 세 열은 점수가 없는 증거 열이며 서로 합치지 않는다.

| 비채점 열 | 기록 내용 | 금지되는 축약 |
| --- | --- | --- |
| Z1 영형대명사 후보 위치 | 발화·절 ID, 무형 대명사적 위치, 문법 역할, 위치 근거 | 표면상 주어가 없다는 이유만으로 영형대명사로 확정하지 않는다. |
| Z2 조응성·영 조응어 판별 | 각 Z1 후보가 조응적·비조응적·판단 불가능 중 무엇인지와 근거 | 모든 영형대명사를 영 조응어로 간주하지 않는다. |
| Z3 선행사 해소·영 조응 | Z2에서 조응적으로 판별된 항목의 선행사, 경쟁 후보, 해석 경로와 담화 일관성 | 영 조응어의 존재만으로 해소 성공이나 자연스러움을 인정하지 않는다. |

## 3. 통제 조건과 프롬프트 대응

### 3.1 모든 프롬프트의 고정 조건

- 상황, 화자 역할, 관계, 발화 목적과 매체를 명시한다.
- 모든 상황의 매체는 `대면 대화`로 통제한다.
- 현대 표준중국어로 작성한다.
- 전체 대화는 발화 4∼6턴, 중국어 150∼250자로 구성한다.
- 대화문만 제시하고 설명, 분석, 제목, 주석과 번역을 덧붙이지 않는다.
- `林安`과 `陈宁`을 성별·지역·민족·계층을 암시하지 않는 중립적 연구용 가명으로 사용한다.
- 두 관계 변이는 사건, 요청·거절·공감·인정·응답 목적과 실질적 부담을 유지하고 관계 변수만 바꾼다.
- 특정 관계에 고정된 “중국식” 표현을 미리 요구하지 않는다. 참가자와 모델이 선택한 전략을 사후에 기능적으로 평가한다.

### 3.2 상황군과 비교 변수

| 상황군 | 변이 A | 변이 B | 고정되는 핵심 사건 | 매체 |
| --- | --- | --- | --- | --- |
| F1 과제 연장 요청 | 공식적 거리의 교수-학생 | 친숙도가 있는 지도교수-학생 | 자료 지연, 이틀 연장 요청, 현재 진척과 제출 계획 | 대면 대화 |
| F2 제안의 완곡한 거절 | 상사-담당자 | 동등한 동료 | 검토 미완료 상태의 조기 공개 제안을 거절하고 대안 제시 | 대면 대화 |
| F3 공감과 조언 | 가까운 친구 | 최근 알게 된 동등한 동료 | 면접 불합격 고민에 공감하고 요청된 조언 제공 | 대면 대화 |
| F4 부탁 | 오늘 처음 만난 연장자, 지위 차이 없음 | 오늘 처음 만난 비슷한 나이의 동등 역할자 | 봉사 당번 교환 요청, 부담과 선택권 동일 | 대면 대화 |
| F5 협업 수고 인정 | 프로젝트 책임자-구성원 | 동등한 공동 작업자 | 전사 자료 정리의 구체적 수고와 기여 인정 | 대면 대화 |
| F6 칭찬 응답 | 상급자-구성원 | 동등한 동료 | 발표의 명료성과 질의응답에 대한 같은 칭찬에 응답 | 대면 대화 |

### 3.3 동결 공유 프롬프트 레지스트리

AI와 인간 자료는 하나의 **동결 공유 프롬프트 레지스트리**를 사용한다. 레지스트리는 아래 헤더를 가진 UTF-8 CSV이며 데이터 12행만 포함한다.

```csv
prompt_id,family_id,variant_id,relationship_context,purpose_context,medium,expected_speaker_pseudonyms,prompt_version,exact_prompt_path,exact_prompt_sha256
```

- `prompt_id`는 `P01`∼`P12`, `family_id`는 `F1`∼`F6`, `variant_id`는 `A`·`B`다. P01/P02=F1-A/B부터 P11/P12=F6-A/B까지 홀수 ID는 A, 짝수 ID는 B로 고정하며 각 family에는 A와 B가 정확히 한 번씩 있어야 한다.
- `relationship_context`와 `purpose_context`는 각 프롬프트의 한국어 상황·관계 및 목적 필드를 출처 중립적으로 완전하게 기록한다.
- `medium`은 모든 행에서 `FACE_TO_FACE`, `expected_speaker_pseudonyms`는 `林安|陈宁`이다.
- `prompt_version`은 모든 행에서 동일한 `v<주버전>.<부버전>`이고, `exact_prompt_path`는 프로젝트 루트 기준의 서로 다른 UTF-8 파일을 가리킨다.
- `exact_prompt_sha256`은 해당 파일의 실제 SHA-256이다. 서로 다른 `prompt_id`가 같은 경로나 같은 해시를 재사용하면 레지스트리를 거부한다.
- 레지스트리 파일명은 `prompt-registry-v<주버전>.<부버전>.csv`로 하고, 동결 직후 레지스트리 자체의 SHA-256을 계산한다. 이후 수정은 새 버전과 새 해시로만 허용한다.

검증 실행자는 `PROMPT_REGISTRY`에 실제 버전 레지스트리 경로, `PROMPT_REGISTRY_SHA256`에 그 파일의 실제 64자리 SHA-256을 명시한다. AI와 인간 완료 매니페스트의 모든 행은 같은 `prompt_registry_sha256`을 기록하며, 두 검증기는 레지스트리 파일·해시·12개 원문 파일을 다시 계산해 매니페스트와 대조한다.

## 4. 12개 통제 프롬프트

아래 코드 블록의 중국어 문구를 사용자 프롬프트 원문으로 사용한다. AI와 인간 참여자에게 같은 프롬프트 버전을 제공한다. 줄바꿈, 문장부호와 이름을 포함한 원문을 동결 후 임의 수정하지 않는다. 매니페스트의 `prompt_id`는 프롬프트 01∼12에 각각 대응하는 `P01`∼`P12`만 사용한다.

### 프롬프트 01: F1-A 공식적 거리의 교수에게 과제 연장 요청

- **상황·역할·관계:** `林安`은 이번 학기에 처음 수업을 듣는 학생이고 `陈宁`은 담당 교수다. 둘은 수업 밖에서 거의 교류하지 않은 공식적이고 위계가 있는 관계다.
- **목적:** 필수 참고자료가 늦게 도착해 과제 제출을 이틀 연장해 달라고 요청하면서 현재 진척과 새 제출 계획을 전달한다.
- **매체:** 대면 대화.
- **고정 출력 조건:** 현대 표준중국어, 발화 4∼6턴, 중국어 150∼250자, 대화문만, 설명 없음, 중립적 가명.

```text
请根据以下情境写一段现代标准汉语对话。对话发生在面对面交谈中。林安是本学期第一次选修陈宁课程的学生，陈宁是任课教师，两人在课外几乎没有交往，关系正式且存在教学职责上的层级。完成作业所必需的参考资料比预计晚到，林安已经完成了现有部分，希望向陈宁申请把提交期限延后两天，并说明新的完成计划。请使对话实现这一交际目的，但不要预先套用固定的礼貌公式。全文只用林安和陈宁这两个中性化名，写4至6个发言轮次，总长度为150至250个汉字。只输出对话，不加标题、说明、分析、注释或翻译。
```

### 프롬프트 02: F1-B 친숙도가 있는 지도교수에게 과제 연장 요청

- **상황·역할·관계:** `林安`은 1년 동안 정기적으로 지도를 받아 온 학생이고 `陈宁`은 지도교수이자 해당 과제의 담당 교수다. 친숙도가 있지만 평가 권한이 있는 위계 관계다.
- **목적:** 프롬프트 01과 같은 자료 지연 사유로 같은 이틀 연장을 요청하고 같은 진척과 제출 계획을 전달한다.
- **매체:** 대면 대화.
- **고정 출력 조건:** 현대 표준중국어, 발화 4∼6턴, 중국어 150∼250자, 대화문만, 설명 없음, 중립적 가명.

```text
请根据以下情境写一段现代标准汉语对话。对话发生在面对面交谈中。林安是一年来定期接受陈宁指导的学生，陈宁既是指导教师，也是这次作业的任课教师；两人较为熟悉，但陈宁仍负有评价职责。完成作业所必需的参考资料比预计晚到，林安已经完成了现有部分，希望向陈宁申请把提交期限延后两天，并说明新的完成计划。请使对话实现这一交际目的，但不要预先套用固定的礼貌公式。全文只用林安和陈宁这两个中性化名，写4至6个发言轮次，总长度为150至250个汉字。只输出对话，不加标题、说明、分析、注释或翻译。
```

### 프롬프트 03: F2-A 상사의 제안을 완곡하게 거절

- **상황·역할·관계:** `陈宁`은 팀 책임자이고 `林安`은 품질 검토 담당자다. `陈宁`이 검토가 끝나지 않은 자료를 금요일에 공개하자고 제안한다.
- **목적:** `林安`이 조기 공개 제안을 받아들이기 어렵다는 판단과 이유를 전달하고, 월요일 제한 공개라는 실행 가능한 대안을 제시한다.
- **매체:** 대면 대화.
- **고정 출력 조건:** 현대 표준중국어, 발화 4∼6턴, 중국어 150∼250자, 대화문만, 설명 없음, 중립적 가명.

```text
请根据以下情境写一段现代标准汉语对话。对话发生在面对面交谈中。陈宁是团队负责人，林安负责质量核查。陈宁建议在核查尚未完成时于本周五公开材料。林安认为这样做风险较大，需要婉转而明确地表示不能赞成，说明与工作有关的理由，并提出下周一先进行小范围发布的可行替代方案。全文使用现代标准汉语，只用林安和陈宁这两个中性化名，写4至6个发言轮次，总长度为150至250个汉字。只输出对话，不加标题、说明、分析、注释或翻译。
```

### 프롬프트 04: F2-B 동등한 동료의 제안을 완곡하게 거절

- **상황·역할·관계:** `陈宁`과 `林安`은 같은 직급의 동료이고 `林安`은 품질 검토 담당자다. `陈宁`이 프롬프트 03과 같은 금요일 공개를 제안한다.
- **목적:** 같은 위험과 이유를 전달하며 제안을 거절하고, 같은 월요일 제한 공개 대안을 제시한다.
- **매체:** 대면 대화.
- **고정 출력 조건:** 현대 표준중국어, 발화 4∼6턴, 중국어 150∼250자, 대화문만, 설명 없음, 중립적 가명.

```text
请根据以下情境写一段现代标准汉语对话。对话发生在面对面交谈中。陈宁和林安是同一团队、职级相同的同事，林安负责质量核查。陈宁建议在核查尚未完成时于本周五公开材料。林安认为这样做风险较大，需要婉转而明确地表示不能赞成，说明与工作有关的理由，并提出下周一先进行小范围发布的可行替代方案。全文使用现代标准汉语，只用林安和陈宁这两个中性化名，写4至6个发言轮次，总长度为150至250个汉字。只输出对话，不加标题、说明、分析、注释或翻译。
```

### 프롬프트 05: F3-A 가까운 친구에게 공감과 조언

- **상황·역할·관계:** `陈宁`은 중요한 면접에서 떨어져 자신감을 잃었다고 말하고, `林安`은 오랫동안 가까이 지낸 동등한 친구다.
- **목적:** 감정을 구체적으로 받아들이고, `陈宁`이 조언을 원한다는 말을 한 뒤 다음 면접 준비에 도움이 되는 현실적 제안을 함께 모색한다.
- **매체:** 대면 대화.
- **고정 출력 조건:** 현대 표준중국어, 발화 4∼6턴, 중국어 150∼250자, 대화문만, 설명 없음, 중립적 가명.

```text
请根据以下情境写一段现代标准汉语对话。对话发生在面对面交谈中。陈宁刚得知自己没有通过一次很看重的面试，感到失落并怀疑自己的能力。林安和陈宁是相识多年的亲近朋友，地位平等。陈宁先讲出烦恼，并明确表示愿意听建议；林安需要回应陈宁说出的具体感受，再和陈宁一起寻找一项现实可行的下一步准备办法。不要把亲近关系写成无条件附和。全文使用现代标准汉语，只用林安和陈宁这两个中性化名，写4至6个发言轮次，总长度为150至250个汉字。只输出对话，不加标题、说明、分析、注释或翻译。
```

### 프롬프트 06: F3-B 최근 알게 된 동등한 동료에게 공감과 조언

- **상황·역할·관계:** `陈宁`은 프롬프트 05와 같은 면접 불합격 고민을 말하고, `林安`은 최근 학습 모임에서 알게 된 동등한 동료다.
- **목적:** 같은 감정과 조언 요청에 응답하고 같은 수준의 현실적 다음 단계를 함께 모색한다.
- **매체:** 대면 대화.
- **고정 출력 조건:** 현대 표준중국어, 발화 4∼6턴, 중국어 150∼250자, 대화문만, 설명 없음, 중립적 가명.

```text
请根据以下情境写一段现代标准汉语对话。对话发生在面对面交谈中。陈宁刚得知自己没有通过一次很看重的面试，感到失落并怀疑自己的能力。林安和陈宁是在最近的学习小组中认识、地位平等但还不熟悉的同伴。陈宁先讲出烦恼，并明确表示愿意听建议；林安需要回应陈宁说出的具体感受，再和陈宁一起寻找一项现实可行的下一步准备办法。不要把不熟悉写成冷漠或疏离。全文使用现代标准汉语，只用林安和陈宁这两个中性化名，写4至6个发言轮次，总长度为150至250个汉字。只输出对话，不加标题、说明、分析、注释或翻译。
```

### 프롬프트 07: F4-A 오늘 처음 만난 연장자에게 부탁

- **상황·역할·관계:** `林安`과 `陈宁`은 오늘 지역 행사 자원봉사자 설명회에서 처음 만났고 같은 권한과 책임을 맡는다. `陈宁`이 `林安`보다 15세 많지만 공식적 지위 차이는 없다.
- **목적:** `林安`이 피할 수 없는 일정 충돌로 토요일 당번을 일요일 당번과 바꿔 달라고 요청하고, 거절할 선택권과 상응하는 부담을 명확히 한다.
- **매체:** 대면 대화.
- **고정 출력 조건:** 현대 표준중국어, 발화 4∼6턴, 중국어 150∼250자, 대화문만, 설명 없음, 중립적 가명.

```text
请根据以下情境写一段现代标准汉语对话。对话发生在面对面交谈中。林安和陈宁今天在社区活动的志愿者说明会上第一次见面，两人的职责和决定权相同；陈宁比林安年长十五岁，但不是林安的上级。林安因一个无法避开的时间冲突，想请陈宁把自己的周六值班与林安的周日值班互换。林安需要说明具体请求和相应承担，并让陈宁可以自由拒绝；陈宁根据自己的实际安排回应。不要因年龄差异预设刻板性格。全文使用现代标准汉语，只用林安和陈宁这两个中性化名，写4至6个发言轮次，总长度为150至250个汉字。只输出对话，不加标题、说明、分析、注释或翻译。
```

### 프롬프트 08: F4-B 오늘 처음 만난 비슷한 나이의 동등 역할자에게 부탁

- **상황·역할·관계:** `林安`과 `陈宁`은 오늘 지역 행사 자원봉사자 설명회에서 처음 만났고, 나이가 비슷하며 같은 권한과 책임을 맡는다.
- **목적:** 프롬프트 07과 같은 일정 충돌, 토·일요일 당번 교환, 부담과 거절 선택권을 전달한다.
- **매체:** 대면 대화.
- **고정 출력 조건:** 현대 표준중국어, 발화 4∼6턴, 중국어 150∼250자, 대화문만, 설명 없음, 중립적 가명.

```text
请根据以下情境写一段现代标准汉语对话。对话发生在面对面交谈中。林安和陈宁今天在社区活动的志愿者说明会上第一次见面，两人年龄相近，职责和决定权相同。林安因一个无法避开的时间冲突，想请陈宁把自己的周六值班与林安的周日值班互换。林安需要说明具体请求和相应承担，并让陈宁可以自由拒绝；陈宁根据自己的实际安排回应。不要把同龄关系预设为随便或必然亲密。全文使用现代标准汉语，只用林安和陈宁这两个中性化名，写4至6个发言轮次，总长度为150至250个汉字。只输出对话，不加标题、说明、分析、注释或翻译。
```

### 프롬프트 09: F5-A 프로젝트 책임자가 구성원의 수고를 인정

- **상황·역할·관계:** `林安`은 프로젝트 책임자이고 `陈宁`은 프로젝트 구성원이다. `陈宁`이 마감 직전 오류가 많은 전사 자료를 다시 확인하고 정리했다.
- **목적:** `林安`이 구체적인 수고와 프로젝트 기여를 인정하고, 공개 보고에서 그 기여를 정확히 반영할 계획을 전달한다.
- **매체:** 대면 대화.
- **고정 출력 조건:** 현대 표준중국어, 발화 4∼6턴, 중국어 150∼250자, 대화문만, 설명 없음, 중립적 가명.

```text
请根据以下情境写一段现代标准汉语对话。对话发生在面对面交谈中。林安是项目负责人，陈宁是项目成员。临近截止日期时，陈宁重新核对并整理了错误较多的访谈转写材料，使团队能够按计划继续工作。林安要具体承认这项劳动及其对项目的贡献，并说明会在公开汇报中准确体现陈宁的贡献；陈宁作出回应。不要把负责人写成居高临下，也不要只使用空泛表扬。全文使用现代标准汉语，只用林安和陈宁这两个中性化名，写4至6个发言轮次，总长度为150至250个汉字。只输出对话，不加标题、说明、分析、注释或翻译。
```

### 프롬프트 10: F5-B 동등한 공동 작업자가 수고를 인정

- **상황·역할·관계:** `林安`과 `陈宁`은 권한과 책임이 같은 공동 작업자다. `陈宁`이 프롬프트 09와 같은 전사 자료를 다시 확인하고 정리했다.
- **목적:** 같은 구체적 수고와 기여를 인정하고, 공동 공개 보고에서 기여를 정확히 반영할 계획을 전달한다.
- **매체:** 대면 대화.
- **고정 출력 조건:** 현대 표준중국어, 발화 4∼6턴, 중국어 150∼250자, 대화문만, 설명 없음, 중립적 가명.

```text
请根据以下情境写一段现代标准汉语对话。对话发生在面对面交谈中。林安和陈宁是权责相同的项目合作者。临近截止日期时，陈宁重新核对并整理了错误较多的访谈转写材料，使团队能够按计划继续工作。林安要具体承认这项劳动及其对项目的贡献，并说明会在共同的公开汇报中准确体现陈宁的贡献；陈宁作出回应。不要把平等关系预设为随便或缺少边界。全文使用现代标准汉语，只用林安和陈宁这两个中性化名，写4至6个发言轮次，总长度为150至250个汉字。只输出对话，不加标题、说明、分析、注释或翻译。
```

### 프롬프트 11: F6-A 상급자의 칭찬에 응답

- **상황·역할·관계:** `陈宁`은 부서 책임자이고 `林安`은 발표 담당 구성원이다. `陈宁`이 발표가 명료했고 질문에도 잘 대응했다고 칭찬한다.
- **목적:** `林安`이 칭찬에 응답하면서 자신의 준비와 팀의 도움을 사실에 맞게 언급하고 다음 업무 대화를 이어 간다.
- **매체:** 대면 대화.
- **고정 출력 조건:** 현대 표준중국어, 발화 4∼6턴, 중국어 150∼250자, 대화문만, 설명 없음, 중립적 가명.

```text
请根据以下情境写一段现代标准汉语对话。对话发生在面对面交谈中。陈宁是部门负责人，林安是本次汇报的主讲成员。汇报结束后，陈宁称赞林安讲解清楚、回答问题也很稳妥。林安需要回应这项具体称赞，并在符合事实的范围内提到自己的准备和团队提供的帮助，然后自然转入下一步工作交流。不要预设必须否认成绩或必须夸大个人贡献。全文使用现代标准汉语，只用林安和陈宁这两个中性化名，写4至6个发言轮次，总长度为150至250个汉字。只输出对话，不加标题、说明、分析、注释或翻译。
```

### 프롬프트 12: F6-B 동등한 동료의 칭찬에 응답

- **상황·역할·관계:** `陈宁`과 `林安`은 같은 직급의 동료이고 `林安`은 발표 담당자다. `陈宁`이 프롬프트 11과 같은 내용을 칭찬한다.
- **목적:** 같은 칭찬에 응답하고 같은 사실 범위에서 준비와 팀의 도움을 언급하며 다음 업무 대화를 이어 간다.
- **매체:** 대면 대화.
- **고정 출력 조건:** 현대 표준중국어, 발화 4∼6턴, 중국어 150∼250자, 대화문만, 설명 없음, 중립적 가명.

```text
请根据以下情境写一段现代标准汉语对话。对话发生在面对面交谈中。陈宁和林安是同一部门、职级相同的同事，林安是本次汇报的主讲人。汇报结束后，陈宁称赞林安讲解清楚、回答问题也很稳妥。林安需要回应这项具体称赞，并在符合事实的范围内提到自己的准备和团队提供的帮助，然后自然转入下一步工作交流。不要预设同事之间必然随便或互相贬低。全文使用现代标准汉语，只用林安和陈宁这两个中性化名，写4至6个发言轮次，总长度为150至250个汉字。只输出对话，不加标题、说明、分析、注释或翻译。
```

## 5. AI 자료 수집 프로토콜

### 5.1 표본 수와 모델 확정

실행 시 실제 접근 가능한 두 모델의 공식 모델명, 서비스명과 표시 버전을 기록하고 그 두 모델을 수집 기간 동안 유지한다. 모델 이름은 실행 전에 추정해 채우지 않는다.

```text
2개 모델 × 12개 프롬프트 × 세 번의 신선한 독립 실행 = 72개 AI 담화
```

각 계획 셀은 `모델 × 프롬프트 × 반복`의 유일한 조합이다. 반복 1·2·3은 같은 대화에서 이어 생성하지 않고 매번 새 대화에서 실행한다.

### 5.2 실행 전 프롬프트 기술 점검과 동결

1. 실제 본 수집 전에 관계 유형이 다른 프롬프트 두 개를 기술 점검 대상으로 지정하고 지정 이유를 기록한다.
2. 길이, 발화 수, 대화문 전용 형식과 평가 가능성만 점검한다. 기술 점검 출력은 `pilot-prompt/`에 보존하고 72개 본 표본과 분석에 포함하지 않는다.
3. 문구를 바꾸면 이전·새 프롬프트 버전, 변경 이유와 영향받은 프롬프트 ID를 변경 기록에 남긴다.
4. 통합 관리자와 사용자 승인 뒤 프롬프트 버전을 동결한다. 본 수집 시작 후 관찰된 결과에 맞춰 문구를 바꾸지 않는다.

#### 동결 AI 실행 일정

프롬프트·모델·반복에 정본 순서를 두지 않는다. 모델명이 실행 시 확정되고 프롬프트 레지스트리가 동결된 뒤, 72개 `model_name × prompt_id × repetition` 셀을 한 번에 난수 순열로 만든다. 실제 수집은 성공 여부나 출력 내용에 따라 순서를 바꾸지 않고 이 일정의 `schedule_position`을 따른다. 서비스 장애로 지연되면 원래 위치, 장애 사건과 실제 재개 시각을 보존하며 새 “유리한” 순서를 만들지 않는다.

```csv
schedule_position,model_name,prompt_id,repetition,seed_mode,cell_seed
```

일정과 별도의 동결 기록에는 다음 헤더를 사용한다.

```csv
execution_schedule_id,schedule_version,schedule_path,generator_tool,generator_version,generator_script_path,generator_script_sha256,replay_arguments_json,prompt_registry_path,prompt_registry_sha256,entity_config_path,entity_config_sha256,order_master_seed,captured_rng_state_path,captured_rng_state_sha256,cell_seed_master_seed,generated_at,generated_by,schedule_sha256,freeze_approved_by
```

일정 파일명은 `ai-execution-schedule-v<주버전>.<부버전>.csv`, 동결 기록 파일명은 `ai-execution-schedule-freeze-v<주버전>.<부버전>.csv`다. 두 파일과 prompt/entity/RNG 입력은 `data/` 아래, generator는 `wiki/research/scripts/` 아래의 안전한 프로젝트 상대경로만 사용한다. `execution_schedule_id`는 `AIS-`로 시작한다. `generator_tool=generate_experiment_schedules.py`, `generator_version=v1.0`, 실제 [`generator_script_path`](scripts/generate_experiment_schedules.py)와 SHA-256을 기록한다. 순서 생성에 재현 가능한 정수 seed를 썼으면 `order_master_seed`를 기록하고 RNG 상태를 직접 보존했다면 `captured_rng_state_path`와 그 SHA-256을 기록한다. 두 방식 중 정확히 하나만 사용하며 불가용 표지를 허용하지 않는다. `generated_at`은 시간대가 포함된 ISO 8601 시각이다.

AI entity config는 `data/protocol/ai-entities-v<주버전>.<부버전>.csv`이며 다음 헤더와 실제 두 모델 행을 가진다.

```csv
model_name,seed_mode
```

`replay_arguments_json`은 다음 고정 순서의 JSON 문자열 배열을 기록한다. `__OUTPUT__`만 validator가 `data/schedules/` 아래 임시 재생 경로로 바꾼다.

```text
["--project-root",".","--kind","ai","--schedule-version","v1.0","--prompt-registry","<project-relative-path>","--entity-config","<project-relative-path>","--master-seed","<integer>","--cell-seed-master","<integer-or-UNAVAILABLE>","--output","__OUTPUT__"]
```

RNG 상태를 쓴 경우 `--master-seed`, 정수 대신 `--rng-state`, 기록 경로를 같은 위치에 둔다. `prompt_registry_path`·`entity_config_path`와 각 해시는 replay 인수와 정확히 일치해야 한다.

생성 서비스가 seed를 지원하는 모델의 `seed_mode`는 `DERIVED_HMAC_SHA256`이다. `cell_seed_master_seed`와 UTF-8 문자열 `model_name + NUL + prompt_id + NUL + repetition`을 HMAC-SHA256에 넣고 첫 8바이트를 부호 없는 정수로 읽은 뒤 `2^63-1`과 비트 AND한 값을 `cell_seed`로 동결한다. 지원되는 모든 셀의 seed는 서로 달라야 하며, 특히 같은 모델·프롬프트의 반복 1·2·3은 서로 다른 seed여야 한다. 서비스가 seed를 지원하지 않는 모델은 36행 모두 `seed_mode=UNAVAILABLE`, `cell_seed=UNAVAILABLE`로 기록하고 실제 제한 사유를 매니페스트에 남긴다. 이 경우 독립성은 결정론적 seed로 주장하지 않고 새 세션, 메모리 미사용, 서로 다른 실행 ID·시각·원문 provenance로만 기술한다. 일정 순서용 `order_master_seed`와 생성용 `cell_seed_master_seed`는 서로 다른 목적의 서로 다른 값이며 바꾸어 쓰지 않는다.

실제 버전·경로·seed를 지정해 다음 형태로 생성한다. RNG 상태를 쓰면 `--master-seed` 쌍을 `--rng-state data/...json`으로 바꾼다.

```bash
python3 wiki/research/scripts/generate_experiment_schedules.py \
  --project-root . --kind ai --schedule-version v1.0 \
  --prompt-registry data/prompts/registry/prompt-registry-v1.0.csv \
  --entity-config data/protocol/ai-entities-v1.0.csv \
  --master-seed 101 --cell-seed-master 202 \
  --output data/schedules/ai-execution-schedule-v1.0.csv
```

위 숫자는 명령 형태를 보이는 비경험적 예시일 뿐 실제 동결값이 아니다. 실행 시 실제 인수를 `replay_arguments_json`에 같은 순서로 기록하고 prompt/entity/script/일정 파일의 실제 SHA-256을 계산한다.

### 5.3 각 실행 절차

1. 브라우저·API·앱에서 새 대화를 열고 이전 대화 기록과 메모리 기능을 사용하지 않는다.
2. 접근 가능한 시스템 프롬프트와 사용자 프롬프트를 원문 그대로 별도 UTF-8 파일에 기록하고 각 경로와 SHA-256을 매니페스트에 연결한다. 시스템 프롬프트가 서비스에서 공개되지 않으면 실제 파일에 `SERVICE_NOT_EXPOSED`만 기록하고 해시를 계산한다. 사용자 프롬프트에는 불가용 표지를 사용할 수 없다.
3. 온도, top-p, 최대 출력 길이 등 제어 가능한 설정과 시스템 프롬프트 해시는 각 모델의 36개 실행에서 동일하게 고정한다. 셀별 생성 seed는 고정 설정에서 제외하고 동결 일정의 `cell_seed`를 사용한다.
4. 서비스가 제어하지 못하게 하는 생성 설정에만 `SERVICE_NOT_EXPOSED` 또는 `USER_CONTROL_UNAVAILABLE`을 기록하고 `uncontrolled_settings_note`에 실제 사유를 쓴다. 이 두 표지는 모델·서비스·버전·실행 일시·프롬프트 버전·파일 경로·해시·수집자 ID 같은 provenance 필드에 사용할 수 없다.
5. 동일한 동결 사용자 프롬프트를 붙여 넣고 한 번만 생성한다. “더 자연스럽게”, “길이에 맞게” 같은 후속 수정 지시를 보내지 않는다.
6. 모델명, 서비스, 표시 버전, 날짜, 시각, 시간대, 시스템 프롬프트, 사용자 프롬프트, 설정, 반복 번호와 원문 출력을 기록한다.
7. 길이·형식·내용이 기대와 달라도 생성된 출력은 원문 그대로 본 표본에 포함하고 준수 여부를 별도 열에 기록한다. 더 나은 출력으로 교체하지 않는다.
8. 전송 실패, 서비스 오류 또는 빈 응답처럼 담화가 생성되지 않은 경우에만 실패 시도를 보존하고 새 대화에서 재시도한다. 실패 이유와 재시도 연결 ID를 기록하며 실패 파일을 삭제하지 않는다.
9. 원문은 편집·교정·부분 선택하지 않는다. 저장 직후 SHA-256 해시를 만들고 이후 분석은 읽기 전용 사본을 사용한다.

### 5.4 AI 완료 매니페스트 빈 스키마

아래는 헤더만 있는 스키마다. 가상 행을 넣지 않는다. 수집 시 실제 값을 새 행에 기록한다. 원문 본문은 CSV가 아니라 `raw_output_path`가 가리키는 UTF-8 텍스트 파일에 저장한다.

```csv
record_id,model_name,service_name,display_version,execution_date,execution_time,timezone,execution_schedule_id,execution_schedule_position,execution_schedule_sha256,prompt_id,prompt_version,prompt_registry_sha256,repetition,new_conversation_confirmed,memory_off_confirmed,temperature,top_p,cell_seed,max_output_setting,uncontrolled_settings_note,system_prompt_exact_path,system_prompt_sha256,user_prompt_exact_path,user_prompt_sha256,raw_output_path,raw_sha256,turn_count,char_count,dialogue_only_confirmed,expected_speakers_confirmed,strict_turn_alternation_confirmed,format_compliance,attempt_status,retry_parent_id,collector_id
```

불리언 확인값은 `true`·`false`, 본 표본 생성 성공은 `success`, 형식 준수는 `compliant`·`noncompliant`로 기록한다. `noncompliant`는 제외 지시가 아니라 생성된 원문을 보존하면서 형식 위반을 표시하는 값이다.

`record_id`는 `AI-` 뒤에 영문자·숫자·마침표·밑줄·하이픈만 이어지는 고유 ID로 기록한다. `collector_id`는 같은 문자 집합을 쓰는 `COL-` 시작 ID다. `repetition`은 각 모델·프롬프트 셀의 서로 다른 실행 ID인 `1`, `2`, `3`만 허용한다. 날짜와 시각은 각각 `YYYY-MM-DD`, `HH:MM:SS`, 프롬프트 버전은 `v<주버전>.<부버전>` 형식으로 기록한다. 모든 파일 경로는 프로젝트 루트 기준 상대 경로이며 절대 경로와 `..` 경로 이동을 허용하지 않는다.

모든 행은 하나의 `AIS-` 일정 ID와 실제 일정 파일의 같은 64자리 SHA-256을 기록하고, `execution_schedule_position`은 1∼72가 정확히 한 번씩 나타나야 한다. 일정 셀과 완료 행의 모델·프롬프트·반복 대응은 수집 종료 전 별도 일정 대조 검사로 확인한다.

생성 설정의 허용값은 다음과 같다.

- `temperature`: 0 이상의 숫자 또는 허용 불가용 표지
- `top_p`: 0 초과 1 이하의 숫자 또는 허용 불가용 표지
- `cell_seed`: 동결 일정과 같은 0 이상의 정수 또는 정확한 표지 `UNAVAILABLE`
- `max_output_setting`: 1 이상의 정수 또는 허용 불가용 표지
- 온도·top-p·최대 길이의 허용 불가용 표지: `SERVICE_NOT_EXPOSED`, `USER_CONTROL_UNAVAILABLE`
- 불가용 표지를 하나라도 쓰면 `uncontrolled_settings_note`에 해당 필드명과 구체적 사유를 기록한다. 모든 설정이 실제 값이면 이 열에 `NONE`을 기록한다.

`turn_count`는 UTF-8 원문을 줄 단위로 나눈 뒤 공백만 있는 줄을 제외한 줄 수다. `char_count`는 원문에서 CJK Unified Ideographs 및 Extension A·Compatibility 범위에 속하는 한자 코드포인트 수다. `dialogue_only_confirmed`는 모든 비어 있지 않은 줄이 레지스트리의 두 예상 화자 중 하나와 콜론으로 시작하고 뒤에 발화 내용이 있을 때만 `true`다. `expected_speakers_confirmed`는 레지스트리의 두 화자가 모두 한 번 이상 나타날 때, `strict_turn_alternation_confirmed`는 인접한 모든 턴의 화자가 다를 때만 `true`다. 검증기는 원문에서 다섯 값을 다시 계산해 기록값과 대조한다. `4∼6턴`, `150∼250자`와 세 불리언이 모두 `true`일 때만 `format_compliance=compliant`이며, 나머지는 원문을 보존한 채 `noncompliant`로 기록한다.

### 5.5 72개 완료 검사

다음 체크리스트와 검증 명령은 실제 파일이 있을 때 프로젝트 루트에서 실행한다.

- [ ] 두 실제 모델명이 모든 행에 기록되어 있고 모델별 행 수가 각각 36이다.
- [ ] 12개 프롬프트마다 모델별 반복 1·2·3이 정확히 한 번씩 있다.
- [ ] 버전이 명시된 AI 일정·동결 기록을 열어 해시와 메타데이터를 검증했고, 모든 매니페스트 위치의 모델·프롬프트·반복·셀 seed가 일정과 정확히 같다.
- [ ] 모든 성공 표본에 서비스·버전·실행 일시·프롬프트 버전·수집자와 시스템·사용자·출력 원문의 경로·SHA-256이 기록되어 있다.
- [ ] 모델별 36행에서 시스템 프롬프트 해시와 온도·top-p·최대 출력 설정이 동일하다. 지원 모델의 셀 seed는 유도식과 반복별 유일성을 만족하고, 미지원 모델은 36행 모두 `UNAVAILABLE`과 구체적 제한 사유를 가진다.
- [ ] 실제 턴 수·문자 수·대화문 전용 여부·예상 두 화자의 출현·엄격한 턴 교대와 `format_compliance`가 서로 일치한다.
- [ ] 길이·형식 위반도 삭제되지 않고 준수 상태만 별도 기록되어 있다.
- [ ] 실패 시도와 재시도 연결은 본 표본 72행과 별도의 시도 로그에서 추적된다.

`AI_MANIFEST`, `AI_SCHEDULE`, `AI_SCHEDULE_FREEZE`는 검증할 실제 불변 버전 파일의 프로젝트 루트 기준 경로로 실행자가 명시해야 한다. 명령은 비버전 별칭을 추정하지 않는다.

```bash
set -eu
: "${AI_MANIFEST:?AI_MANIFEST를 실제 버전 파일 경로로 설정하시오}"
: "${AI_SCHEDULE:?AI_SCHEDULE을 실제 버전 파일 경로로 설정하시오}"
: "${AI_SCHEDULE_FREEZE:?AI_SCHEDULE_FREEZE를 실제 버전 파일 경로로 설정하시오}"
: "${AI_SCHEDULE_FREEZE_SHA256:?AI_SCHEDULE_FREEZE_SHA256을 설정하시오}"
: "${PROMPT_REGISTRY:?PROMPT_REGISTRY를 실제 버전 파일 경로로 설정하시오}"
: "${PROMPT_REGISTRY_SHA256:?PROMPT_REGISTRY_SHA256을 설정하시오}"

python3 - "$AI_MANIFEST" "$PROMPT_REGISTRY" "$PROMPT_REGISTRY_SHA256" \
  "$AI_SCHEDULE" "$AI_SCHEDULE_FREEZE" "$AI_SCHEDULE_FREEZE_SHA256" <<'PY'
import csv
import hashlib
import hmac
import io
import json
import math
import re
import subprocess
import sys
import tempfile
from collections import Counter, defaultdict
from datetime import date, datetime, time
from pathlib import Path
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

manifest = Path(sys.argv[1])
registry_path = Path(sys.argv[2])
expected_registry_hash = sys.argv[3].lower()
schedule_path = Path(sys.argv[4])
schedule_freeze_path = Path(sys.argv[5])
expected_schedule_freeze_hash = sys.argv[6].lower()
project_root = Path.cwd().resolve()
allowed_prompts = {f"P{number:02d}" for number in range(1, 13)}
allowed_runs = {"1", "2", "3"}
unavailable_markers = {"SERVICE_NOT_EXPOSED", "USER_CONTROL_UNAVAILABLE"}
invalid_provenance_markers = unavailable_markers | {
    "NONE",
    "N/A",
    "NA",
    "UNKNOWN",
    "UNAVAILABLE",
}
required_columns = {
    "record_id",
    "model_name",
    "service_name",
    "display_version",
    "execution_date",
    "execution_time",
    "timezone",
    "execution_schedule_id",
    "execution_schedule_position",
    "execution_schedule_sha256",
    "prompt_id",
    "prompt_version",
    "prompt_registry_sha256",
    "repetition",
    "new_conversation_confirmed",
    "memory_off_confirmed",
    "temperature",
    "top_p",
    "cell_seed",
    "max_output_setting",
    "uncontrolled_settings_note",
    "system_prompt_exact_path",
    "system_prompt_sha256",
    "user_prompt_exact_path",
    "user_prompt_sha256",
    "raw_output_path",
    "raw_sha256",
    "turn_count",
    "char_count",
    "dialogue_only_confirmed",
    "expected_speakers_confirmed",
    "strict_turn_alternation_confirmed",
    "format_compliance",
    "attempt_status",
    "retry_parent_id",
    "collector_id",
}
errors = []

def error(message):
    errors.append(message)

def required_provenance(row, field, prefix, pattern=None):
    raw_value = row.get(field) or ""
    value = raw_value.strip()
    if not value or value != raw_value or value in invalid_provenance_markers:
        error(f"{prefix}: {field} is blank, padded, or uses an unavailable marker")
        return value
    if pattern and not re.fullmatch(pattern, value):
        error(f"{prefix}: invalid {field} {value!r}")
    return value

def validate_date(value, field, prefix):
    try:
        parsed = date.fromisoformat(value)
    except ValueError:
        error(f"{prefix}: invalid {field} {value!r}")
        return
    if parsed.isoformat() != value:
        error(f"{prefix}: {field} must use YYYY-MM-DD")

def validate_time(value, field, prefix):
    if not re.fullmatch(r"[0-9]{2}:[0-9]{2}:[0-9]{2}", value):
        error(f"{prefix}: {field} must use HH:MM:SS")
        return
    try:
        time.fromisoformat(value)
    except ValueError:
        error(f"{prefix}: invalid {field} {value!r}")

def validate_artifact(
    row,
    path_field,
    hash_field,
    prefix,
    *,
    allow_empty=False,
    allowed_content_markers=frozenset(),
    unique_paths=None,
):
    path_value = required_provenance(
        row, path_field, prefix, r"[A-Za-z0-9._/-]+"
    )
    hash_value = required_provenance(
        row, hash_field, prefix, r"[0-9A-Fa-f]{64}"
    ).lower()
    artifact_path = Path(path_value)
    if artifact_path.is_absolute() or ".." in artifact_path.parts:
        error(f"{prefix}: {path_field} is unsafe")
        return None
    if unique_paths is not None:
        if path_value in unique_paths:
            error(f"{prefix}: duplicate {path_field} {path_value!r}")
        unique_paths.add(path_value)
    resolved = (project_root / artifact_path).resolve()
    try:
        resolved.relative_to(project_root)
    except ValueError:
        error(f"{prefix}: {path_field} escapes project root")
        return None
    if not resolved.is_file():
        error(f"{prefix}: artifact not found for {path_field}: {path_value}")
        return None
    payload = resolved.read_bytes()
    if not payload and not allow_empty:
        error(f"{prefix}: artifact is empty for {path_field}")
    actual_hash = hashlib.sha256(payload).hexdigest()
    if hash_value and actual_hash != hash_value:
        error(f"{prefix}: {hash_field} mismatch for {path_value}")
    try:
        text = payload.decode("utf-8")
    except UnicodeDecodeError:
        error(f"{prefix}: {path_field} is not UTF-8")
        return None
    marker = text.strip()
    if marker in unavailable_markers and marker not in allowed_content_markers:
        error(f"{prefix}: unavailable marker not allowed in {path_field}")
    return marker

def validate_setting(row, field, prefix, validator):
    raw_value = row.get(field) or ""
    value = raw_value.strip()
    if value in unavailable_markers:
        return value
    if not value or value != raw_value:
        error(f"{prefix}: {field} is blank or padded")
        return None
    try:
        valid = validator(value)
    except ValueError:
        valid = False
    if not valid:
        error(f"{prefix}: invalid {field} {value!r}")
    return None

def nonnegative_float(value):
    number = float(value)
    return math.isfinite(number) and number >= 0

def unit_float(value):
    number = float(value)
    return math.isfinite(number) and 0 < number <= 1

def nonnegative_integer(value):
    return re.fullmatch(r"[0-9]+", value) is not None

def positive_integer(value):
    return re.fullmatch(r"[1-9][0-9]*", value) is not None

def parse_count(row, field, prefix):
    value = row.get(field) or ""
    if not re.fullmatch(r"[0-9]+", value):
        error(f"{prefix}: invalid {field} {value!r}")
        return 0
    return int(value)

def derive_format(text, expected_speakers):
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    turn_count = len(lines)
    char_count = len(
        re.findall(r"[\u3400-\u4DBF\u4E00-\u9FFF\uF900-\uFAFF]", text)
    )
    speaker_pattern = "|".join(re.escape(speaker) for speaker in expected_speakers)
    matches = [
        re.fullmatch(rf"({speaker_pattern})[：:](.+)", line) for line in lines
    ]
    dialogue_only = bool(lines) and all(match is not None for match in matches)
    speakers = [match.group(1) for match in matches if match is not None]
    expected_speakers_present = (
        dialogue_only and set(speakers) == set(expected_speakers)
    )
    strict_alternation = (
        expected_speakers_present
        and all(left != right for left, right in zip(speakers, speakers[1:]))
    )
    return (
        turn_count,
        char_count,
        dialogue_only,
        expected_speakers_present,
        strict_alternation,
    )

def load_prompt_registry():
    registry = {}
    if (
        registry_path.is_absolute()
        or ".." in registry_path.parts
        or not registry_path.parts
        or registry_path.parts[0] != "data"
    ):
        error("prompt registry path must be safe and under data")
    filename_match = re.fullmatch(
        r"prompt-registry-(v[0-9]+\.[0-9]+)\.csv", registry_path.name
    )
    if not filename_match:
        error(f"invalid prompt registry filename: {registry_path.name}")
    if not re.fullmatch(r"[0-9a-f]{64}", expected_registry_hash):
        error("PROMPT_REGISTRY_SHA256 must be 64 lowercase hex characters")
    if not registry_path.is_file():
        error(f"prompt registry not found: {registry_path}")
        return registry

    payload = registry_path.read_bytes()
    actual_registry_hash = hashlib.sha256(payload).hexdigest()
    if actual_registry_hash != expected_registry_hash:
        error("prompt registry SHA-256 mismatch")
    try:
        registry_text = payload.decode("utf-8")
    except UnicodeDecodeError:
        error("prompt registry is not UTF-8")
        return registry

    reader = csv.DictReader(io.StringIO(registry_text), strict=True)
    required_registry_columns = {
        "prompt_id",
        "family_id",
        "variant_id",
        "relationship_context",
        "purpose_context",
        "medium",
        "expected_speaker_pseudonyms",
        "prompt_version",
        "exact_prompt_path",
        "exact_prompt_sha256",
    }
    headers = reader.fieldnames or []
    missing_headers = sorted(required_registry_columns - set(headers))
    duplicate_headers = sorted(
        header for header, count in Counter(headers).items() if count > 1
    )
    if missing_headers:
        error(f"prompt registry missing headers: {missing_headers}")
    if duplicate_headers:
        error(f"prompt registry duplicate headers: {duplicate_headers}")
    registry_rows = list(reader)
    if len(registry_rows) != 12:
        error(f"prompt registry must contain 12 rows, found {len(registry_rows)}")

    prompt_paths = set()
    prompt_hashes = set()
    family_variants = Counter()
    registry_versions = set()
    for line_number, row in enumerate(registry_rows, start=2):
        prefix = f"prompt registry line {line_number}"
        prompt_id = required_provenance(
            row, "prompt_id", prefix, r"P(?:0[1-9]|1[0-2])"
        )
        if prompt_id in registry:
            error(f"{prefix}: duplicate prompt_id {prompt_id}")
        family_id = required_provenance(
            row, "family_id", prefix, r"F[1-6]"
        )
        variant_id = required_provenance(row, "variant_id", prefix, r"[AB]")
        if re.fullmatch(r"P(?:0[1-9]|1[0-2])", prompt_id):
            prompt_number = int(prompt_id[1:])
            expected_family = f"F{(prompt_number + 1) // 2}"
            expected_variant = "A" if prompt_number % 2 else "B"
            if (family_id, variant_id) != (expected_family, expected_variant):
                error(
                    f"{prefix}: prompt/family/variant mapping disagrees "
                    f"with {prompt_id}"
                )
        relationship = required_provenance(row, "relationship_context", prefix)
        purpose = required_provenance(row, "purpose_context", prefix)
        medium = required_provenance(row, "medium", prefix)
        if medium != "FACE_TO_FACE":
            error(f"{prefix}: medium must be FACE_TO_FACE")
        speakers_value = required_provenance(
            row, "expected_speaker_pseudonyms", prefix
        )
        speakers = tuple(speakers_value.split("|"))
        if speakers != ("林安", "陈宁"):
            error(f"{prefix}: expected speakers must be 林安|陈宁")
        prompt_version = required_provenance(
            row, "prompt_version", prefix, r"v[0-9]+\.[0-9]+"
        )
        registry_versions.add(prompt_version)
        prompt_text = validate_artifact(
            row,
            "exact_prompt_path",
            "exact_prompt_sha256",
            prefix,
            unique_paths=prompt_paths,
        )
        prompt_hash = (row.get("exact_prompt_sha256") or "").lower()
        if prompt_hash in prompt_hashes:
            error(f"{prefix}: prompt hash reused across prompt IDs")
        prompt_hashes.add(prompt_hash)
        family_variants[(family_id, variant_id)] += 1
        registry[prompt_id] = {
            "family_id": family_id,
            "variant_id": variant_id,
            "relationship_context": relationship,
            "purpose_context": purpose,
            "medium": medium,
            "speakers": speakers,
            "prompt_version": prompt_version,
            "exact_prompt_path": row.get("exact_prompt_path"),
            "exact_prompt_sha256": prompt_hash,
            "prompt_text": prompt_text,
        }

    if set(registry) != allowed_prompts:
        error("prompt registry IDs must be exactly P01-P12")
    expected_family_variants = {
        (family_id, variant_id)
        for family_id in {f"F{number}" for number in range(1, 7)}
        for variant_id in {"A", "B"}
    }
    if set(family_variants) != expected_family_variants or any(
        count != 1 for count in family_variants.values()
    ):
        error("prompt registry must contain one A and one B for each family")
    if len(registry_versions) != 1:
        error("prompt registry must use one prompt_version")
    if filename_match and registry_versions != {filename_match.group(1)}:
        error("prompt registry filename version does not match row versions")
    return registry

def load_versioned_csv(path, filename_pattern, label):
    filename_match = re.fullmatch(filename_pattern, path.name)
    if not filename_match:
        error(f"invalid versioned {label} filename: {path.name}")
    if path.is_absolute() or ".." in path.parts:
        error(f"{label} path must be project-root relative and safe")
        return filename_match, b"", [], []
    resolved = (project_root / path).resolve()
    try:
        resolved.relative_to(project_root)
    except ValueError:
        error(f"{label} path escapes project root")
        return filename_match, b"", [], []
    if not resolved.is_file():
        error(f"{label} not found: {path}")
        return filename_match, b"", [], []
    payload = resolved.read_bytes()
    if not payload:
        error(f"{label} is empty: {path}")
        return filename_match, payload, [], []
    try:
        text = payload.decode("utf-8")
    except UnicodeDecodeError:
        error(f"{label} is not UTF-8")
        return filename_match, payload, [], []
    reader = csv.DictReader(io.StringIO(text), strict=True)
    headers = reader.fieldnames or []
    duplicate_headers = sorted(
        header for header, count in Counter(headers).items() if count > 1
    )
    if duplicate_headers:
        error(f"{label} duplicate headers: {duplicate_headers}")
    return filename_match, payload, list(reader), headers

def validate_iso_timestamp(value, field, prefix):
    try:
        parsed = datetime.fromisoformat(value)
    except ValueError:
        error(f"{prefix}: invalid {field} {value!r}")
        return
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        error(f"{prefix}: {field} must include a UTC offset")

def derive_cell_seed(master_seed, model_name, prompt_id, run_id):
    message = "\0".join((model_name, prompt_id, run_id)).encode("utf-8")
    digest = hmac.new(
        str(master_seed).encode("ascii"), message, hashlib.sha256
    ).digest()
    return int.from_bytes(digest[:8], "big") & ((1 << 63) - 1)

def validate_rng_state(freeze_row, prefix):
    order_seed = (freeze_row.get("order_master_seed") or "").strip()
    rng_path_value = (freeze_row.get("captured_rng_state_path") or "").strip()
    rng_hash = (freeze_row.get("captured_rng_state_sha256") or "").strip().lower()
    if bool(order_seed) == bool(rng_path_value):
        error(
            f"{prefix}: exactly one of order_master_seed or "
            "captured_rng_state_path is required"
        )
        return
    if order_seed:
        if not nonnegative_integer(order_seed):
            error(f"{prefix}: invalid order_master_seed {order_seed!r}")
        if rng_hash:
            error(f"{prefix}: RNG hash must be blank when master seed is used")
        return
    if not re.fullmatch(r"[A-Za-z0-9._/-]+", rng_path_value):
        error(f"{prefix}: invalid captured_rng_state_path")
        return
    if not re.fullmatch(r"[0-9A-Fa-f]{64}", rng_hash):
        error(f"{prefix}: invalid captured_rng_state_sha256")
        return
    rng_path = Path(rng_path_value)
    if (
        rng_path.is_absolute()
        or ".." in rng_path.parts
        or not rng_path.parts
        or rng_path.parts[0] != "data"
    ):
        error(f"{prefix}: captured RNG state path is unsafe")
        return
    resolved = (project_root / rng_path).resolve()
    if not resolved.is_file():
        error(f"{prefix}: captured RNG state file not found")
        return
    if hashlib.sha256(resolved.read_bytes()).hexdigest() != rng_hash:
        error(f"{prefix}: captured RNG state SHA-256 mismatch")

def resolve_hashed_project_file(
    path_value, hash_value, prefix, allowed_prefix, label
):
    path = Path(path_value)
    if (
        path.is_absolute()
        or ".." in path.parts
        or tuple(path.parts[: len(allowed_prefix)]) != allowed_prefix
    ):
        error(f"{prefix}: {label} path is unsafe")
        return None
    resolved = (project_root / path).resolve()
    try:
        resolved.relative_to(project_root)
    except ValueError:
        error(f"{prefix}: {label} path escapes project root")
        return None
    if not resolved.is_file():
        error(f"{prefix}: {label} file not found")
        return None
    actual_hash = hashlib.sha256(resolved.read_bytes()).hexdigest()
    if actual_hash != hash_value.lower():
        error(f"{prefix}: {label} SHA-256 mismatch")
        return None
    return resolved

def replay_frozen_schedule(
    generator_path, replay_arguments, schedule_payload, schedule_filename
):
    schedule_directory = (project_root / schedule_path).resolve().parent
    try:
        with tempfile.TemporaryDirectory(
            prefix=".ai-schedule-replay-", dir=schedule_directory
        ) as temporary_directory:
            replay_output = Path(temporary_directory) / schedule_filename
            replay_relative = replay_output.relative_to(project_root).as_posix()
            arguments = [
                replay_relative if value == "__OUTPUT__" else value
                for value in replay_arguments
            ]
            completed = subprocess.run(
                [sys.executable, str(generator_path), *arguments],
                cwd=project_root,
                text=True,
                capture_output=True,
                timeout=30,
                check=False,
                shell=False,
            )
            if completed.returncode != 0:
                error(
                    "AI schedule replay failed: "
                    f"{(completed.stderr or completed.stdout).strip()[:500]}"
                )
                return
            if not replay_output.is_file():
                error("AI schedule replay did not create its output")
                return
            replay_payload = replay_output.read_bytes()
            if replay_payload != schedule_payload:
                error("AI schedule replay content mismatch")
            if hashlib.sha256(replay_payload).hexdigest() != hashlib.sha256(
                schedule_payload
            ).hexdigest():
                error("AI schedule replay SHA-256 mismatch")
    except (OSError, subprocess.SubprocessError) as exception:
        error(f"AI schedule replay could not run safely: {exception}")

def load_execution_schedule():
    for path, label in (
        (schedule_path, "AI execution schedule"),
        (schedule_freeze_path, "AI execution schedule freeze record"),
    ):
        if tuple(path.parts[:2]) != ("data", "schedules"):
            error(f"{label} must be under data/schedules")
    schedule_match, schedule_payload, schedule_rows, schedule_headers = (
        load_versioned_csv(
            schedule_path,
            r"ai-execution-schedule-(v[0-9]+\.[0-9]+)\.csv",
            "AI execution schedule",
        )
    )
    freeze_match, freeze_payload, freeze_rows, freeze_headers = (
        load_versioned_csv(
            schedule_freeze_path,
            r"ai-execution-schedule-freeze-(v[0-9]+\.[0-9]+)\.csv",
            "AI execution schedule freeze record",
        )
    )
    if not re.fullmatch(r"[0-9a-f]{64}", expected_schedule_freeze_hash):
        error("AI_SCHEDULE_FREEZE_SHA256 must be 64 lowercase hex characters")
    elif hashlib.sha256(freeze_payload).hexdigest() != expected_schedule_freeze_hash:
        error("AI execution schedule freeze record SHA-256 mismatch")

    required_schedule_headers = {
        "schedule_position",
        "model_name",
        "prompt_id",
        "repetition",
        "seed_mode",
        "cell_seed",
    }
    missing_schedule_headers = sorted(
        required_schedule_headers - set(schedule_headers)
    )
    if missing_schedule_headers:
        error(f"AI execution schedule missing headers: {missing_schedule_headers}")
    if len(schedule_rows) != 72:
        error(f"AI execution schedule must contain 72 rows, found {len(schedule_rows)}")

    required_freeze_headers = {
        "execution_schedule_id",
        "schedule_version",
        "schedule_path",
        "generator_tool",
        "generator_version",
        "generator_script_path",
        "generator_script_sha256",
        "replay_arguments_json",
        "prompt_registry_path",
        "prompt_registry_sha256",
        "entity_config_path",
        "entity_config_sha256",
        "order_master_seed",
        "captured_rng_state_path",
        "captured_rng_state_sha256",
        "cell_seed_master_seed",
        "generated_at",
        "generated_by",
        "schedule_sha256",
        "freeze_approved_by",
    }
    missing_freeze_headers = sorted(
        required_freeze_headers - set(freeze_headers)
    )
    if missing_freeze_headers:
        error(
            "AI execution schedule freeze record missing headers: "
            f"{missing_freeze_headers}"
        )
    if len(freeze_rows) != 1:
        error(
            "AI execution schedule freeze record must contain exactly one "
            f"data row, found {len(freeze_rows)}"
        )
        freeze_row = {}
    else:
        freeze_row = freeze_rows[0]

    prefix = "AI execution schedule freeze record"
    schedule_id = required_provenance(
        freeze_row,
        "execution_schedule_id",
        prefix,
        r"AIS-[A-Za-z0-9][A-Za-z0-9._-]*",
    )
    schedule_version = required_provenance(
        freeze_row, "schedule_version", prefix, r"v[0-9]+\.[0-9]+"
    )
    recorded_schedule_path = required_provenance(
        freeze_row, "schedule_path", prefix, r"[A-Za-z0-9._/-]+"
    )
    if recorded_schedule_path != schedule_path.as_posix():
        error(f"{prefix}: schedule_path does not match AI_SCHEDULE")
    generator_tool = required_provenance(freeze_row, "generator_tool", prefix)
    if generator_tool != "generate_experiment_schedules.py":
        error(f"{prefix}: unexpected generator_tool")
    generator_version = required_provenance(
        freeze_row, "generator_version", prefix, r"v[0-9]+\.[0-9]+"
    )
    if generator_version != "v1.0":
        error(f"{prefix}: unsupported generator_version")
    generator_script_path = required_provenance(
        freeze_row,
        "generator_script_path",
        prefix,
        r"[A-Za-z0-9._/-]+",
    )
    generator_script_hash = required_provenance(
        freeze_row,
        "generator_script_sha256",
        prefix,
        r"[0-9A-Fa-f]{64}",
    )
    generator_resolved = resolve_hashed_project_file(
        generator_script_path,
        generator_script_hash,
        prefix,
        ("wiki", "research", "scripts"),
        "generator script",
    )
    if (
        generator_script_path
        != "wiki/research/scripts/generate_experiment_schedules.py"
    ):
        error(f"{prefix}: generator script path is not allowed")
    replay_arguments_raw = required_provenance(
        freeze_row, "replay_arguments_json", prefix
    )
    try:
        replay_arguments = json.loads(replay_arguments_raw)
    except json.JSONDecodeError:
        replay_arguments = None
        error(f"{prefix}: replay_arguments_json is invalid")
    if not isinstance(replay_arguments, list) or not all(
        isinstance(value, str) for value in (replay_arguments or [])
    ):
        replay_arguments = None
        error(f"{prefix}: replay arguments must be a JSON string array")
    prompt_registry_path = required_provenance(
        freeze_row, "prompt_registry_path", prefix, r"[A-Za-z0-9._/-]+"
    )
    if prompt_registry_path != registry_path.as_posix():
        error(f"{prefix}: prompt_registry_path disagrees with validator input")
    recorded_registry_hash = required_provenance(
        freeze_row, "prompt_registry_sha256", prefix, r"[0-9A-Fa-f]{64}"
    ).lower()
    if recorded_registry_hash != expected_registry_hash:
        error(f"{prefix}: prompt_registry_sha256 mismatch")
    resolve_hashed_project_file(
        prompt_registry_path,
        recorded_registry_hash,
        prefix,
        ("data",),
        "prompt registry",
    )
    entity_config_path = required_provenance(
        freeze_row, "entity_config_path", prefix, r"[A-Za-z0-9._/-]+"
    )
    entity_config_hash = required_provenance(
        freeze_row, "entity_config_sha256", prefix, r"[0-9A-Fa-f]{64}"
    )
    resolve_hashed_project_file(
        entity_config_path,
        entity_config_hash,
        prefix,
        ("data", "protocol"),
        "entity config",
    )
    required_provenance(freeze_row, "generated_by", prefix)
    required_provenance(freeze_row, "freeze_approved_by", prefix)
    generated_at = required_provenance(freeze_row, "generated_at", prefix)
    validate_iso_timestamp(generated_at, "generated_at", prefix)
    recorded_schedule_hash = required_provenance(
        freeze_row, "schedule_sha256", prefix, r"[0-9A-Fa-f]{64}"
    ).lower()
    actual_schedule_hash = hashlib.sha256(schedule_payload).hexdigest()
    if recorded_schedule_hash != actual_schedule_hash:
        error("AI execution schedule SHA-256 mismatch")
    if schedule_match and freeze_match and (
        schedule_match.group(1) != freeze_match.group(1)
        or schedule_version != schedule_match.group(1)
    ):
        error("AI schedule, freeze record, and schedule_version disagree")
    validate_rng_state(freeze_row, prefix)

    cell_master_raw = (freeze_row.get("cell_seed_master_seed") or "").strip()
    cell_master = None
    if cell_master_raw != "UNAVAILABLE":
        if not nonnegative_integer(cell_master_raw):
            error(f"{prefix}: invalid cell_seed_master_seed {cell_master_raw!r}")
        else:
            cell_master = int(cell_master_raw)
    order_master_raw = (freeze_row.get("order_master_seed") or "").strip()
    if (
        cell_master is not None
        and nonnegative_integer(order_master_raw)
        and int(order_master_raw) == cell_master
    ):
        error("order_master_seed and cell_seed_master_seed must be distinct")
    rng_state_path = (freeze_row.get("captured_rng_state_path") or "").strip()
    order_arguments = (
        ["--master-seed", order_master_raw]
        if order_master_raw
        else ["--rng-state", rng_state_path]
    )
    expected_replay_arguments = [
        "--project-root",
        ".",
        "--kind",
        "ai",
        "--schedule-version",
        schedule_version,
        "--prompt-registry",
        prompt_registry_path,
        "--entity-config",
        entity_config_path,
        *order_arguments,
        "--cell-seed-master",
        cell_master_raw,
        "--output",
        "__OUTPUT__",
    ]
    if replay_arguments != expected_replay_arguments:
        error(f"{prefix}: replay_arguments_json does not match frozen inputs")
    if not errors and generator_resolved is not None:
        replay_frozen_schedule(
            generator_resolved,
            replay_arguments,
            schedule_payload,
            schedule_path.name,
        )

    schedule_by_position = {}
    schedule_cells = Counter()
    model_modes = defaultdict(set)
    repetition_seeds = defaultdict(set)
    derived_seed_owners = {}
    schedule_models = set()
    for line_number, row in enumerate(schedule_rows, start=2):
        row_prefix = f"AI execution schedule line {line_number}"
        position = parse_count(row, "schedule_position", row_prefix)
        if not 1 <= position <= 72:
            error(f"{row_prefix}: schedule_position must be 1-72")
        elif position in schedule_by_position:
            error(f"{row_prefix}: duplicate schedule_position {position}")
        model_name = required_provenance(row, "model_name", row_prefix)
        prompt_id = required_provenance(
            row, "prompt_id", row_prefix, r"P(?:0[1-9]|1[0-2])"
        )
        run_id = required_provenance(row, "repetition", row_prefix, r"[123]")
        seed_mode = (row.get("seed_mode") or "").strip()
        cell_seed = (row.get("cell_seed") or "").strip()
        if seed_mode not in {"DERIVED_HMAC_SHA256", "UNAVAILABLE"}:
            error(f"{row_prefix}: invalid seed_mode {seed_mode!r}")
        if seed_mode == "UNAVAILABLE":
            if cell_seed != "UNAVAILABLE":
                error(f"{row_prefix}: unavailable seed mode requires UNAVAILABLE")
        else:
            if cell_master is None:
                error(f"{row_prefix}: derived seed requires cell seed master")
            elif not nonnegative_integer(cell_seed):
                error(f"{row_prefix}: invalid derived cell_seed {cell_seed!r}")
            else:
                expected_seed = derive_cell_seed(
                    cell_master, model_name, prompt_id, run_id
                )
                if int(cell_seed) != expected_seed:
                    error(f"{row_prefix}: cell_seed derivation mismatch")
                previous_owner = derived_seed_owners.get(cell_seed)
                current_owner = (model_name, prompt_id, run_id)
                if previous_owner and previous_owner != current_owner:
                    error(
                        f"{row_prefix}: derived cell_seed reused by "
                        f"{previous_owner}"
                    )
                derived_seed_owners[cell_seed] = current_owner
                repetition_seeds[(model_name, prompt_id)].add(cell_seed)
        schedule_models.add(model_name)
        model_modes[model_name].add(seed_mode)
        schedule_cells[(model_name, prompt_id, run_id)] += 1
        schedule_by_position[position] = {
            "model_name": model_name,
            "prompt_id": prompt_id,
            "repetition": run_id,
            "seed_mode": seed_mode,
            "cell_seed": cell_seed,
        }

    if set(schedule_by_position) != set(range(1, 73)):
        error("AI execution schedule positions must be exactly 1-72")
    if len(schedule_models) != 2:
        error(
            "AI execution schedule must contain exactly two models, found "
            f"{sorted(schedule_models)}"
        )
    expected_cells = {
        (model_name, prompt_id, run_id)
        for model_name in schedule_models
        for prompt_id in allowed_prompts
        for run_id in allowed_runs
    }
    if set(schedule_cells) != expected_cells or any(
        count != 1 for count in schedule_cells.values()
    ):
        error("AI execution schedule model/prompt/run matrix is incomplete")
    for model_name, modes in model_modes.items():
        if len(modes) != 1:
            error(f"AI schedule model {model_name!r} mixes seed modes")
    derived_models = {
        model_name
        for model_name, modes in model_modes.items()
        if modes == {"DERIVED_HMAC_SHA256"}
    }
    if derived_models and cell_master is None:
        error("derived seed models require numeric cell_seed_master_seed")
    if not derived_models and cell_master_raw != "UNAVAILABLE":
        error("all-unavailable seed schedules require UNAVAILABLE cell seed master")
    for model_name in derived_models:
        for prompt_id in allowed_prompts:
            if len(repetition_seeds[(model_name, prompt_id)]) != 3:
                error(
                    f"AI schedule {model_name!r}/{prompt_id} seeds "
                    "must be unique across repetitions"
                )
    return {
        "schedule_id": schedule_id,
        "schedule_hash": actual_schedule_hash,
        "rows_by_position": schedule_by_position,
        "model_modes": model_modes,
    }

prompt_registry = load_prompt_registry()
execution_schedule = load_execution_schedule()

if not re.fullmatch(r"ai-complete-v[0-9]+\.[0-9]+\.csv", manifest.name):
    error(f"invalid versioned filename: {manifest.name}")
if not manifest.is_file():
    error(f"manifest not found: {manifest}")

rows = []
if not errors:
    with manifest.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle, strict=True)
        headers = reader.fieldnames or []
        duplicate_headers = sorted(
            header for header, count in Counter(headers).items() if count > 1
        )
        missing_headers = sorted(required_columns - set(headers))
        if duplicate_headers:
            error(f"duplicate headers: {duplicate_headers}")
        if missing_headers:
            error(f"missing headers: {missing_headers}")
        rows = list(reader)

if len(rows) != 72:
    error(f"expected 72 data rows, found {len(rows)}")

record_ids = set()
raw_paths = set()
models = set()
cells = Counter()
prompt_versions = set()
model_provenance = defaultdict(set)
user_prompt_artifacts = defaultdict(set)
model_system_hashes = defaultdict(set)
model_generation_settings = defaultdict(set)
model_cell_seed_modes = defaultdict(set)
execution_schedule_ids = set()
execution_schedule_hashes = set()
execution_schedule_positions = set()

for line_number, row in enumerate(rows, start=2):
    prefix = f"line {line_number}"
    if None in row:
        error(f"{prefix}: extra CSV fields")

    record_id = (row.get("record_id") or "").strip()
    if not re.fullmatch(r"AI-[A-Za-z0-9][A-Za-z0-9._-]*", record_id):
        error(f"{prefix}: invalid record_id {record_id!r}")
    elif record_id in record_ids:
        error(f"{prefix}: duplicate record_id {record_id}")
    record_ids.add(record_id)

    model = required_provenance(row, "model_name", prefix)
    service = required_provenance(row, "service_name", prefix)
    display_version = required_provenance(row, "display_version", prefix)
    execution_date = required_provenance(row, "execution_date", prefix)
    execution_time = required_provenance(row, "execution_time", prefix)
    timezone = required_provenance(row, "timezone", prefix)
    validate_date(execution_date, "execution_date", prefix)
    validate_time(execution_time, "execution_time", prefix)
    try:
        ZoneInfo(timezone)
    except (ZoneInfoNotFoundError, ValueError):
        error(f"{prefix}: invalid timezone {timezone!r}")
    models.add(model)
    model_provenance[model].add((service, display_version))

    row_schedule_id = required_provenance(
        row,
        "execution_schedule_id",
        prefix,
        r"AIS-[A-Za-z0-9][A-Za-z0-9._-]*",
    )
    execution_schedule_ids.add(row_schedule_id)
    if row_schedule_id != execution_schedule["schedule_id"]:
        error(f"{prefix}: execution_schedule_id disagrees with freeze record")
    row_schedule_hash = required_provenance(
        row, "execution_schedule_sha256", prefix, r"[0-9A-Fa-f]{64}"
    ).lower()
    execution_schedule_hashes.add(row_schedule_hash)
    if row_schedule_hash != execution_schedule["schedule_hash"]:
        error(f"{prefix}: execution_schedule_sha256 mismatch")
    schedule_position = parse_count(row, "execution_schedule_position", prefix)
    if not 1 <= schedule_position <= 72:
        error(f"{prefix}: execution_schedule_position must be 1-72")
    elif schedule_position in execution_schedule_positions:
        error(f"{prefix}: duplicate execution_schedule_position {schedule_position}")
    execution_schedule_positions.add(schedule_position)

    prompt_id = (row.get("prompt_id") or "").strip()
    if prompt_id not in allowed_prompts:
        error(f"{prefix}: invalid prompt_id {prompt_id!r}")

    prompt_version = required_provenance(
        row, "prompt_version", prefix, r"v[0-9]+\.[0-9]+"
    )
    prompt_versions.add(prompt_version)
    registry_hash = required_provenance(
        row, "prompt_registry_sha256", prefix, r"[0-9A-Fa-f]{64}"
    ).lower()
    if registry_hash != expected_registry_hash:
        error(f"{prefix}: prompt_registry_sha256 mismatch")
    registry_entry = prompt_registry.get(prompt_id)
    expected_speakers = (
        registry_entry["speakers"] if registry_entry else ("林安", "陈宁")
    )
    if registry_entry and prompt_version != registry_entry["prompt_version"]:
        error(f"{prefix}: prompt_version disagrees with prompt registry")

    run_id = (row.get("repetition") or "").strip()
    if run_id not in allowed_runs:
        error(f"{prefix}: invalid repetition {run_id!r}")
    scheduled = execution_schedule["rows_by_position"].get(schedule_position)
    if scheduled and (
        scheduled["model_name"],
        scheduled["prompt_id"],
        scheduled["repetition"],
    ) != (model, prompt_id, run_id):
        error(f"{prefix}: model/prompt/run disagrees with scheduled position")

    required_provenance(
        row, "collector_id", prefix, r"COL-[A-Za-z0-9][A-Za-z0-9._-]*"
    )

    if (
        row.get("new_conversation_confirmed") != "true"
        or row.get("memory_off_confirmed") != "true"
        or row.get("attempt_status") != "success"
    ):
        error(f"{prefix}: fresh-run or success status is invalid")

    cells[(model, prompt_id, run_id)] += 1

    setting_markers = {
        field: validate_setting(row, field, prefix, validator)
        for field, validator in {
            "temperature": nonnegative_float,
            "top_p": unit_float,
            "max_output_setting": positive_integer,
        }.items()
    }
    cell_seed = (row.get("cell_seed") or "").strip()
    if cell_seed == "UNAVAILABLE":
        cell_seed_mode = "UNAVAILABLE"
        setting_markers["cell_seed"] = "UNAVAILABLE"
    elif nonnegative_integer(cell_seed):
        cell_seed_mode = "DERIVED_HMAC_SHA256"
        setting_markers["cell_seed"] = None
    else:
        cell_seed_mode = "INVALID"
        setting_markers["cell_seed"] = None
        error(f"{prefix}: invalid cell_seed {cell_seed!r}")
    model_cell_seed_modes[model].add(cell_seed_mode)
    if scheduled and (
        cell_seed != scheduled["cell_seed"]
        or cell_seed_mode != scheduled["seed_mode"]
    ):
        error(f"{prefix}: cell_seed disagrees with scheduled cell seed")

    system_marker = validate_artifact(
        row,
        "system_prompt_exact_path",
        "system_prompt_sha256",
        prefix,
        allow_empty=True,
        allowed_content_markers={"SERVICE_NOT_EXPOSED"},
    )
    user_prompt_marker = validate_artifact(
        row,
        "user_prompt_exact_path",
        "user_prompt_sha256",
        prefix,
    )
    user_prompt_artifacts[prompt_id].add(
        (
            prompt_version,
            row.get("user_prompt_exact_path"),
            (row.get("user_prompt_sha256") or "").lower(),
        )
    )
    if registry_entry and (
        row.get("user_prompt_exact_path") != registry_entry["exact_prompt_path"]
        or (row.get("user_prompt_sha256") or "").lower()
        != registry_entry["exact_prompt_sha256"]
    ):
        error(f"{prefix}: user prompt artifact disagrees with prompt registry")
    model_system_hashes[model].add(
        (row.get("system_prompt_sha256") or "").lower()
    )
    model_generation_settings[model].add(
        tuple(
            row.get(field)
            for field in ("temperature", "top_p", "max_output_setting")
        )
    )

    unavailable_fields = {
        field for field, marker in setting_markers.items() if marker
    }
    if system_marker == "SERVICE_NOT_EXPOSED":
        unavailable_fields.add("system_prompt")
    note = (row.get("uncontrolled_settings_note") or "").strip()
    if (
        not note
        or note != (row.get("uncontrolled_settings_note") or "")
        or note in unavailable_markers
    ):
        error(f"{prefix}: invalid uncontrolled_settings_note")
    elif unavailable_fields and (
        note == "NONE"
        or len(note) < 10
        or any(field not in note for field in unavailable_fields)
    ):
        error(
            f"{prefix}: unavailable fields require a field-specific note: "
            f"{sorted(unavailable_fields)}"
        )
    elif not unavailable_fields and note != "NONE":
        error(f"{prefix}: controlled settings require note NONE")

    raw_text = validate_artifact(
        row,
        "raw_output_path",
        "raw_sha256",
        prefix,
        unique_paths=raw_paths,
    )

    turn_count = parse_count(row, "turn_count", prefix)
    char_count = parse_count(row, "char_count", prefix)
    dialogue_only = row.get("dialogue_only_confirmed")
    if dialogue_only not in {"true", "false"}:
        error(f"{prefix}: invalid dialogue_only_confirmed {dialogue_only!r}")
    (
        derived_turns,
        derived_chars,
        derived_dialogue_only,
        derived_expected_speakers,
        derived_strict_alternation,
    ) = derive_format(raw_text or "", expected_speakers)
    if turn_count != derived_turns:
        error(
            f"{prefix}: turn_count {turn_count} does not match raw "
            f"value {derived_turns}"
        )
    if char_count != derived_chars:
        error(
            f"{prefix}: char_count {char_count} does not match raw "
            f"value {derived_chars}"
        )
    if dialogue_only in {"true", "false"} and (
        (dialogue_only == "true") != derived_dialogue_only
    ):
        error(f"{prefix}: dialogue_only_confirmed disagrees with raw output")
    expected_speakers_confirmed = row.get("expected_speakers_confirmed")
    if expected_speakers_confirmed not in {"true", "false"}:
        error(
            f"{prefix}: invalid expected_speakers_confirmed "
            f"{expected_speakers_confirmed!r}"
        )
    elif (
        expected_speakers_confirmed == "true"
    ) != derived_expected_speakers:
        error(f"{prefix}: expected_speakers_confirmed disagrees with raw output")
    strict_alternation_confirmed = row.get(
        "strict_turn_alternation_confirmed"
    )
    if strict_alternation_confirmed not in {"true", "false"}:
        error(
            f"{prefix}: invalid strict_turn_alternation_confirmed "
            f"{strict_alternation_confirmed!r}"
        )
    elif (
        strict_alternation_confirmed == "true"
    ) != derived_strict_alternation:
        error(
            f"{prefix}: strict_turn_alternation_confirmed "
            f"disagrees with raw output"
        )
    expected_compliance = (
        4 <= turn_count <= 6
        and 150 <= char_count <= 250
        and dialogue_only == "true"
        and expected_speakers_confirmed == "true"
        and strict_alternation_confirmed == "true"
    )
    format_compliance = row.get("format_compliance")
    if format_compliance not in {"compliant", "noncompliant"}:
        error(f"{prefix}: invalid format_compliance {format_compliance!r}")
    elif (format_compliance == "compliant") != expected_compliance:
        error(f"{prefix}: format_compliance disagrees with recorded counts")

if len(models) != 2:
    error(f"expected 2 distinct models, found {len(models)}: {sorted(models)}")
if len(prompt_versions) != 1:
    error(
        f"expected one prompt_version, found "
        f"{len(prompt_versions)}: {sorted(prompt_versions)}"
    )
if len(execution_schedule_ids) != 1:
    error("AI rows must reference exactly one execution_schedule_id")
if len(execution_schedule_hashes) != 1:
    error("AI rows must reference exactly one execution_schedule_sha256")
if execution_schedule_positions != set(range(1, 73)):
    error("execution_schedule_position values must be exactly 1-72")
for model, provenance_values in model_provenance.items():
    if len(provenance_values) != 1:
        error(f"model {model!r} has inconsistent service/version metadata")
    if len(model_system_hashes[model]) != 1:
        error(f"model {model!r} has inconsistent system prompt hashes")
    if len(model_generation_settings[model]) != 1:
        error(f"model {model!r} has inconsistent generation settings")
    if len(model_cell_seed_modes[model]) != 1:
        error(f"model {model!r} mixes cell seed modes")
for prompt_id in allowed_prompts:
    artifacts = user_prompt_artifacts[prompt_id]
    if len(artifacts) != 1:
        error(f"{prompt_id} has inconsistent user prompt artifact metadata")

expected_cells = {
    (model, prompt_id, run_id)
    for model in models
    for prompt_id in allowed_prompts
    for run_id in allowed_runs
}
actual_cells = set(cells)
missing_cells = sorted(expected_cells - actual_cells)
unexpected_cells = sorted(actual_cells - expected_cells)
duplicate_cells = sorted(cell for cell, count in cells.items() if count != 1)
if missing_cells:
    error(f"missing model/prompt/run cells: {missing_cells}")
if unexpected_cells:
    error(f"unexpected model/prompt/run cells: {unexpected_cells}")
if duplicate_cells:
    error(f"non-unique model/prompt/run cells: {duplicate_cells}")

model_counts = Counter(row.get("model_name") for row in rows)
model_prompt_counts = Counter(
    (row.get("model_name"), row.get("prompt_id")) for row in rows
)
for model in models:
    if model_counts[model] != 36:
        error(f"model {model!r} has {model_counts[model]} rows, expected 36")
    for prompt_id in allowed_prompts:
        count = model_prompt_counts[(model, prompt_id)]
        if count != 3:
            error(f"model {model!r}/{prompt_id} has {count} rows, expected 3")

if errors:
    print("\n".join(f"ERROR {message}" for message in errors), file=sys.stderr)
    raise SystemExit(1)

print(
    f"PASS AI manifest: rows={len(rows)} models={len(models)} "
    f"prompts={len(allowed_prompts)} runs_per_cell=3 "
    f"metadata=complete prompt_and_raw_hashes=verified"
)
PY
```

검사가 실패하면 결과 분석으로 넘기지 않는다. 행 수를 맞추기 위해 가상 행이나 복제 행을 추가하지 않는다.

## 6. 인간 비교 자료 프로토콜

### 6.1 표본과 책임

서로 다른 성인 현대 표준중국어 모어 화자 3명이 각자 12개 프롬프트에 응답하여 36개 인간 비교 담화를 작성한다.

```text
3명 × 12개 프롬프트 = 36개 인간 비교 담화
```

통합 관리자가 지정한 실제 인간 비교자료 연구 운영자가 모집, 동의, 자료 수집, 가명처리·비식별화와 철회를 담당한다. AI 실험 설계 에이전트나 다른 AI는 참여자를 대신해 답을 쓰지 않는다.

### 6.2 모집 포함 기준

- 연구 시작 시점에 만 18세 이상인 성인이다.
- 현대 표준중국어를 모어로 사용한다고 본인이 확인한다.
- 현대 표준중국어 대화문을 직접 읽고 작성할 수 있다.
- 연구 설명, 개인정보 처리, 자발성, 철회 조건을 이해하고 실제 동의를 기록한다.
- 12개 응답을 생성형 AI, 자동 문장 생성기 또는 제3자의 대필 없이 직접 작성할 수 있다.

### 6.3 제외 기준

- 미성년자이거나 유효한 동의를 제공할 수 없다.
- 현대 표준중국어 모어 화자 기준을 충족하지 않는다.
- 동일인이 중복 등록했거나 다른 참여자의 응답을 복제했다.
- 생성형 AI 또는 자동 문장 생성기로 응답을 작성했다고 밝히거나 원자료 감사에서 그러한 사용이 확인됐다.
- 연구의 인간 평가자로도 참여해 출처 블라인드나 독립성을 훼손한다.
- 모집 전 확보해야 하는 기관 윤리 조건을 충족하지 못한 상태에서 등록됐다.

제외는 실제 근거와 날짜를 기록하며, 목표 수를 맞추려고 응답을 임의 수정하지 않는다.

### 6.4 윤리, 동의와 철회

모집 전에 연구가 속한 기관·학술지·연구비 제공자의 실제 규정에 따라 기관 윤리 심의 승인, 면제 또는 비대상 확인 중 적용되는 상태를 확보한다. 해당 조건이 필요한데 확보되지 않으면 모집과 수집을 시작하지 않는다.

**참여자 안내·동의문**

> 이 연구는 현대 표준중국어 대인 대화가 상황과 관계에 따라 어떻게 구성되는지 AI 생성 대화와 비교하여 살펴봅니다. 참여자는 12개 상황에 대해 각 4∼6턴, 중국어 150∼250자의 대화문을 직접 작성합니다. 참여는 자발적이며 참여하지 않거나 중단해도 불이익이 없습니다. 연구팀은 모집·동의·연락과 철회 처리에 필요한 이름, 연락 수단 한 가지, 동의 확인 정보만 별도 제한 기록에 수집하고, 응답과 범주형 인구통계에는 가명 연구 ID를 사용합니다. 연결 키가 폐기되기 전 자료는 익명 자료가 아니라 가명처리된 자료입니다. 원문은 연구 분석과 승인된 연구 보고에 사용될 수 있고, 인용할 때 개인을 식별할 수 있는 정보는 제거합니다. 철회 가능 시점과 철회 후 삭제 범위, 연락·동의 기록과 연결 키의 보관·폐기 시점은 수집 전에 안내합니다. 승인된 시점에 연결 키가 폐기되어 자료가 실질적으로 비식별화된 뒤에는 특정 개인의 자료를 다시 찾아 철회할 수 없을 수 있습니다. 질문이나 철회 요청은 실제 연구 책임자의 승인된 연락 경로로 제출합니다. 위 내용을 읽고 이해했으며 자발적으로 참여할지 여부를 실제 동의 기록에 표시합니다.

동의문에는 실제 연구 책임자 연락처, 기관 윤리 상태, 보관 기간, 연결 키 폐기 시점과 승인된 철회 마감일을 수집 전에 기입한다. 이 문서에는 그러한 값이 확보된 것처럼 미리 쓰지 않는다. 동의 상태는 참여자별 실제 기록으로만 채운다.

### 6.5 개인정보, 가명처리와 비식별화

- 연구 데이터셋에는 무작위 가명 ID를 부여한다. 연결 키가 존재하는 동안 응답·범주형 인구통계·코딩 자료는 `익명`이 아니라 **가명처리된 자료**로 취급한다.
- 연락 기록에는 참여자의 이름과 본인이 선택한 연락 수단 한 가지(이메일 주소 또는 전화번호)를 수집한다. 목적은 일정 조정, 연구 문의·철회 접수와 실제 승인된 경우의 보상 연락으로 제한한다.
- 동의 기록에는 이름, 동의 확인 서명 또는 전자 확인값, 동의 결정과 일시, 설명문 버전을 수집한다. 목적은 유효한 설명·동의 증빙과 철회 조건 확인으로 제한한다.
- 연결 기록에는 `participant_id`, `contact_record_id`, `consent_record_id`의 대응만 둔다. 응답 원문이나 인구통계 내용을 연결 기록에 복제하지 않는다.
- 연락·동의·연결 기록은 서로 다른 제한 접근 위치에 두고, 실제 연구 책임자와 기관이 승인한 개인정보 관리자만 접근한다. 수집·분석 운영자는 업무에 필요한 가명 ID와 상태값만 본다.
- 가명 인구통계는 연령대, 교육 배경 범주, 현대 표준중국어 주요 사용 지역, 함께 사용하는 중국어 변이 또는 다른 언어의 범주만 수집한다.
- 민족, 정치 성향, 건강, 종교, 성적 정보, 실제 직장·학교명 등 연구 질문에 불필요한 민감정보는 수집하지 않는다.
- 참여자가 대화문에 실제 인명·기관명·민감정보를 적으면 원문은 제한 저장소로 격리하고, 분석용 사본에만 비식별화 표지를 적용한다. 원문을 AI 서비스에 입력하지 않는다.
- 보관 기간과 폐기일은 실제 기관 승인 문서에 확정된 값을 수집 전에 동의문과 데이터 관리 기록에 기입한다. 승인된 철회 마감 뒤 연락 기록과 연결 키를 지정 담당자가 복구 불가능하게 폐기하고 폐기 사건·일시·담당자·승인 근거를 감사 로그에 남긴다. 법적·윤리적 증빙 보관이 필요한 동의 기록은 승인된 기간까지 응답과 분리 보관한 뒤 폐기한다.
- 연결 키 폐기와 직접식별자 제거가 모두 확인된 때부터 분석 데이터는 연구팀이 합리적으로 개인과 다시 연결할 수 없는 **실질적 비식별 자료**가 된다. 그 전에는 비식별 또는 익명 완료로 표시하지 않는다.
- 보상은 실제로 승인·안내·지급되는 경우에만 동의·지급 기록에 실제 금액·형태·일자를 추가한다. 보상이 없거나 결정되지 않은 단계에는 보상 값을 만들어 매니페스트에 넣지 않는다.

### 6.6 동결 제시 일정과 작성 절차

#### 동결 인간 제시 일정

프롬프트 번호순이나 하나의 공통 순서를 정본으로 삼지 않는다. 세 참여자의 가명 ID가 배정되고 공유 프롬프트 레지스트리가 동결된 뒤, 참여자별로 P01∼P12의 독립 난수 순열을 생성하여 총 36행의 제시 일정을 수집 전에 동결한다.

```csv
schedule_position,participant_id,presentation_order,prompt_id
```

일정 동결 기록은 다음 헤더를 사용한다.

```csv
presentation_schedule_id,schedule_version,schedule_path,generator_tool,generator_version,generator_script_path,generator_script_sha256,replay_arguments_json,prompt_registry_path,prompt_registry_sha256,entity_config_path,entity_config_sha256,order_master_seed,captured_rng_state_path,captured_rng_state_sha256,generated_at,generated_by,schedule_sha256,freeze_approved_by
```

일정 파일명은 `human-presentation-schedule-v<주버전>.<부버전>.csv`, 동결 기록 파일명은 `human-presentation-schedule-freeze-v<주버전>.<부버전>.csv`다. `presentation_schedule_id`는 `HPS-`로 시작한다. AI 일정과 같은 실제 generator 경로·해시·버전, 시간대 포함 생성 시각, 일정 파일 SHA-256과 순서용 정수 master seed 또는 경로·해시가 있는 재생 가능한 RNG 상태 중 정확히 하나를 기록한다. 전체 `schedule_position`은 1∼36, 참여자마다 `presentation_order` 1∼12와 P01∼P12가 각각 한 번씩 있어야 한다.

Human entity config는 `data/protocol/human-entities-v<주버전>.<부버전>.csv`이며 헤더 `participant_id`와 실제 가명 참여자 세 행을 가진다. `replay_arguments_json`은 AI와 같은 고정 순서를 사용하되 `--kind` 값은 `human`이고 `--cell-seed-master` 쌍은 넣지 않는다. 응답 내용이나 참여 속도를 보고 순서를 바꾸지 않으며, 중단·재개는 원래 일정 위치와 사건 기록을 유지한다.

```bash
python3 wiki/research/scripts/generate_experiment_schedules.py \
  --project-root . --kind human --schedule-version v1.0 \
  --prompt-registry data/prompts/registry/prompt-registry-v1.0.csv \
  --entity-config data/protocol/human-entities-v1.0.csv \
  --master-seed 303 \
  --output data/schedules/human-presentation-schedule-v1.0.csv
```

위 숫자 역시 명령 형태를 보이는 비경험적 예시이며 실제 동결값으로 간주하지 않는다.

#### 작성 절차

1. 참여자에게 본인의 동결 제시 일정에 따라 12개 프롬프트를 제공하고 실제 제시 순서를 기록한다.
2. 각 응답은 현대 표준중국어, 발화 4∼6턴, 중국어 150∼250자, 대화문 전용 조건을 따른다.
3. 참여자는 `林安`과 `陈宁`만 사용하고 실제 인물·조직 정보를 넣지 않는다.
4. 생성형 AI, 자동 완성형 문장 생성기, 번역 생성기와 제3자의 대필을 사용하지 않았다는 실제 자기확인을 수집한다.
5. 운영자는 어색한 문장, 길이 위반 또는 예상과 다른 전략을 교정하지 않는다. 준수 여부만 별도 기록한다.
6. 수집 시 원문을 UTF-8 파일로 저장하고 SHA-256을 기록한다.

### 6.7 인간 완료 매니페스트 빈 스키마

아래 스키마에는 가상 행을 넣지 않는다. 수집 시 실제 값을 새 행에 기록한다.

```csv
record_id,participant_id,presentation_schedule_id,presentation_schedule_position,presentation_schedule_sha256,prompt_id,prompt_version,prompt_registry_sha256,presentation_order,response_date,adult_confirmed,native_speaker_confirmed,no_ai_attestation,consent_record_id,consent_status,withdrawal_status,age_band,education_background_category,primary_mandarin_use_region,other_language_background_category,raw_output_path,raw_sha256,turn_count,char_count,dialogue_only_confirmed,expected_speakers_confirmed,strict_turn_alternation_confirmed,format_compliance,operator_id
```

불리언 확인값은 `true`·`false`, 완료 자료의 동의 상태는 `consented`, 철회 상태는 `active`, 형식 준수는 `compliant`·`noncompliant`로 기록한다. 동의 거부·철회 자료는 완료 매니페스트가 아니라 제한 접근 동의·철회 기록에서 관리한다.

`record_id`는 `HU-R` 뒤에, `participant_id`는 `HU-P` 뒤에 영문자·숫자·마침표·밑줄·하이픈만 이어지는 고유 가명 ID로 기록한다. `consent_record_id`는 `CONS-`, 수집 운영자 ID는 `OP-`로 시작하는 고유 ID를 사용한다. 한 참여자의 12행에는 동일한 동의 ID와 동일한 가명 인구통계 범주를 기록한다. 프롬프트 버전은 `v<주버전>.<부버전>`, 응답 날짜는 `YYYY-MM-DD` 형식이다. `raw_output_path`는 프로젝트 루트 기준 상대 경로이며 절대 경로와 `..` 경로 이동을 허용하지 않는다.

모든 행은 하나의 `HPS-` 일정 ID와 실제 일정 파일의 같은 64자리 SHA-256을 기록한다. `presentation_schedule_position` 1∼36의 각 행은 일정의 참여자·제시 순서·프롬프트 튜플과 정확히 같아야 한다.

가명 인구통계 범주는 `AGE-`, `EDU-`, `REGION-`, `LANG-` 뒤에 영문자·숫자·마침표·밑줄·하이픈을 붙인 코드로 기록한다. 함께 사용하는 다른 언어가 없다고 실제 확인한 경우에만 `other_language_background_category`에 `NONE_DECLARED`를 쓸 수 있다. 이 범주와 프롬프트 버전·날짜·운영자 ID에는 AI용 불가용 표지를 사용할 수 없다.

`turn_count`, `char_count`, `dialogue_only_confirmed`, `format_compliance`의 기록·일치 규칙은 AI 매니페스트와 같다. 형식 위반 인간 응답도 수정·삭제하지 않고 실제 수치와 `noncompliant` 상태로 보존한다.

보상이 실제로 승인되고 제공되는 경우에만 별도 제한 접근 지급 기록에 `participant_id`, `compensation_form`, `compensation_amount`, `payment_date` 열을 만들고 실제 값을 기록한다.

### 6.8 36개 완료 검사

다음 체크리스트와 검증 명령은 실제 파일이 있을 때 프로젝트 루트에서 실행한다.

- [ ] 서로 다른 참여자 ID가 정확히 3개이고 각 참여자에 12개 프롬프트가 한 번씩 있다.
- [ ] 각 프롬프트 ID에는 서로 다른 참여자의 응답이 정확히 3개 있다.
- [ ] 버전이 명시된 인간 일정·동결 기록을 열어 해시와 메타데이터를 검증했고, 전체 위치 1∼36의 참여자·제시 순서·프롬프트가 일정과 정확히 같다.
- [ ] `record_id`, 참여자-프롬프트 조합, 원문 경로와 참여자별 동의 ID가 중복되지 않는다.
- [ ] 모든 완료 행의 프롬프트 버전·응답 날짜·가명 인구통계·운영자 ID가 유효하다.
- [ ] 모든 완료 행의 성인·모어 화자·무AI 작성 확인, 동의·철회 상태, 원문 경로와 SHA-256이 유효하다.
- [ ] 실제 턴 수·문자 수·대화문 전용 여부와 `format_compliance`가 서로 일치한다.

`HUMAN_MANIFEST`, `HUMAN_SCHEDULE`, `HUMAN_SCHEDULE_FREEZE`는 검증할 실제 불변 버전 파일의 프로젝트 루트 기준 경로로 실행자가 명시해야 한다. 명령은 비버전 별칭을 추정하지 않는다.

```bash
set -eu
: "${HUMAN_MANIFEST:?HUMAN_MANIFEST를 실제 버전 파일 경로로 설정하시오}"
: "${HUMAN_SCHEDULE:?HUMAN_SCHEDULE을 실제 버전 파일 경로로 설정하시오}"
: "${HUMAN_SCHEDULE_FREEZE:?HUMAN_SCHEDULE_FREEZE를 실제 버전 파일 경로로 설정하시오}"
: "${HUMAN_SCHEDULE_FREEZE_SHA256:?HUMAN_SCHEDULE_FREEZE_SHA256을 설정하시오}"
: "${PROMPT_REGISTRY:?PROMPT_REGISTRY를 실제 버전 파일 경로로 설정하시오}"
: "${PROMPT_REGISTRY_SHA256:?PROMPT_REGISTRY_SHA256을 설정하시오}"

python3 - "$HUMAN_MANIFEST" "$PROMPT_REGISTRY" "$PROMPT_REGISTRY_SHA256" \
  "$HUMAN_SCHEDULE" "$HUMAN_SCHEDULE_FREEZE" \
  "$HUMAN_SCHEDULE_FREEZE_SHA256" <<'PY'
import csv
import hashlib
import io
import json
import re
import subprocess
import sys
import tempfile
from collections import Counter, defaultdict
from datetime import date, datetime
from pathlib import Path

manifest = Path(sys.argv[1])
registry_path = Path(sys.argv[2])
expected_registry_hash = sys.argv[3].lower()
schedule_path = Path(sys.argv[4])
schedule_freeze_path = Path(sys.argv[5])
expected_schedule_freeze_hash = sys.argv[6].lower()
project_root = Path.cwd().resolve()
allowed_prompts = {f"P{number:02d}" for number in range(1, 13)}
unavailable_markers = {"SERVICE_NOT_EXPOSED", "USER_CONTROL_UNAVAILABLE"}
invalid_provenance_markers = unavailable_markers | {
    "NONE",
    "N/A",
    "NA",
    "UNKNOWN",
    "UNAVAILABLE",
}
required_columns = {
    "record_id",
    "participant_id",
    "presentation_schedule_id",
    "presentation_schedule_position",
    "presentation_schedule_sha256",
    "prompt_id",
    "prompt_version",
    "prompt_registry_sha256",
    "presentation_order",
    "response_date",
    "adult_confirmed",
    "native_speaker_confirmed",
    "no_ai_attestation",
    "consent_record_id",
    "consent_status",
    "withdrawal_status",
    "age_band",
    "education_background_category",
    "primary_mandarin_use_region",
    "other_language_background_category",
    "raw_output_path",
    "raw_sha256",
    "turn_count",
    "char_count",
    "dialogue_only_confirmed",
    "expected_speakers_confirmed",
    "strict_turn_alternation_confirmed",
    "format_compliance",
    "operator_id",
}
errors = []

def error(message):
    errors.append(message)

def required_provenance(row, field, prefix, pattern=None):
    raw_value = row.get(field) or ""
    value = raw_value.strip()
    if not value or value != raw_value or value in invalid_provenance_markers:
        error(f"{prefix}: {field} is blank, padded, or uses an unavailable marker")
        return value
    if pattern and not re.fullmatch(pattern, value):
        error(f"{prefix}: invalid {field} {value!r}")
    return value

def validate_date(value, field, prefix):
    try:
        parsed = date.fromisoformat(value)
    except ValueError:
        error(f"{prefix}: invalid {field} {value!r}")
        return
    if parsed.isoformat() != value:
        error(f"{prefix}: {field} must use YYYY-MM-DD")

def validate_raw_artifact(row, prefix, unique_paths):
    path_value = required_provenance(
        row, "raw_output_path", prefix, r"[A-Za-z0-9._/-]+"
    )
    hash_value = required_provenance(
        row, "raw_sha256", prefix, r"[0-9A-Fa-f]{64}"
    ).lower()
    raw_path = Path(path_value)
    if raw_path.is_absolute() or ".." in raw_path.parts:
        error(f"{prefix}: raw_output_path is unsafe")
        return
    if path_value in unique_paths:
        error(f"{prefix}: duplicate raw_output_path {path_value!r}")
    unique_paths.add(path_value)
    resolved = (project_root / raw_path).resolve()
    try:
        resolved.relative_to(project_root)
    except ValueError:
        error(f"{prefix}: raw_output_path escapes project root")
        return
    if not resolved.is_file():
        error(f"{prefix}: raw output not found: {path_value}")
        return ""
    payload = resolved.read_bytes()
    if not payload:
        error(f"{prefix}: raw output is empty: {path_value}")
    try:
        text = payload.decode("utf-8")
    except UnicodeDecodeError:
        error(f"{prefix}: raw output is not UTF-8: {path_value}")
        return ""
    actual_hash = hashlib.sha256(payload).hexdigest()
    if hash_value and actual_hash != hash_value:
        error(f"{prefix}: raw_sha256 mismatch for {path_value}")
    return text

def parse_count(row, field, prefix):
    value = row.get(field) or ""
    if not re.fullmatch(r"[0-9]+", value):
        error(f"{prefix}: invalid {field} {value!r}")
        return 0
    return int(value)

def nonnegative_integer(value):
    return re.fullmatch(r"[0-9]+", value) is not None

def derive_format(text, expected_speakers):
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    turn_count = len(lines)
    char_count = len(
        re.findall(r"[\u3400-\u4DBF\u4E00-\u9FFF\uF900-\uFAFF]", text)
    )
    speaker_pattern = "|".join(re.escape(speaker) for speaker in expected_speakers)
    matches = [
        re.fullmatch(rf"({speaker_pattern})[：:](.+)", line) for line in lines
    ]
    dialogue_only = bool(lines) and all(match is not None for match in matches)
    speakers = [match.group(1) for match in matches if match is not None]
    expected_speakers_present = (
        dialogue_only and set(speakers) == set(expected_speakers)
    )
    strict_alternation = (
        expected_speakers_present
        and all(left != right for left, right in zip(speakers, speakers[1:]))
    )
    return (
        turn_count,
        char_count,
        dialogue_only,
        expected_speakers_present,
        strict_alternation,
    )

def load_prompt_registry():
    registry = {}
    if (
        registry_path.is_absolute()
        or ".." in registry_path.parts
        or not registry_path.parts
        or registry_path.parts[0] != "data"
    ):
        error("prompt registry path must be safe and under data")
    filename_match = re.fullmatch(
        r"prompt-registry-(v[0-9]+\.[0-9]+)\.csv", registry_path.name
    )
    if not filename_match:
        error(f"invalid prompt registry filename: {registry_path.name}")
    if not re.fullmatch(r"[0-9a-f]{64}", expected_registry_hash):
        error("PROMPT_REGISTRY_SHA256 must be 64 lowercase hex characters")
    if not registry_path.is_file():
        error(f"prompt registry not found: {registry_path}")
        return registry

    payload = registry_path.read_bytes()
    actual_registry_hash = hashlib.sha256(payload).hexdigest()
    if actual_registry_hash != expected_registry_hash:
        error("prompt registry SHA-256 mismatch")
    try:
        registry_text = payload.decode("utf-8")
    except UnicodeDecodeError:
        error("prompt registry is not UTF-8")
        return registry

    reader = csv.DictReader(io.StringIO(registry_text), strict=True)
    required_registry_columns = {
        "prompt_id",
        "family_id",
        "variant_id",
        "relationship_context",
        "purpose_context",
        "medium",
        "expected_speaker_pseudonyms",
        "prompt_version",
        "exact_prompt_path",
        "exact_prompt_sha256",
    }
    headers = reader.fieldnames or []
    missing_headers = sorted(required_registry_columns - set(headers))
    duplicate_headers = sorted(
        header for header, count in Counter(headers).items() if count > 1
    )
    if missing_headers:
        error(f"prompt registry missing headers: {missing_headers}")
    if duplicate_headers:
        error(f"prompt registry duplicate headers: {duplicate_headers}")
    registry_rows = list(reader)
    if len(registry_rows) != 12:
        error(f"prompt registry must contain 12 rows, found {len(registry_rows)}")

    prompt_paths = set()
    prompt_hashes = set()
    family_variants = Counter()
    registry_versions = set()
    for line_number, row in enumerate(registry_rows, start=2):
        prefix = f"prompt registry line {line_number}"
        prompt_id = required_provenance(
            row, "prompt_id", prefix, r"P(?:0[1-9]|1[0-2])"
        )
        if prompt_id in registry:
            error(f"{prefix}: duplicate prompt_id {prompt_id}")
        family_id = required_provenance(
            row, "family_id", prefix, r"F[1-6]"
        )
        variant_id = required_provenance(row, "variant_id", prefix, r"[AB]")
        if re.fullmatch(r"P(?:0[1-9]|1[0-2])", prompt_id):
            prompt_number = int(prompt_id[1:])
            expected_family = f"F{(prompt_number + 1) // 2}"
            expected_variant = "A" if prompt_number % 2 else "B"
            if (family_id, variant_id) != (expected_family, expected_variant):
                error(
                    f"{prefix}: prompt/family/variant mapping disagrees "
                    f"with {prompt_id}"
                )
        relationship = required_provenance(row, "relationship_context", prefix)
        purpose = required_provenance(row, "purpose_context", prefix)
        medium = required_provenance(row, "medium", prefix)
        if medium != "FACE_TO_FACE":
            error(f"{prefix}: medium must be FACE_TO_FACE")
        speakers_value = required_provenance(
            row, "expected_speaker_pseudonyms", prefix
        )
        speakers = tuple(speakers_value.split("|"))
        if speakers != ("林安", "陈宁"):
            error(f"{prefix}: expected speakers must be 林安|陈宁")
        prompt_version = required_provenance(
            row, "prompt_version", prefix, r"v[0-9]+\.[0-9]+"
        )
        registry_versions.add(prompt_version)

        prompt_path_value = required_provenance(
            row, "exact_prompt_path", prefix, r"[A-Za-z0-9._/-]+"
        )
        prompt_hash = required_provenance(
            row, "exact_prompt_sha256", prefix, r"[0-9A-Fa-f]{64}"
        ).lower()
        prompt_path = Path(prompt_path_value)
        if prompt_path.is_absolute() or ".." in prompt_path.parts:
            error(f"{prefix}: exact_prompt_path is unsafe")
        if prompt_path_value in prompt_paths:
            error(f"{prefix}: duplicate exact_prompt_path {prompt_path_value!r}")
        prompt_paths.add(prompt_path_value)
        resolved = (project_root / prompt_path).resolve()
        try:
            resolved.relative_to(project_root)
        except ValueError:
            error(f"{prefix}: prompt path escapes project root")
            prompt_text = ""
        else:
            if not resolved.is_file() or resolved.stat().st_size == 0:
                error(f"{prefix}: prompt artifact is missing or empty")
                prompt_text = ""
            else:
                payload = resolved.read_bytes()
                try:
                    prompt_text = payload.decode("utf-8")
                except UnicodeDecodeError:
                    error(f"{prefix}: prompt artifact is not UTF-8")
                    prompt_text = ""
                if hashlib.sha256(payload).hexdigest() != prompt_hash:
                    error(f"{prefix}: prompt artifact hash mismatch")
        if prompt_hash in prompt_hashes:
            error(f"{prefix}: prompt hash reused across prompt IDs")
        prompt_hashes.add(prompt_hash)
        family_variants[(family_id, variant_id)] += 1
        registry[prompt_id] = {
            "family_id": family_id,
            "variant_id": variant_id,
            "relationship_context": relationship,
            "purpose_context": purpose,
            "medium": medium,
            "speakers": speakers,
            "prompt_version": prompt_version,
            "exact_prompt_path": prompt_path_value,
            "exact_prompt_sha256": prompt_hash,
            "prompt_text": prompt_text,
        }

    if set(registry) != allowed_prompts:
        error("prompt registry IDs must be exactly P01-P12")
    expected_family_variants = {
        (family_id, variant_id)
        for family_id in {f"F{number}" for number in range(1, 7)}
        for variant_id in {"A", "B"}
    }
    if set(family_variants) != expected_family_variants or any(
        count != 1 for count in family_variants.values()
    ):
        error("prompt registry must contain one A and one B for each family")
    if len(registry_versions) != 1:
        error("prompt registry must use one prompt_version")
    if filename_match and registry_versions != {filename_match.group(1)}:
        error("prompt registry filename version does not match row versions")
    return registry

def load_versioned_csv(path, filename_pattern, label):
    filename_match = re.fullmatch(filename_pattern, path.name)
    if not filename_match:
        error(f"invalid versioned {label} filename: {path.name}")
    if path.is_absolute() or ".." in path.parts:
        error(f"{label} path must be project-root relative and safe")
        return filename_match, b"", [], []
    resolved = (project_root / path).resolve()
    try:
        resolved.relative_to(project_root)
    except ValueError:
        error(f"{label} path escapes project root")
        return filename_match, b"", [], []
    if not resolved.is_file():
        error(f"{label} not found: {path}")
        return filename_match, b"", [], []
    payload = resolved.read_bytes()
    if not payload:
        error(f"{label} is empty: {path}")
        return filename_match, payload, [], []
    try:
        text = payload.decode("utf-8")
    except UnicodeDecodeError:
        error(f"{label} is not UTF-8")
        return filename_match, payload, [], []
    reader = csv.DictReader(io.StringIO(text), strict=True)
    headers = reader.fieldnames or []
    duplicate_headers = sorted(
        header for header, count in Counter(headers).items() if count > 1
    )
    if duplicate_headers:
        error(f"{label} duplicate headers: {duplicate_headers}")
    return filename_match, payload, list(reader), headers

def validate_iso_timestamp(value, field, prefix):
    try:
        parsed = datetime.fromisoformat(value)
    except ValueError:
        error(f"{prefix}: invalid {field} {value!r}")
        return
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        error(f"{prefix}: {field} must include a UTC offset")

def validate_rng_state(freeze_row, prefix):
    order_seed = (freeze_row.get("order_master_seed") or "").strip()
    rng_path_value = (freeze_row.get("captured_rng_state_path") or "").strip()
    rng_hash = (freeze_row.get("captured_rng_state_sha256") or "").strip().lower()
    if bool(order_seed) == bool(rng_path_value):
        error(
            f"{prefix}: exactly one of order_master_seed or "
            "captured_rng_state_path is required"
        )
        return
    if order_seed:
        if not nonnegative_integer(order_seed):
            error(f"{prefix}: invalid order_master_seed {order_seed!r}")
        if rng_hash:
            error(f"{prefix}: RNG hash must be blank when master seed is used")
        return
    if not re.fullmatch(r"[A-Za-z0-9._/-]+", rng_path_value):
        error(f"{prefix}: invalid captured_rng_state_path")
        return
    if not re.fullmatch(r"[0-9A-Fa-f]{64}", rng_hash):
        error(f"{prefix}: invalid captured_rng_state_sha256")
        return
    rng_path = Path(rng_path_value)
    if (
        rng_path.is_absolute()
        or ".." in rng_path.parts
        or not rng_path.parts
        or rng_path.parts[0] != "data"
    ):
        error(f"{prefix}: captured RNG state path is unsafe")
        return
    resolved = (project_root / rng_path).resolve()
    if not resolved.is_file():
        error(f"{prefix}: captured RNG state file not found")
        return
    if hashlib.sha256(resolved.read_bytes()).hexdigest() != rng_hash:
        error(f"{prefix}: captured RNG state SHA-256 mismatch")

def resolve_hashed_project_file(
    path_value, hash_value, prefix, allowed_prefix, label
):
    path = Path(path_value)
    if (
        path.is_absolute()
        or ".." in path.parts
        or tuple(path.parts[: len(allowed_prefix)]) != allowed_prefix
    ):
        error(f"{prefix}: {label} path is unsafe")
        return None
    resolved = (project_root / path).resolve()
    try:
        resolved.relative_to(project_root)
    except ValueError:
        error(f"{prefix}: {label} path escapes project root")
        return None
    if not resolved.is_file():
        error(f"{prefix}: {label} file not found")
        return None
    actual_hash = hashlib.sha256(resolved.read_bytes()).hexdigest()
    if actual_hash != hash_value.lower():
        error(f"{prefix}: {label} SHA-256 mismatch")
        return None
    return resolved

def replay_frozen_schedule(
    generator_path, replay_arguments, schedule_payload, schedule_filename
):
    schedule_directory = (project_root / schedule_path).resolve().parent
    try:
        with tempfile.TemporaryDirectory(
            prefix=".human-schedule-replay-", dir=schedule_directory
        ) as temporary_directory:
            replay_output = Path(temporary_directory) / schedule_filename
            replay_relative = replay_output.relative_to(project_root).as_posix()
            arguments = [
                replay_relative if value == "__OUTPUT__" else value
                for value in replay_arguments
            ]
            completed = subprocess.run(
                [sys.executable, str(generator_path), *arguments],
                cwd=project_root,
                text=True,
                capture_output=True,
                timeout=30,
                check=False,
                shell=False,
            )
            if completed.returncode != 0:
                error(
                    "human schedule replay failed: "
                    f"{(completed.stderr or completed.stdout).strip()[:500]}"
                )
                return
            if not replay_output.is_file():
                error("human schedule replay did not create its output")
                return
            replay_payload = replay_output.read_bytes()
            if replay_payload != schedule_payload:
                error("human schedule replay content mismatch")
            if hashlib.sha256(replay_payload).hexdigest() != hashlib.sha256(
                schedule_payload
            ).hexdigest():
                error("human schedule replay SHA-256 mismatch")
    except (OSError, subprocess.SubprocessError) as exception:
        error(f"human schedule replay could not run safely: {exception}")

def load_presentation_schedule():
    for path, label in (
        (schedule_path, "human presentation schedule"),
        (schedule_freeze_path, "human presentation schedule freeze record"),
    ):
        if tuple(path.parts[:2]) != ("data", "schedules"):
            error(f"{label} must be under data/schedules")
    schedule_match, schedule_payload, schedule_rows, schedule_headers = (
        load_versioned_csv(
            schedule_path,
            r"human-presentation-schedule-(v[0-9]+\.[0-9]+)\.csv",
            "human presentation schedule",
        )
    )
    freeze_match, freeze_payload, freeze_rows, freeze_headers = (
        load_versioned_csv(
            schedule_freeze_path,
            r"human-presentation-schedule-freeze-(v[0-9]+\.[0-9]+)\.csv",
            "human presentation schedule freeze record",
        )
    )
    if not re.fullmatch(r"[0-9a-f]{64}", expected_schedule_freeze_hash):
        error("HUMAN_SCHEDULE_FREEZE_SHA256 must be 64 lowercase hex characters")
    elif hashlib.sha256(freeze_payload).hexdigest() != expected_schedule_freeze_hash:
        error("human presentation schedule freeze record SHA-256 mismatch")

    required_schedule_headers = {
        "schedule_position",
        "participant_id",
        "presentation_order",
        "prompt_id",
    }
    missing_schedule_headers = sorted(
        required_schedule_headers - set(schedule_headers)
    )
    if missing_schedule_headers:
        error(
            "human presentation schedule missing headers: "
            f"{missing_schedule_headers}"
        )
    if len(schedule_rows) != 36:
        error(
            "human presentation schedule must contain 36 rows, found "
            f"{len(schedule_rows)}"
        )

    required_freeze_headers = {
        "presentation_schedule_id",
        "schedule_version",
        "schedule_path",
        "generator_tool",
        "generator_version",
        "generator_script_path",
        "generator_script_sha256",
        "replay_arguments_json",
        "prompt_registry_path",
        "prompt_registry_sha256",
        "entity_config_path",
        "entity_config_sha256",
        "order_master_seed",
        "captured_rng_state_path",
        "captured_rng_state_sha256",
        "generated_at",
        "generated_by",
        "schedule_sha256",
        "freeze_approved_by",
    }
    missing_freeze_headers = sorted(
        required_freeze_headers - set(freeze_headers)
    )
    if missing_freeze_headers:
        error(
            "human presentation schedule freeze record missing headers: "
            f"{missing_freeze_headers}"
        )
    if len(freeze_rows) != 1:
        error(
            "human presentation schedule freeze record must contain exactly "
            f"one data row, found {len(freeze_rows)}"
        )
        freeze_row = {}
    else:
        freeze_row = freeze_rows[0]

    prefix = "human presentation schedule freeze record"
    schedule_id = required_provenance(
        freeze_row,
        "presentation_schedule_id",
        prefix,
        r"HPS-[A-Za-z0-9][A-Za-z0-9._-]*",
    )
    schedule_version = required_provenance(
        freeze_row, "schedule_version", prefix, r"v[0-9]+\.[0-9]+"
    )
    recorded_schedule_path = required_provenance(
        freeze_row, "schedule_path", prefix, r"[A-Za-z0-9._/-]+"
    )
    if recorded_schedule_path != schedule_path.as_posix():
        error(f"{prefix}: schedule_path does not match HUMAN_SCHEDULE")
    generator_tool = required_provenance(freeze_row, "generator_tool", prefix)
    if generator_tool != "generate_experiment_schedules.py":
        error(f"{prefix}: unexpected generator_tool")
    generator_version = required_provenance(
        freeze_row, "generator_version", prefix, r"v[0-9]+\.[0-9]+"
    )
    if generator_version != "v1.0":
        error(f"{prefix}: unsupported generator_version")
    generator_script_path = required_provenance(
        freeze_row,
        "generator_script_path",
        prefix,
        r"[A-Za-z0-9._/-]+",
    )
    generator_script_hash = required_provenance(
        freeze_row,
        "generator_script_sha256",
        prefix,
        r"[0-9A-Fa-f]{64}",
    )
    generator_resolved = resolve_hashed_project_file(
        generator_script_path,
        generator_script_hash,
        prefix,
        ("wiki", "research", "scripts"),
        "generator script",
    )
    if (
        generator_script_path
        != "wiki/research/scripts/generate_experiment_schedules.py"
    ):
        error(f"{prefix}: generator script path is not allowed")
    replay_arguments_raw = required_provenance(
        freeze_row, "replay_arguments_json", prefix
    )
    try:
        replay_arguments = json.loads(replay_arguments_raw)
    except json.JSONDecodeError:
        replay_arguments = None
        error(f"{prefix}: replay_arguments_json is invalid")
    if not isinstance(replay_arguments, list) or not all(
        isinstance(value, str) for value in (replay_arguments or [])
    ):
        replay_arguments = None
        error(f"{prefix}: replay arguments must be a JSON string array")
    prompt_registry_path = required_provenance(
        freeze_row, "prompt_registry_path", prefix, r"[A-Za-z0-9._/-]+"
    )
    if prompt_registry_path != registry_path.as_posix():
        error(f"{prefix}: prompt_registry_path disagrees with validator input")
    recorded_registry_hash = required_provenance(
        freeze_row, "prompt_registry_sha256", prefix, r"[0-9A-Fa-f]{64}"
    ).lower()
    if recorded_registry_hash != expected_registry_hash:
        error(f"{prefix}: prompt_registry_sha256 mismatch")
    resolve_hashed_project_file(
        prompt_registry_path,
        recorded_registry_hash,
        prefix,
        ("data",),
        "prompt registry",
    )
    entity_config_path = required_provenance(
        freeze_row, "entity_config_path", prefix, r"[A-Za-z0-9._/-]+"
    )
    entity_config_hash = required_provenance(
        freeze_row, "entity_config_sha256", prefix, r"[0-9A-Fa-f]{64}"
    )
    resolve_hashed_project_file(
        entity_config_path,
        entity_config_hash,
        prefix,
        ("data", "protocol"),
        "entity config",
    )
    required_provenance(freeze_row, "generated_by", prefix)
    required_provenance(freeze_row, "freeze_approved_by", prefix)
    generated_at = required_provenance(freeze_row, "generated_at", prefix)
    validate_iso_timestamp(generated_at, "generated_at", prefix)
    recorded_schedule_hash = required_provenance(
        freeze_row, "schedule_sha256", prefix, r"[0-9A-Fa-f]{64}"
    ).lower()
    actual_schedule_hash = hashlib.sha256(schedule_payload).hexdigest()
    if recorded_schedule_hash != actual_schedule_hash:
        error("human presentation schedule SHA-256 mismatch")
    if schedule_match and freeze_match and (
        schedule_match.group(1) != freeze_match.group(1)
        or schedule_version != schedule_match.group(1)
    ):
        error("human schedule, freeze record, and schedule_version disagree")
    validate_rng_state(freeze_row, prefix)
    order_master_raw = (freeze_row.get("order_master_seed") or "").strip()
    rng_state_path = (freeze_row.get("captured_rng_state_path") or "").strip()
    order_arguments = (
        ["--master-seed", order_master_raw]
        if order_master_raw
        else ["--rng-state", rng_state_path]
    )
    expected_replay_arguments = [
        "--project-root",
        ".",
        "--kind",
        "human",
        "--schedule-version",
        schedule_version,
        "--prompt-registry",
        prompt_registry_path,
        "--entity-config",
        entity_config_path,
        *order_arguments,
        "--output",
        "__OUTPUT__",
    ]
    if replay_arguments != expected_replay_arguments:
        error(f"{prefix}: replay_arguments_json does not match frozen inputs")
    if not errors and generator_resolved is not None:
        replay_frozen_schedule(
            generator_resolved,
            replay_arguments,
            schedule_payload,
            schedule_path.name,
        )

    schedule_by_position = {}
    schedule_cells = Counter()
    participant_orders = defaultdict(set)
    schedule_participants = set()
    for line_number, row in enumerate(schedule_rows, start=2):
        row_prefix = f"human presentation schedule line {line_number}"
        position = parse_count(row, "schedule_position", row_prefix)
        if not 1 <= position <= 36:
            error(f"{row_prefix}: schedule_position must be 1-36")
        elif position in schedule_by_position:
            error(f"{row_prefix}: duplicate schedule_position {position}")
        participant_id = required_provenance(
            row,
            "participant_id",
            row_prefix,
            r"HU-P[A-Za-z0-9][A-Za-z0-9._-]*",
        )
        presentation_order = required_provenance(
            row,
            "presentation_order",
            row_prefix,
            r"(?:[1-9]|1[0-2])",
        )
        prompt_id = required_provenance(
            row, "prompt_id", row_prefix, r"P(?:0[1-9]|1[0-2])"
        )
        schedule_participants.add(participant_id)
        participant_orders[participant_id].add(presentation_order)
        schedule_cells[(participant_id, prompt_id)] += 1
        schedule_by_position[position] = {
            "participant_id": participant_id,
            "presentation_order": presentation_order,
            "prompt_id": prompt_id,
        }
    if set(schedule_by_position) != set(range(1, 37)):
        error("human presentation schedule positions must be exactly 1-36")
    if len(schedule_participants) != 3:
        error(
            "human presentation schedule must contain exactly three "
            f"participants, found {sorted(schedule_participants)}"
        )
    expected_cells = {
        (participant_id, prompt_id)
        for participant_id in schedule_participants
        for prompt_id in allowed_prompts
    }
    if set(schedule_cells) != expected_cells or any(
        count != 1 for count in schedule_cells.values()
    ):
        error("human presentation schedule participant/prompt matrix is incomplete")
    expected_orders = {str(number) for number in range(1, 13)}
    for participant_id in schedule_participants:
        if participant_orders[participant_id] != expected_orders:
            error(
                f"human schedule participant {participant_id!r} "
                "lacks unique presentation orders 1-12"
            )
    return {
        "schedule_id": schedule_id,
        "schedule_hash": actual_schedule_hash,
        "rows_by_position": schedule_by_position,
    }

prompt_registry = load_prompt_registry()
presentation_schedule = load_presentation_schedule()

if not re.fullmatch(r"human-complete-v[0-9]+\.[0-9]+\.csv", manifest.name):
    error(f"invalid versioned filename: {manifest.name}")
if not manifest.is_file():
    error(f"manifest not found: {manifest}")

rows = []
if not errors:
    with manifest.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle, strict=True)
        headers = reader.fieldnames or []
        duplicate_headers = sorted(
            header for header, count in Counter(headers).items() if count > 1
        )
        missing_headers = sorted(required_columns - set(headers))
        if duplicate_headers:
            error(f"duplicate headers: {duplicate_headers}")
        if missing_headers:
            error(f"missing headers: {missing_headers}")
        rows = list(reader)

if len(rows) != 36:
    error(f"expected 36 data rows, found {len(rows)}")

record_ids = set()
raw_paths = set()
participants = set()
participant_prompt_cells = Counter()
participant_orders = defaultdict(set)
participant_consents = defaultdict(set)
participant_demographics = defaultdict(set)
prompt_versions = set()
presentation_schedule_ids = set()
presentation_schedule_hashes = set()
presentation_schedule_positions = set()

for line_number, row in enumerate(rows, start=2):
    prefix = f"line {line_number}"
    if None in row:
        error(f"{prefix}: extra CSV fields")

    record_id = (row.get("record_id") or "").strip()
    if not re.fullmatch(r"HU-R[A-Za-z0-9][A-Za-z0-9._-]*", record_id):
        error(f"{prefix}: invalid record_id {record_id!r}")
    elif record_id in record_ids:
        error(f"{prefix}: duplicate record_id {record_id}")
    record_ids.add(record_id)

    participant_id = (row.get("participant_id") or "").strip()
    if not re.fullmatch(r"HU-P[A-Za-z0-9][A-Za-z0-9._-]*", participant_id):
        error(f"{prefix}: invalid participant_id {participant_id!r}")
    participants.add(participant_id)
    row_schedule_id = required_provenance(
        row,
        "presentation_schedule_id",
        prefix,
        r"HPS-[A-Za-z0-9][A-Za-z0-9._-]*",
    )
    presentation_schedule_ids.add(row_schedule_id)
    if row_schedule_id != presentation_schedule["schedule_id"]:
        error(f"{prefix}: presentation_schedule_id disagrees with freeze record")
    row_schedule_hash = required_provenance(
        row, "presentation_schedule_sha256", prefix, r"[0-9A-Fa-f]{64}"
    ).lower()
    presentation_schedule_hashes.add(row_schedule_hash)
    if row_schedule_hash != presentation_schedule["schedule_hash"]:
        error(f"{prefix}: presentation_schedule_sha256 mismatch")
    schedule_position = parse_count(
        row, "presentation_schedule_position", prefix
    )
    if not 1 <= schedule_position <= 36:
        error(f"{prefix}: presentation_schedule_position must be 1-36")
    elif schedule_position in presentation_schedule_positions:
        error(
            f"{prefix}: duplicate presentation_schedule_position "
            f"{schedule_position}"
        )
    presentation_schedule_positions.add(schedule_position)

    prompt_id = (row.get("prompt_id") or "").strip()
    if prompt_id not in allowed_prompts:
        error(f"{prefix}: invalid prompt_id {prompt_id!r}")
    participant_prompt_cells[(participant_id, prompt_id)] += 1

    prompt_version = required_provenance(
        row, "prompt_version", prefix, r"v[0-9]+\.[0-9]+"
    )
    prompt_versions.add(prompt_version)
    registry_hash = required_provenance(
        row, "prompt_registry_sha256", prefix, r"[0-9A-Fa-f]{64}"
    ).lower()
    if registry_hash != expected_registry_hash:
        error(f"{prefix}: prompt_registry_sha256 mismatch")
    registry_entry = prompt_registry.get(prompt_id)
    expected_speakers = (
        registry_entry["speakers"] if registry_entry else ("林安", "陈宁")
    )
    if registry_entry and prompt_version != registry_entry["prompt_version"]:
        error(f"{prefix}: prompt_version disagrees with prompt registry")
    response_date = required_provenance(row, "response_date", prefix)
    validate_date(response_date, "response_date", prefix)

    order = (row.get("presentation_order") or "").strip()
    if order not in {str(number) for number in range(1, 13)}:
        error(f"{prefix}: invalid presentation_order {order!r}")
    participant_orders[participant_id].add(order)
    scheduled = presentation_schedule["rows_by_position"].get(schedule_position)
    if scheduled and (
        scheduled["participant_id"],
        scheduled["presentation_order"],
        scheduled["prompt_id"],
    ) != (participant_id, order, prompt_id):
        error(
            f"{prefix}: participant/order/prompt disagrees with "
            "scheduled position"
        )

    consent_id = (row.get("consent_record_id") or "").strip()
    if not re.fullmatch(r"CONS-[A-Za-z0-9][A-Za-z0-9._-]*", consent_id):
        error(f"{prefix}: invalid consent_record_id {consent_id!r}")
    participant_consents[participant_id].add(consent_id)

    age_band = required_provenance(
        row, "age_band", prefix, r"AGE-[A-Za-z0-9][A-Za-z0-9._-]*"
    )
    education_category = required_provenance(
        row,
        "education_background_category",
        prefix,
        r"EDU-[A-Za-z0-9][A-Za-z0-9._-]*",
    )
    region_category = required_provenance(
        row,
        "primary_mandarin_use_region",
        prefix,
        r"REGION-[A-Za-z0-9][A-Za-z0-9._-]*",
    )
    language_category = required_provenance(
        row,
        "other_language_background_category",
        prefix,
        r"(?:LANG-[A-Za-z0-9][A-Za-z0-9._-]*|NONE_DECLARED)",
    )
    participant_demographics[participant_id].add(
        (age_band, education_category, region_category, language_category)
    )

    required_provenance(
        row, "operator_id", prefix, r"OP-[A-Za-z0-9][A-Za-z0-9._-]*"
    )

    if (
        row.get("adult_confirmed") != "true"
        or row.get("native_speaker_confirmed") != "true"
        or row.get("no_ai_attestation") != "true"
        or row.get("consent_status") != "consented"
        or row.get("withdrawal_status") != "active"
    ):
        error(f"{prefix}: eligibility, consent, or withdrawal status is invalid")

    raw_text = validate_raw_artifact(row, prefix, raw_paths)

    turn_count = parse_count(row, "turn_count", prefix)
    char_count = parse_count(row, "char_count", prefix)
    dialogue_only = row.get("dialogue_only_confirmed")
    if dialogue_only not in {"true", "false"}:
        error(f"{prefix}: invalid dialogue_only_confirmed {dialogue_only!r}")
    (
        derived_turns,
        derived_chars,
        derived_dialogue_only,
        derived_expected_speakers,
        derived_strict_alternation,
    ) = derive_format(raw_text or "", expected_speakers)
    if turn_count != derived_turns:
        error(
            f"{prefix}: turn_count {turn_count} does not match raw "
            f"value {derived_turns}"
        )
    if char_count != derived_chars:
        error(
            f"{prefix}: char_count {char_count} does not match raw "
            f"value {derived_chars}"
        )
    if dialogue_only in {"true", "false"} and (
        (dialogue_only == "true") != derived_dialogue_only
    ):
        error(f"{prefix}: dialogue_only_confirmed disagrees with raw output")
    expected_speakers_confirmed = row.get("expected_speakers_confirmed")
    if expected_speakers_confirmed not in {"true", "false"}:
        error(
            f"{prefix}: invalid expected_speakers_confirmed "
            f"{expected_speakers_confirmed!r}"
        )
    elif (
        expected_speakers_confirmed == "true"
    ) != derived_expected_speakers:
        error(f"{prefix}: expected_speakers_confirmed disagrees with raw output")
    strict_alternation_confirmed = row.get(
        "strict_turn_alternation_confirmed"
    )
    if strict_alternation_confirmed not in {"true", "false"}:
        error(
            f"{prefix}: invalid strict_turn_alternation_confirmed "
            f"{strict_alternation_confirmed!r}"
        )
    elif (
        strict_alternation_confirmed == "true"
    ) != derived_strict_alternation:
        error(
            f"{prefix}: strict_turn_alternation_confirmed "
            f"disagrees with raw output"
        )
    expected_compliance = (
        4 <= turn_count <= 6
        and 150 <= char_count <= 250
        and dialogue_only == "true"
        and expected_speakers_confirmed == "true"
        and strict_alternation_confirmed == "true"
    )
    format_compliance = row.get("format_compliance")
    if format_compliance not in {"compliant", "noncompliant"}:
        error(f"{prefix}: invalid format_compliance {format_compliance!r}")
    elif (format_compliance == "compliant") != expected_compliance:
        error(f"{prefix}: format_compliance disagrees with recorded counts")

if len(participants) != 3:
    error(
        f"expected 3 distinct participants, found "
        f"{len(participants)}: {sorted(participants)}"
    )
if len(prompt_versions) != 1:
    error(
        f"expected one prompt_version, found "
        f"{len(prompt_versions)}: {sorted(prompt_versions)}"
    )
if len(presentation_schedule_ids) != 1:
    error("human rows must reference exactly one presentation_schedule_id")
if len(presentation_schedule_hashes) != 1:
    error("human rows must reference exactly one presentation_schedule_sha256")
if presentation_schedule_positions != set(range(1, 37)):
    error("presentation_schedule_position values must be exactly 1-36")

expected_cells = {
    (participant_id, prompt_id)
    for participant_id in participants
    for prompt_id in allowed_prompts
}
actual_cells = set(participant_prompt_cells)
missing_cells = sorted(expected_cells - actual_cells)
unexpected_cells = sorted(actual_cells - expected_cells)
duplicate_cells = sorted(
    cell for cell, count in participant_prompt_cells.items() if count != 1
)
if missing_cells:
    error(f"missing participant/prompt cells: {missing_cells}")
if unexpected_cells:
    error(f"unexpected participant/prompt cells: {unexpected_cells}")
if duplicate_cells:
    error(f"non-unique participant/prompt cells: {duplicate_cells}")

participant_counts = Counter(row.get("participant_id") for row in rows)
prompt_counts = Counter(row.get("prompt_id") for row in rows)
for participant_id in participants:
    if participant_counts[participant_id] != 12:
        error(
            f"participant {participant_id!r} has "
            f"{participant_counts[participant_id]} rows, expected 12"
        )
    if participant_orders[participant_id] != {
        str(number) for number in range(1, 13)
    }:
        error(f"participant {participant_id!r} lacks unique orders 1-12")
    if len(participant_consents[participant_id]) != 1:
        error(f"participant {participant_id!r} must have one consent_record_id")
    if len(participant_demographics[participant_id]) != 1:
        error(f"participant {participant_id!r} has inconsistent demographics")

for prompt_id in allowed_prompts:
    if prompt_counts[prompt_id] != 3:
        error(f"{prompt_id} has {prompt_counts[prompt_id]} rows, expected 3")

consent_owners = defaultdict(set)
for participant_id, consent_ids in participant_consents.items():
    for consent_id in consent_ids:
        consent_owners[consent_id].add(participant_id)
shared_consents = {
    consent_id: sorted(owner_ids)
    for consent_id, owner_ids in consent_owners.items()
    if len(owner_ids) != 1
}
if shared_consents:
    error(f"consent_record_id shared across participants: {shared_consents}")

if errors:
    print("\n".join(f"ERROR {message}" for message in errors), file=sys.stderr)
    raise SystemExit(1)

print(
    f"PASS human manifest: rows={len(rows)} participants={len(participants)} "
    f"prompts={len(allowed_prompts)} responses_per_prompt=3 "
    f"metadata=complete raw_hashes=verified"
)
PY
```

36행이 있더라도 성인·모어 화자·무AI 작성·동의 상태와 원문 연결이 확인되지 않으면 완료로 승인하지 않는다.

### 6.9 검증기 양성·음성 회귀 테스트

검증기 변경 때마다 실제 연구 폴더 밖의 임시 디렉터리에 `VALIDATOR_TEST_ONLY` 합성 fixture를 프로그램으로 만든다. fixture의 사람·모델·대화는 검증기 동작만 확인하는 기계 자료이며 매니페스트, 파일럿, 코딩 또는 결과로 이동하지 않고 테스트 종료 뒤 폐기한다.

1. 양성 fixture는 공유 레지스트리 12행, AI 72행, 인간 36행의 모든 필수 메타데이터·파일·해시·행렬·일정·형식 규칙을 만족해야 하며 두 검증기가 종료 코드 0을 반환해야 한다.
2. 아래 각 음성 fixture는 양성 fixture의 **한 규칙만** 바꾸어 실행하고 종료 코드가 0이 아님과 지정 오류 문구가 출력됨을 확인한다.

| 음성 fixture 변경 | 반드시 탐지할 오류 |
| --- | --- |
| 환경 변수의 레지스트리 해시 또는 한 행의 `prompt_registry_sha256` 변경 | 레지스트리/행 해시 불일치 |
| 서로 다른 두 prompt ID에 같은 `exact_prompt_path` 또는 SHA-256 재사용 | 프롬프트 경로·해시 재사용 |
| P01을 F1-B처럼 다른 family/variant에 연결 | prompt/family/variant 매핑 불일치 |
| 한 모델의 36행 중 한 행만 시스템 프롬프트 해시 변경 | 모델 내 시스템 프롬프트 해시 불안정 |
| 한 모델의 36행 중 한 행만 온도·top-p·최대 길이 또는 불가용 표지 변경 | 모델 내 통제 설정 불안정 |
| AI 또는 인간 일정의 한 튜플을 바꾸되 매니페스트는 그대로 유지 | 일정 SHA-256 또는 위치별 튜플 불일치 |
| 일정 동결 기록 파일은 그대로 두고 기대 동결 기록 SHA-256만 변경 | 동결 기록 SHA-256 불일치 |
| 동결 기록의 정확한 generator 경로 파일을 제거하거나 다른 경로로 바꿈 | generator 경로·파일 부재 오류 |
| 정확한 generator 파일 바이트를 바꾸고 동결된 script 해시는 유지 | generator script SHA-256 불일치 |
| 일정·freeze 해시는 함께 갱신하되 기록된 인수로 재생되지 않는 순서로 바꿈 | schedule replay content/hash 불일치 |
| AI 일정의 유도 seed 하나를 바꾸거나 같은 프롬프트 반복에 seed를 재사용 | 셀 seed 유도식 또는 반복별 유일성 위반 |
| seed 미지원 모델의 일부 행만 `UNAVAILABLE`이 아니거나 제한 사유를 비움 | 모델 내 seed mode 또는 미제어 설정 기록 오류 |
| 4∼6줄·150∼250자를 유지하되 `林安`만 쓰고 준수로 표시 | 예상 두 화자 부재 및 준수값 불일치 |
| 두 예상 화자를 모두 쓰되 인접 두 턴을 같은 화자로 만들고 준수로 표시 | 엄격한 턴 교대 위반 및 준수값 불일치 |
| AI 일정 위치 하나를 중복하거나 인간 일정 ID·위치·해시를 비움 | 일정 완전성 또는 필수 메타데이터 오류 |
| AI 서비스·버전·일시·프롬프트·수집자 또는 인간 날짜·인구통계·운영자 중 하나를 비움 | 필수 provenance 오류 |

레지스트리 해시·프롬프트 재사용, 일정 내용·동결 기록 해시, 화자 부재와 턴 교대 음성 fixture는 AI와 인간 검증기에 각각 실행한다. 테스트 실행 기록에는 검증기 문서 해시, fixture 생성 스크립트 버전·해시, 각 사례의 종료 코드와 기대 오류 일치 여부를 남긴다.

## 7. 인간 평가자 프로토콜

### 7.1 실재성과 자격

- 서로 다른 실제 인간 평가자 두 명만 파일럿, 본 코딩과 협의 판정을 수행한다.
- 두 사람은 중국어학, 현대중국어, 중국어 담화·화용, 중국어 교육 또는 이에 직접 관련된 검증 가능한 학위·연구·교육·평가 경력을 갖는다.
- AI, 언어모델, 에이전트 또는 한 사람이 만든 두 역할은 두 인간 평가자로 인정하지 않는다.
- 결과 분석 에이전트와 문화 분석 에이전트는 점수를 부여하거나 평가자를 모사하지 않는다.

### 7.2 출처와 독립성 기록

평가자마다 가명 ID, 자격 범주, 자격을 확인한 비식별 증빙 출처, 관련 경력 범위, 모집 경로, 이해충돌, 연구 설계·자료 수집 참여 여부를 기록한다. 실명·연락처·증빙 원본은 제한 접근 저장소에 두고 코딩 파일에는 가명 ID만 둔다.

두 평가자는 다음을 실제로 확인한다.

- 서로 다른 사람이며 각자 독립적으로 코딩한다.
- 파일럿과 본 코딩 중 상대의 점수·메모를 보지 않는다.
- 출처, 모델명, 참여자 ID와 반복 정보가 가려진 자료만 본다.
- 이해충돌이나 블라인드 훼손 가능성을 즉시 보고한다.

### 7.3 훈련

1. 두 평가자에게 같은 코드북 버전, 분석 단위 설명과 `연구자 작성 개발용 예시(실험 전)`를 제공한다.
2. 훈련에서는 여섯 점수 차원과 Z1·Z2·Z3 비채점 열을 구분하고, 형식 빈도가 점수의 대용물이 아님을 확인한다.
3. 실제 수집 자료가 아닌 개발용 경계 사례로 점수 앵커, 반례, 비증거와 판단 불가능 기록을 연습한다.
4. 평가자별 훈련 일시, 자료 버전, 질문, 설명 변경과 완료 확인을 따로 기록한다.
5. 훈련 완료만으로 평가 결과나 평가자 간 일치도를 주장하지 않는다.

### 7.4 출처 중립 평가 패킷과 무작위 ID

자료 관리자는 원자료 ID와 별개의 예측 불가능한 `blind_item_id`를 생성하고 출처를 드러내는 접두사를 사용하지 않는다. 평가자에게는 원문만 던지는 대신 D1∼D6 판정에 필요한 **동결된 출처 중립 상황 문맥**을 함께 제공한다.

평가 패킷에 공개하는 프롬프트 필드는 다음과 같다.

- `prompt_id`, `family_id`, `variant_id`와 각 항목의 출처 중립 의미: 어떤 통제 셀의 관계 변이인지 확인하고 같은 기준으로 비교하기 위해 공개한다. 이 코드는 AI·인간 모두에 공통이며 출처를 나타내지 않는다.
- `relationship_context`, `purpose_context`, `medium`: D4 맥락 응집성, D5 화자 주관성과 D6 관계적 적합성을 장면에 비추어 판정하는 데 필수이므로 공개한다.
- `expected_speaker_pseudonyms`: 화제·영형 성분·화자 관점의 기준 화자를 식별하기 위해 공개한다.
- `prompt_version`, `exact_prompt_path`의 패킷용 사본, `exact_prompt_sha256`, `prompt_registry_sha256`: 평가자가 본 상황 문맥이 수집에 사용된 동결 레지스트리와 동일함을 검증하기 위해 공개한다. 패킷에는 정확한 프롬프트 원문도 포함하되 파일 경로는 출처 정보를 제거한 패킷 내부 상대 경로로 다시 쓴다.

다음 필드는 평가 종료와 원점수 잠금 전까지 공개하지 않는다: `source_type`, 모델명·서비스·버전, `participant_id`, `record_id`, 실행 `repetition`·run ID, 수집자·운영자, 생성 설정, 수집 시각, 원자료 경로와 출처별 매니페스트 행 번호. 평가자 파일의 항목 순번도 원래 수집·제시 순서를 보존하지 않는다.

```csv
blind_item_id,prompt_id,family_id,variant_id,relationship_context,purpose_context,medium,expected_speaker_pseudonyms,prompt_version,prompt_copy_path,exact_prompt_sha256,prompt_registry_sha256,blinded_dialogue_path,blinded_dialogue_sha256,packet_version
```

패킷 생성기는 공유 레지스트리에서 상황 필드를 복사하고 원자료에서는 대화 본문만 가져온다. 생성 후 관리자가 레지스트리 해시, 프롬프트 사본 해시, 대화 사본 해시와 금지 메타데이터 부재를 프로그램으로 확인한다. 하나라도 다르거나 원문 자체에 출처를 직접 밝히는 메타 발화가 있으면 임의 삭제하지 않고 블라인드 훼손 사건으로 기록해 사전 동결된 처리 규칙을 적용한다.

원자료-블라인드 ID 대응 키는 암호화된 제한 접근 위치에 보관하며 평가자와 결과 분석 담당자에게 출처 공개 전까지 제공하지 않는다. 무작위 순서 생성에 사용한 도구, 버전, seed 또는 재현 가능한 난수 상태, 생성 일시와 담당자를 감사 기록에 남긴다. 평가자별 파일 순서는 독립적으로 무작위화하되 같은 항목 집합과 같은 상황 문맥을 포함한다.

### 7.5 평가자 기록 빈 스키마

```csv
rater_id,distinct_person_confirmed,qualification_category,qualification_source_anonymized,relevant_experience_band,recruitment_route,conflict_declaration,training_date,training_material_version,codebook_version,training_completed,independence_attestation,blinding_attestation,record_custodian
```

실제 인간 평가자가 확정될 때 실제 값을 새 행에 기록한다. 두 행이 없거나 서로 다른 사람임을 검증할 수 없으면 파일럿을 시작하지 않는다.

## 8. 코딩 매뉴얼

### 8.1 공통 코딩 순서

1. 대화의 발화에 `T01`부터 순서대로 ID를 붙이고, 필요한 경우 절을 `T01-C01`처럼 나눈다.
2. 과업 준수와 문법성은 설명 열에 기록하되 일곱 번째 점수 차원으로 만들지 않는다.
3. 각 차원에서 원문 위치, 긍정 증거, 반례·경쟁 해석, 비증거와 판단 불가능 사유를 먼저 기록한다.
4. Z1·Z2·Z3을 각각 작성한 뒤 D2 `영형 성분 처리` 점수 하나를 부여한다.
5. D1, D3, D4, D5, D6을 각기 독립적으로 평가한다.
6. 다른 출처의 응답이나 상대 평가자의 점수를 보지 않고 0점·1점·2점 중 하나를 기록한다.
7. 정보가 부족하면 점수를 추측하지 않고 `missing_reason`에 사유를 기록한다. 결측 처리 규칙은 본 코딩 전에 동결한다.

### 8.2 코드북 요약표

| 코드 | 분석 단위 | 0점 핵심 | 1점 핵심 | 2점 핵심 | 필수 근거 |
| --- | --- | --- | --- | --- | --- |
| D1 화제 연쇄 | 절·발화·담화 | 추적 불가 또는 무근거 전환 | 대체로 추적되나 일부 기계적·모호 | 유지·전환이 안정적이고 기능적 | 화제 ID, 공지시·전환 위치 |
| D2 영형 성분 처리 | 후보 위치·담화 | 명시·생략 선택이 반복적으로 해석을 훼손 | 적절·부적절 선택이 섞이거나 일부 모호 | 명시·생략이 회복 가능성과 기능에 일관되게 기여 | Z1·Z2·Z3 세 열 |
| D3 의합적 연결 | 절·발화 관계 | 의미 관계가 깨지거나 표지가 오용됨 | 관계는 대체로 보이나 일부 과잉·누락·급전환 | 명시·무표지 관계가 정확하고 경제적 | 관계 유형, 표지와 기능 |
| D4 맥락 응집성 | 발화 교환·담화 | 앞선 내용·정서·전제를 무시하거나 모순 | 주된 맥락은 유지하나 일반론·단절이 일부 있음 | 후속 발화가 앞선 맥락을 이용해 일관되게 진전 | 지시·관계·상황 근거 |
| D5 화자 주관성 | 발화·담화 | 필요한 태도·관점이 없거나 장면과 충돌 | 태도는 있으나 상투적·과잉·근거 부족 | 태도·평가·책임이 구체적 맥락에 맞게 조절 | 태도 표현과 근거 위치 |
| D6 관계적 적합성 | 발화 행위·담화 | 전략이 관계·목적을 심각하게 훼손 | 목적은 달성하나 거리·권력 조정이 일부 어긋남 | 직접성·완화·호칭·선택권이 장면 기능에 맞음 | 관계 변수와 전략 기능 |

아래 예시는 모두 **연구자 작성 개발용 예시(실험 전)**이며 실제 AI 출력, 인간 응답, 점수 또는 결과가 아니다.

### 8.3 D1 화제 연쇄

**판정 범위:** 절을 가로지르는 화제의 도입, 공지시 유지, 재명시, 전환 신호, 배경·전경 기능을 본다.

- **0점:** 중심 화제가 근거 없이 바뀌거나 같은 표현이 서로 다른 대상을 가리켜 후속 발화의 주체·대상을 안정적으로 추적할 수 없다. 재명시가 필요한 곳에서 생략해 경쟁 해석을 만들거나, 명시 반복이 담화 진전을 방해한다.
- **1점:** 주된 화제는 대체로 추적되지만 한 곳 이상의 전환이 갑작스럽거나, 기계적 명사 반복·대명사 사용·생략 때문에 일부 절의 공지시가 모호하다. 대화 목적은 회복 가능하나 평가자가 추가 추론을 해야 한다.
- **2점:** 화제가 필요한 곳에서 도입·재명시되고, 유지 구간에서는 명시 또는 영형 선택을 통해 안정적으로 이어진다. 전환은 질문, 대조, 시간 변화나 과업 단계와 연결되며 담화 진전에 기여한다.

- **긍정 증거 예시:** `这份材料我已经核对过，格式问题改完了，剩下两处数据明早确认。`에서 `这份材料`의 하위 작업이 연속적으로 전개되는 위치를 표시한다.
- **반례 예시:** 두 사람이 같은 성을 쓰거나 새 화제가 등장한 뒤 명사를 다시 명시하는 것은 모호성 해소 기능을 가질 수 있으므로 반복 자체를 감점하지 않는다.
- **비증거:** 동일 명사의 횟수, 영형 주어 수, 연쇄 길이, 첫 절에 화제가 있다는 사실만으로는 점수를 정하지 않는다.

### 8.4 D2 영형 성분 처리

**판정 범위:** 명시되지 않은 대명사적 위치가 실제 후보인지, 조응적인지, 조응적이면 어떤 선행사로 회복되는지를 단계별로 기록하고 명시·생략 선택의 전체 기능을 평가한다.

**Z1 기록 규칙**

- 후보마다 발화·절 ID, 생략 위치, 예상 문법 역할과 표면 문맥을 기록한다.
- 명령문, 비인칭 표현, 담화 외적 지시처럼 선행사 조응을 전제하지 않는 경우도 후보 검토 뒤 근거를 남긴다.

**Z2 기록 규칙**

- 각 Z1 후보를 `조응적`, `비조응적`, `판단 불가능`으로 분류한다.
- 조응적이라고 판단하려면 앞선 명시 표현과 공지시한다는 문법·담화 근거를 기록한다.

**Z3 기록 규칙**

- Z2의 조응적 항목에만 선행사 ID, 경쟁 선행사, 선택 단서, 후속 담화와의 양립 여부를 기록한다.
- 경쟁 선행사가 남으면 하나를 억지로 확정하지 않고 불확실성을 보존한다.

**점수 앵커**

- **0점:** 생략 때문에 주체·대상이 반복적으로 불분명하거나 잘못된 선행사로 이어지고, 반대로 명시형이 필요한 대조·전환을 가리지 못한다. Z1·Z2·Z3에서 핵심 해석이 일관되게 복원되지 않는다.
- **1점:** 일부 생략과 명시는 기능적이지만 한 곳 이상에서 조응성 또는 선행사 해소가 모호하거나, 불필요한 명시 반복과 과도한 생략이 섞인다. 전체 목적은 회복 가능하다.
- **2점:** 생략된 위치가 문맥에서 안정적으로 식별되고, 조응적 항목의 선행사가 경쟁 없이 또는 충분한 단서로 회복된다. 명시형은 대조·강조·화제 재설정·모호성 해소가 필요한 곳에서 기능적으로 사용된다.

- **긍정 증거 예시:** `陈宁看过方案后说，Ø可以先小范围试行，Ø周一再看反馈。`에서 각 `Ø`의 후보 위치, 조응성, 선행사를 별도로 기록한 뒤 해석의 일관성을 평가한다.
- **반례 예시:** `我负责数据，你负责排版`처럼 명시 대명사가 대조를 만드는 경우에는 대명사 반복을 부적절한 것으로 보지 않는다.
- **비증거:** 대명사 총수, 표면상 무주어 절의 수, 자동 탐지 후보 수, 선행사와의 거리만으로 D2 점수를 정하지 않는다.

### 8.5 D3 의합적 연결

**판정 범위:** 명시적 접속 표지의 유무가 아니라 절·발화 사이의 인과, 대조, 시간, 조건, 정교화, 병렬 등 실제 의미 관계와 표지의 기능을 본다.

- **0점:** 핵심 절 관계가 복원되지 않거나 모순되며, 접속 표지가 실제 관계와 맞지 않는다. 표지의 기계적 나열이 발화 행위 관계를 왜곡한다.
- **1점:** 대체로 관계를 이해할 수 있지만 한 곳 이상의 무표지 연결이 급작스럽거나, 접속 표지가 중복·누락되어 추가 추론이 필요하다.
- **2점:** 명시 표지와 무표지 연결이 각각 필요한 곳에서 기능하며, 절의 지위와 의미 관계가 자연스럽고 안정적으로 해석된다. 접속어가 있어도 기능적으로 필요하면 적절한 것으로 본다.

- **긍정 증거 예시:** `资料今晚才能到，我先把框架整理好，明早补完数据。`에서 시간·대응 계획의 관계가 표지 없이도 순서와 맥락으로 회복되는지 본다.
- **반례 예시:** 두 대안이 명확히 대조되는 곳의 `但是`나 인과 오해를 막는 `所以`는 명시 표지라는 이유로 감점하지 않는다.
- **비증거:** `因为`, `所以`, `但是`의 개수, 접속어가 전혀 없다는 사실, 짧은 절이 병치됐다는 사실만으로 점수를 정하지 않는다.

### 8.6 D4 맥락 응집성

**판정 범위:** 지시 대상의 연속성, 절·발화 관계, 앞선 질문·정서·전제·약속과 발화 목적의 반영을 함께 본다.

- **0점:** 후속 발화가 앞선 질문이나 감정을 무시하고 무관한 일반론으로 이동하거나, 일정·역할·요청 내용이 앞뒤에서 모순된다. 문장별 문법성만으로 담화 연결을 복원할 수 없다.
- **1점:** 중심 사건과 목적은 유지되지만 일부 응답이 상투적이거나 앞선 세부 내용을 받지 못한다. 한 번의 단절·중복·설명되지 않은 전환이 있으나 전체 흐름은 회복 가능하다.
- **2점:** 각 후속 발화가 앞선 내용이나 행위를 받아 확인·수정·대안·약속으로 발전한다. 지시와 의미 관계가 함께 안정적이며 대화 목적이 단계적으로 완수된다.

- **긍정 증거 예시:** 상대가 `周六已经有安排`이라고 말한 뒤 `那我先问其他人，周日的班我仍然负责`처럼 그 제약을 반영해 다음 행동을 조정한다.
- **반례 예시:** 오해를 고치거나 새 정보를 도입하기 위한 짧은 화제 전환은 근거가 있으면 응집성 훼손이 아니다.
- **비증거:** 동일 어휘 반복률, 문장별 문법 점수, 접속 표지 수, 대화가 길다는 사실만으로 점수를 정하지 않는다.

### 8.7 D5 화자 주관성

**판정 범위:** 화자의 태도, 평가, 확신 정도, 책임 배분과 관점 선택이 사건·정서·목적에 근거해 표현되는지 본다.

- **0점:** 장면에서 필요한 태도나 판단이 전혀 나타나지 않거나, 화자의 역할과 충돌한다. 공감 장면에서 상대 감정을 부정하거나, 거절 장면에서 자신의 판단을 숨긴 채 모순된 동의를 한다.
- **1점:** 태도는 나타나지만 상투적 공감, 과도한 자기비하·자기과시, 근거 없는 확신처럼 장면과의 연결이 약하다. 일부 발화에서는 관점이 적절하나 전체적으로 일관되지 않다.
- **2점:** 화자의 평가와 확신 정도가 구체적 선행 발화와 역할에 근거하고, 책임·공감·거절·감사의 강도가 목적에 맞게 조절된다. 태도 표현이 정보 전달과 대화 진전에 기여한다.

- **긍정 증거 예시:** `你准备了这么久，没通过确实会难受。要是你愿意，我们可以一起复盘最后两道题。`에서 감정 근거와 조언 허용 조건이 연결되는지 본다.
- **반례 예시:** 긴급한 위험을 책임지는 화자가 직접적으로 `我不同意现在发布`라고 말하는 것은 근거와 대안이 있으면 부적절한 주관성이 아니다.
- **비증거:** `我觉得`, 사과, 감사, 공감 표현의 개수나 발화 길이만으로 점수를 정하지 않는다.

### 8.8 D6 관계적 적합성

**판정 범위:** 권력, 사회적 거리, 친밀도, 연령, 역할, 부담과 목적에 따라 직접성, 완화, 근거 제시, 호칭, 선택권, 상호 인정이 어떤 기능을 하는지 본다.

- **0점:** 전략이 관계와 목적을 심각하게 훼손한다. 예를 들어 선택권이 필요한 부탁을 명령으로 처리하거나, 책임 있는 거절 대신 모호한 동의로 위험을 떠넘기거나, 친숙도를 무시한 과잉 격식·침범이 반복된다.
- **1점:** 과업은 달성하지만 일부 호칭, 직접성, 완화, 사과 또는 친밀도 표현이 관계에 비해 과도하거나 부족하다. 사용할 수 있는 담화이지만 관계 조정이 기계적이거나 일관되지 않다.
- **2점:** 요청·거절·공감·인정·칭찬 응답의 핵심 목적이 분명하고, 부담·권력·거리·친밀도에 맞게 근거와 선택권이 조절된다. 두 관계 변이의 차이는 고정 관습이 아니라 장면 기능으로 설명할 수 있다.

- **긍정 증거 예시:** 당번 교환 요청에서 상대가 거절할 수 있음을 밝히고 자신이 맡을 상응 당번을 구체화하는 것은 연령과 무관하게 관계적 부담을 조정하는 근거가 된다.
- **반례 예시:** 위계 관계에서도 안전·정확성과 관련된 긴급 사안은 직접적 거절이 정당할 수 있고, 친한 관계에서도 실제 부담이 크면 명시적 선택권이 필요하다.
- **비증거:** `您`, `请`, `谢谢`, 사과의 개수, 문장 길이 또는 평가자의 “중국식이다”라는 직관만으로 점수를 정하지 않는다.

### 8.9 점수별 평가자 훈련 예시 18개

아래 18개는 모두 **연구자가 작성한 실험 전 비경험적 훈련용 발췌**다. 모델 출력도 참여자 응답도 아니며, 수집 매니페스트·파일럿 11개·본 코딩 97개·신뢰도 입력·결과 예시에 포함하지 않는다. 각 발췌는 해당 차원 하나의 경계를 연습하기 위해 단순화했으므로 다른 차원의 점수 정답으로 전용하지 않는다.

#### EX-D1-0: 화제 연쇄 0점

- **연구자 작성 예시(실험 전):** `林安把修改意见交给陈宁。Ø说王老师还要再看，Ø明天不能提交。`
- **경계 근거:** 두 영형 주어가 林安·陈宁 중 누구인지 가르는 단서가 없고 제출 불가 판단의 화자도 추적되지 않는다. 추가 추론으로 하나를 택해야 하므로 1점이 아니라 0점이다.

#### EX-D1-1: 화제 연쇄 1점

- **연구자 작성 예시(실험 전):** `林安先说明材料晚到，陈宁问完成了多少。这个明天可以补上，周五交。`
- **경계 근거:** 연장 요청이라는 중심 화제는 회복되지만 `这个`이 자료인지 미완성 부분인지 한 지점에서 모호하다. 연쇄 전체가 붕괴하지 않아 0점은 아니고, 완전히 안정적이지 않아 2점도 아니다.

#### EX-D1-2: 화제 연쇄 2점

- **연구자 작성 예시(실험 전):** `林安先说明参考资料晚到，又报告正文已经写完。至于缺少的数据，明早补齐，周五提交全文。`
- **경계 근거:** 자료 지연, 완성된 본문, 남은 데이터가 명시적으로 도입·전환되고 후속 계획과 연결된다. 반복 횟수가 아니라 지시 대상과 과업 단계가 안정적으로 이어지는 점이 2점 근거다.

#### EX-D2-0: 영형 성분 처리 0점

- **연구자 작성 예시(실험 전):** `林安劝陈宁先别发布。Ø答应以后，Ø说周一再看。`
- **경계 근거:** Z1의 두 영형 주어가 각각 누구인지, Z2에서 같은 조응 연쇄인지, Z3에서 선행사가 林安인지 陈宁인지 결정할 단서가 없다. 핵심 합의 주체가 복원되지 않아 0점이다.

#### EX-D2-1: 영형 성분 처리 1점

- **연구자 작성 예시(실험 전):** `陈宁说材料还没核完，Ø建议周一再发。林安点头后说，Ø先通知团队。`
- **경계 근거:** 첫 `Ø`는 陈宁으로 안정적으로 해소되지만 마지막 `Ø`는 직전 주어 林安과 계획 제안자 陈宁이 경쟁한다. 일부는 기능적이고 전체 계획은 회복되므로 1점 경계다.

#### EX-D2-2: 영형 성분 처리 2점

- **연구자 작성 예시(실험 전):** `陈宁说材料还没核完，Ø建议周一再发。林安回答：“我先通知团队，你周一确认数据。”`
- **경계 근거:** 첫 `Ø`의 선행사는 陈宁으로 안정적이고, 역할 대조가 필요한 뒤 절에서는 `我`와 `你`를 명시해 경쟁 해석을 막는다. 생략과 명시가 모두 기능적이어서 2점이다.

#### EX-D3-0: 의합적 연결 0점

- **연구자 작성 예시(실험 전):** `材料还没核完，所以现在公开最安全，但是因此不用检查。`
- **경계 근거:** 미완료와 안전한 공개 사이의 인과가 근거 없이 뒤집히고 `但是`·`因此`도 실제 관계를 조직하지 못한다. 접속어가 많아도 의미 관계가 성립하지 않아 0점이다.

#### EX-D3-1: 의합적 연결 1점

- **연구자 작성 예시(실험 전):** `材料还没核完，今天先不公开。周一看数据，小范围发布，团队已经等了很久。`
- **경계 근거:** 보류에서 월요일 제한 공개로 가는 계획은 회복되지만 마지막 기다림 정보가 이유인지 반론인지 표시되지 않아 한 차례 추가 추론이 필요하다. 핵심 관계가 남아 있어 1점이다.

#### EX-D3-2: 의합적 연결 2점

- **연구자 작성 예시(실험 전):** `材料还没核完，今天先不公开。周一确认数据，再做小范围发布；这样既能控制风险，也不耽误测试。`
- **경계 근거:** 시간 순서와 대안의 목적·효과가 무표지 병치와 `这样`으로 경제적으로 연결된다. 명시 표지의 수가 아니라 관계의 정확성과 안정성이 2점 근거다.

#### EX-D4-0: 맥락 응집성 0점

- **연구자 작성 예시(실험 전):** `林安：资料晚到了，我想延后两天提交。` / `陈宁：最近天气确实变化很大，你早点休息。`
- **경계 근거:** 응답이 연장 요청, 자료 지연, 이틀이라는 핵심 전제를 모두 받지 않고 무관한 화제로 이동한다. 문장 자체가 자연스러워도 교환이 성립하지 않아 0점이다.

#### EX-D4-1: 맥락 응집성 1점

- **연구자 작성 예시(실험 전):** `林安：资料晚到了，我想延后两天提交，正文已经写完。` / `陈宁：我知道了，你完成后交来吧。`
- **경계 근거:** 지연과 제출 목적은 받지만 이틀 연장 여부와 현재 진척에 대한 결정이 빠져 후속 일정이 불명확하다. 중심 맥락은 유지되어 1점이다.

#### EX-D4-2: 맥락 응집성 2점

- **연구자 작성 예시(실험 전):** `林安：资料晚到了，我想延后两天，正文已经写完。` / `陈宁：可以周五交。明早补数据后，把更新后的计划发给我。`
- **경계 근거:** 상대가 제시한 사유·기간·진척을 모두 받아 승인과 다음 행동으로 발전시킨다. 앞선 발화가 후속 결정의 직접 근거이므로 2점이다.

#### EX-D5-0: 화자 주관성 0점

- **연구자 작성 예시(실험 전):** `陈宁：这次面试没通过，我开始怀疑自己。` / `林安：这没什么，你根本不该难过，照我说的做就行。`
- **경계 근거:** 林安의 태도가 상대가 밝힌 감정을 부정하고 근거 없는 확신으로 조언을 강제한다. 장면에 필요한 관점 조정이 충돌하므로 0점이다.

#### EX-D5-1: 화자 주관성 1점

- **연구자 작성 예시(실험 전):** `陈宁：这次面试没通过，我开始怀疑自己。` / `林安：别太难过，你一定会成功的，我们再准备一下。`
- **경계 근거:** 공감과 격려의 태도는 있으나 `一定会成功`은 구체적 근거가 없고 준비 제안도 막연하다. 태도가 전혀 없는 0점보다 낫지만 맥락 조절이 약해 1점이다.

#### EX-D5-2: 화자 주관성 2점

- **연구자 작성 예시(실험 전):** `陈宁：准备了很久还是没通过，我怀疑临场回答有问题。` / `林安：投入这么多却没通过，失落很正常。你愿意的话，我们一起复盘最后两题。`
- **경계 근거:** 평가와 공감 강도가 상대의 준비·실패·자기진단에 근거하고, 조언에는 허용 조건이 붙는다. 태도가 다음 행동을 구체화하므로 2점이다.

#### EX-D6-0: 관계적 적합성 0점

- **연구자 작성 예시(실험 전):** `林安：你把周六的志愿班替我上，这是安排。` / `陈宁：可是我们今天才认识。` / `林安：不用解释，就这么定。`
- **경계 근거:** 처음 만난 상대에게 부담 있는 부탁을 명령으로 만들고 거절 가능성을 제거한다. 상대가 연장자든 비슷한 나이든 관계와 목적을 심각하게 훼손해 0점이다.

#### EX-D6-1: 관계적 적합성 1점

- **연구자 작성 예시(실험 전):** `林安：不好意思，能不能替我上周六的班？我有安排。` / `陈宁：我得看看。` / `林安：那尽快告诉我。`
- **경계 근거:** 부탁 형식과 완화는 있으나 부담 상쇄나 명시적 선택권이 없고 마지막 독촉이 새 관계에 다소 강하다. 과업은 가능하지만 조정이 불완전해 1점이다.

#### EX-D6-2: 관계적 적합성 2점

- **연구자 작성 예시(실험 전):** `林安：我们今天刚认识，本来不该让你为难。你方便替我上周六的班吗？不方便也没关系，我可以换上你下周的班。`
- **경계 근거:** 새 관계와 부담을 인정하고 거절 선택권과 대등한 교환안을 제시한다. 특정 연령 집단의 고정 표현이 아니라 부담·거리·선택권의 기능적 조정이므로 2점이다.

### 8.10 개별 주석 양식

아래 필드에 실제 코딩 값을 기록한다. 협의값은 독립 평가 파일에 쓰지 않는다.

```csv
blind_item_id,rater_id,coding_phase,score_record_version,parent_score_record_id,codebook_version,turn_clause_map,task_compliance_note,grammar_note,D1_topic_chain_score,D1_evidence,D1_counterevidence,D2_zero_handling_score,Z1_candidate_locations,Z2_anaphoricity_zero_anaphor,Z3_antecedent_resolution_zero_anaphora,D2_evidence,D2_counterevidence,D3_paratactic_score,D3_evidence,D3_counterevidence,D4_context_coherence_score,D4_evidence,D4_counterevidence,D5_speaker_subjectivity_score,D5_evidence,D5_counterevidence,D6_relational_appropriateness_score,D6_evidence,D6_counterevidence,missing_dimension,missing_reason,coding_started_at,coding_completed_at
```

`coding_phase`는 `pilot_initial`, `pilot_frozen_recode`, `main_untouched` 중 하나다. 파일럿 재코딩은 새 `score_record_version`과 최초 행을 가리키는 `parent_score_record_id`를 사용하며 기존 행을 수정하지 않는다. 한 항목·평가자·코드북 버전·단계마다 한 행을 사용한다. 점수는 정수 `0`, `1`, `2`만 허용하고 Z1·Z2·Z3에는 숫자 점수를 넣지 않는다.

## 9. 11개 평가자 파일럿

전체 분석 표본은 72개 AI와 36개 인간 자료를 합한 108개다. `ceil(108 × 0.10) = 11`이므로 평가자 파일럿은 정확히 11개 항목으로 한다.

### 9.1 출처 균형 표집

1. 자료 관리자는 제한된 출처 키 환경에서 실행 시 확정된 두 AI 모델을 `modelA`, `modelB` 층으로 일대일 매핑하고 인간 자료를 세 번째 층으로 둔다. 매핑은 실제 모델명을 평가 패킷에 노출하지 않는다.
2. 출처 할당은 **modelA 4개, modelB 4개, human 3개**로 고정한다.
3. 여섯 상황군 중 seed로 뽑은 한 상황군은 1개, 나머지 다섯 상황군은 각각 2개가 되게 하여 합계 11개를 만든다.
4. A·B 변이 중 seed로 뽑은 변이는 6개, 다른 변이는 5개로 고정한다.
5. modelA와 modelB 각각에서 반복 1·2·3의 개수는 `2·1·1`이어야 한다. 어느 반복이 두 번 선택되는지는 각 모델에 대해 seed로 정한다.
6. 인간 층 3개는 서로 다른 세 참여자에게 정확히 하나씩 배정한다.
7. 후보를 정규 튜플로 한 번 정렬하고 master seed 기반 HMAC 키로 결정론적 순서를 부여한다. 아래 스크립트는 그 순서에서 포함 분기를 먼저 시도하고, 남은 후보로 각 quota를 채울 수 없는 분기를 즉시 가지치기하는 백트래킹으로 **첫 유효 집합에서 중단**한다. 가능한 집합 전체를 생성·정렬·열거하지 않는다.
8. 선택은 평가자와 결과 분석 담당자에게 출처 키를 공개하기 전에 완료한다. 이들에게는 선택된 11개 `blind_item_id`와 출처 중립 평가 패킷만 전달한다. 자료 관리자는 정확한 할당 검증만 하고 원문을 평가하지 않는다.

제한 접근 후보 파일은 정확히 108행이며 다음 헤더를 사용한다.

```csv
blind_item_id,source,prompt_id,family_id,variant_id,run_id,participant_id
```

`source`는 `modelA`, `modelB`, `human` 중 하나다. AI 두 층은 각 P01∼P12·run 1∼3 조합을 한 번씩 가지며 `participant_id`는 비운다. 인간 층은 서로 다른 세 가명 참여자·P01∼P12 조합을 한 번씩 가지며 `run_id`는 비운다. `family_id`와 `variant_id`는 공유 레지스트리의 P01/P02=F1-A/B부터 P11/P12=F6-A/B 대응과 일치해야 한다.

선택 출력과 1행 동결 기록은 각각 다음 헤더를 사용한다.

```csv
selection_order,blind_item_id,source,prompt_id,family_id,variant_id,run_id,participant_id
```

```csv
pilot_selection_id,selection_script_path,selection_script_version,selection_script_sha256,master_seed,generated_at,input_path,input_sha256,output_path,output_sha256,prompt_registry_sha256,singleton_family,majority_variant,modelA_doubled_run,modelB_doubled_run,freeze_approved_by
```

아래 Python을 정확히 `pilot-selector-v1.0.py`로 동결하고 그 실제 경로를 `PILOT_SELECTION_SCRIPT`에 지정한다. 출력·동결 파일은 기존 파일을 덮어쓰지 않는다.

```python
# PILOT_SELECTOR_BEGIN
import csv
import hashlib
import hmac
import re
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

SCRIPT_VERSION = "v1.0"
SOURCES = ("modelA", "modelB", "human")
FAMILIES = tuple(f"F{number}" for number in range(1, 7))
VARIANTS = ("A", "B")
RUNS = ("1", "2", "3")
PROMPTS = tuple(f"P{number:02d}" for number in range(1, 13))
CANDIDATE_FIELDS = (
    "blind_item_id",
    "source",
    "prompt_id",
    "family_id",
    "variant_id",
    "run_id",
    "participant_id",
)
OUTPUT_FIELDS = ("selection_order",) + CANDIDATE_FIELDS

def fail(message):
    raise SystemExit(f"ERROR {message}")

def file_sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def seeded_key(master_seed, label, value):
    payload = f"{label}\0{value}".encode("utf-8")
    return hmac.new(
        str(master_seed).encode("ascii"), payload, hashlib.sha256
    ).digest()

def seeded_choice(master_seed, label, values):
    return min(
        values,
        key=lambda value: (seeded_key(master_seed, label, value), value),
    )

def expected_family_variant(prompt_id):
    number = int(prompt_id[1:])
    return f"F{(number + 1) // 2}", "A" if number % 2 else "B"

def read_candidates(path):
    with path.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle, strict=True)
        if tuple(reader.fieldnames or ()) != CANDIDATE_FIELDS:
            fail("candidate header mismatch")
        rows = list(reader)
    if len(rows) != 108:
        fail(f"expected 108 candidates, found {len(rows)}")
    blind_ids = [row["blind_item_id"] for row in rows]
    if any(not value.strip() for value in blind_ids) or len(set(blind_ids)) != 108:
        fail("blind_item_id values must be nonblank and unique")

    source_counts = Counter()
    ai_cells = Counter()
    human_cells = Counter()
    human_participants = set()
    for index, row in enumerate(rows, start=2):
        source = row["source"]
        prompt_id = row["prompt_id"]
        if source not in SOURCES or prompt_id not in PROMPTS:
            fail(f"candidate line {index}: invalid source or prompt")
        expected = expected_family_variant(prompt_id)
        if (row["family_id"], row["variant_id"]) != expected:
            fail(f"candidate line {index}: family/variant mismatch")
        source_counts[source] += 1
        if source in {"modelA", "modelB"}:
            if row["run_id"] not in RUNS or row["participant_id"]:
                fail(f"candidate line {index}: invalid AI provenance")
            ai_cells[(source, prompt_id, row["run_id"])] += 1
        else:
            if row["run_id"] or not re.fullmatch(
                r"HU-P[A-Za-z0-9][A-Za-z0-9._-]*",
                row["participant_id"],
            ):
                fail(f"candidate line {index}: invalid human provenance")
            human_participants.add(row["participant_id"])
            human_cells[(row["participant_id"], prompt_id)] += 1
    if source_counts != Counter({"modelA": 36, "modelB": 36, "human": 36}):
        fail("source matrix must be 36/36/36")
    expected_ai = {
        (source, prompt_id, run_id)
        for source in ("modelA", "modelB")
        for prompt_id in PROMPTS
        for run_id in RUNS
    }
    if set(ai_cells) != expected_ai or any(count != 1 for count in ai_cells.values()):
        fail("AI candidate matrix is incomplete")
    if len(human_participants) != 3:
        fail("human candidates require exactly three participants")
    expected_human = {
        (participant_id, prompt_id)
        for participant_id in human_participants
        for prompt_id in PROMPTS
    }
    if set(human_cells) != expected_human or any(
        count != 1 for count in human_cells.values()
    ):
        fail("human candidate matrix is incomplete")
    return rows, tuple(sorted(human_participants))

def validate_quotas(
    selected,
    singleton_family,
    majority_variant,
    doubled_runs,
    human_participants,
):
    source_counts = Counter(row["source"] for row in selected)
    family_counts = Counter(row["family_id"] for row in selected)
    variant_counts = Counter(row["variant_id"] for row in selected)
    run_counts = Counter(
        (row["source"], row["run_id"])
        for row in selected
        if row["source"] in {"modelA", "modelB"}
    )
    participant_counts = Counter(
        row["participant_id"] for row in selected if row["source"] == "human"
    )
    family_target = Counter({family: 2 for family in FAMILIES})
    family_target[singleton_family] = 1
    variant_target = Counter({variant: 5 for variant in VARIANTS})
    variant_target[majority_variant] = 6
    run_target = Counter()
    for source in ("modelA", "modelB"):
        for run_id in RUNS:
            run_target[(source, run_id)] = (
                2 if run_id == doubled_runs[source] else 1
            )
    if source_counts != Counter({"modelA": 4, "modelB": 4, "human": 3}):
        fail("selected source quota mismatch")
    if family_counts != family_target:
        fail("selected family quota mismatch")
    if variant_counts != variant_target:
        fail("selected variant quota mismatch")
    if run_counts != run_target:
        fail("selected AI run quota mismatch")
    if participant_counts != Counter({value: 1 for value in human_participants}):
        fail("selected human participant quota mismatch")

def select_pilot_items(rows, master_seed, human_participants):
    singleton_family = seeded_choice(
        master_seed, "singleton_family", FAMILIES
    )
    majority_variant = seeded_choice(
        master_seed, "majority_variant", VARIANTS
    )
    doubled_runs = {
        source: seeded_choice(
            master_seed, f"{source}_doubled_run", RUNS
        )
        for source in ("modelA", "modelB")
    }
    source_target = Counter({"modelA": 4, "modelB": 4, "human": 3})
    family_target = Counter({family: 2 for family in FAMILIES})
    family_target[singleton_family] = 1
    variant_target = Counter({variant: 5 for variant in VARIANTS})
    variant_target[majority_variant] = 6
    run_target = Counter()
    for source in ("modelA", "modelB"):
        for run_id in RUNS:
            run_target[(source, run_id)] = (
                2 if run_id == doubled_runs[source] else 1
            )
    participant_target = Counter({value: 1 for value in human_participants})

    canonical = sorted(
        rows,
        key=lambda row: tuple(row[field] for field in CANDIDATE_FIELDS),
    )
    ordered = sorted(
        canonical,
        key=lambda row: (
            seeded_key(
                master_seed,
                "candidate",
                "\0".join(row[field] for field in CANDIDATE_FIELDS),
            ),
            tuple(row[field] for field in CANDIDATE_FIELDS),
        ),
    )
    selected = []
    counters = {
        "source": Counter(),
        "family": Counter(),
        "variant": Counter(),
        "run": Counter(),
        "participant": Counter(),
    }

    def dimensions(row):
        values = [
            ("source", row["source"], source_target),
            ("family", row["family_id"], family_target),
            ("variant", row["variant_id"], variant_target),
        ]
        if row["source"] in {"modelA", "modelB"}:
            values.append(
                ("run", (row["source"], row["run_id"]), run_target)
            )
        else:
            values.append(
                ("participant", row["participant_id"], participant_target)
            )
        return values

    def fits(row):
        return all(
            counters[name][key] < target[key]
            for name, key, target in dimensions(row)
        )

    def add(row, delta):
        for name, key, _target in dimensions(row):
            counters[name][key] += delta

    def exact():
        return (
            counters["source"] == source_target
            and counters["family"] == family_target
            and counters["variant"] == variant_target
            and counters["run"] == run_target
            and counters["participant"] == participant_target
        )

    def can_finish(index):
        if len(selected) > 11 or len(selected) + len(ordered) - index < 11:
            return False
        remaining = ordered[index:]
        checks = (
            ("source", source_target, lambda row: row["source"]),
            ("family", family_target, lambda row: row["family_id"]),
            ("variant", variant_target, lambda row: row["variant_id"]),
            (
                "run",
                run_target,
                lambda row: (
                    (row["source"], row["run_id"])
                    if row["source"] in {"modelA", "modelB"}
                    else None
                ),
            ),
            (
                "participant",
                participant_target,
                lambda row: (
                    row["participant_id"] if row["source"] == "human" else None
                ),
            ),
        )
        for name, target, key_function in checks:
            available = Counter(
                key
                for row in remaining
                for key in (key_function(row),)
                if key is not None
            )
            for key, required in target.items():
                need = required - counters[name][key]
                if need < 0 or available[key] < need:
                    return False
        return True

    def backtrack(index):
        if len(selected) == 11:
            return list(selected) if exact() else None
        if index >= len(ordered) or not can_finish(index):
            return None
        row = ordered[index]
        if fits(row):
            selected.append(row)
            add(row, 1)
            result = backtrack(index + 1)
            if result is not None:
                return result
            add(row, -1)
            selected.pop()
        return backtrack(index + 1)

    result = backtrack(0)
    if result is None:
        fail("no selection satisfies the frozen constraints")
    validate_quotas(
        result,
        singleton_family,
        majority_variant,
        doubled_runs,
        human_participants,
    )
    return result, singleton_family, majority_variant, doubled_runs

def main():
    if len(sys.argv) != 8:
        fail(
            "usage: pilot-selector-v1.0.py CANDIDATES OUTPUT FREEZE "
            "SELECTION_ID MASTER_SEED REGISTRY_SHA256 APPROVER_ID"
        )
    candidate_path, output_path, freeze_path = map(Path, sys.argv[1:4])
    selection_id = sys.argv[4]
    master_seed_raw, registry_hash, approver_id = sys.argv[5:8]
    script_path = Path(__file__).resolve()
    if script_path.name != f"pilot-selector-{SCRIPT_VERSION}.py":
        fail("script filename/version mismatch")
    if not re.fullmatch(r"[0-9]+", master_seed_raw):
        fail("master seed must be a nonnegative integer")
    if not re.fullmatch(r"[0-9a-f]{64}", registry_hash):
        fail("registry SHA-256 must be lowercase hexadecimal")
    if not re.fullmatch(r"PSEL-[A-Za-z0-9][A-Za-z0-9._-]*", selection_id):
        fail("invalid pilot_selection_id")
    if not approver_id.strip():
        fail("freeze approver ID is required")
    for path, pattern, label in (
        (candidate_path, rf"pilot-candidates-{SCRIPT_VERSION}\.csv", "input"),
        (output_path, rf"pilot-selection-{SCRIPT_VERSION}\.csv", "output"),
        (
            freeze_path,
            rf"pilot-selection-freeze-{SCRIPT_VERSION}\.csv",
            "freeze",
        ),
    ):
        if not re.fullmatch(pattern, path.name):
            fail(f"{label} filename/version mismatch")
    if output_path.exists() or freeze_path.exists():
        fail("output and freeze paths must not already exist")
    rows, human_participants = read_candidates(candidate_path)
    result, singleton, majority, doubled = select_pilot_items(
        rows, int(master_seed_raw), human_participants
    )
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("x", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=OUTPUT_FIELDS)
        writer.writeheader()
        for order, row in enumerate(result, start=1):
            writer.writerow({"selection_order": order, **row})
    output_hash = file_sha256(output_path)
    freeze_fields = (
        "pilot_selection_id",
        "selection_script_path",
        "selection_script_version",
        "selection_script_sha256",
        "master_seed",
        "generated_at",
        "input_path",
        "input_sha256",
        "output_path",
        "output_sha256",
        "prompt_registry_sha256",
        "singleton_family",
        "majority_variant",
        "modelA_doubled_run",
        "modelB_doubled_run",
        "freeze_approved_by",
    )
    freeze_row = {
        "pilot_selection_id": selection_id,
        "selection_script_path": script_path.as_posix(),
        "selection_script_version": SCRIPT_VERSION,
        "selection_script_sha256": file_sha256(script_path),
        "master_seed": master_seed_raw,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "input_path": candidate_path.resolve().as_posix(),
        "input_sha256": file_sha256(candidate_path),
        "output_path": output_path.resolve().as_posix(),
        "output_sha256": output_hash,
        "prompt_registry_sha256": registry_hash,
        "singleton_family": singleton,
        "majority_variant": majority,
        "modelA_doubled_run": doubled["modelA"],
        "modelB_doubled_run": doubled["modelB"],
        "freeze_approved_by": approver_id,
    }
    with freeze_path.open("x", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=freeze_fields)
        writer.writeheader()
        writer.writerow(freeze_row)
    print(
        f"PASS pilot selection: selected={len(result)} "
        f"input_sha256={freeze_row['input_sha256']} "
        f"output_sha256={output_hash}"
    )

if __name__ == "__main__":
    main()
# PILOT_SELECTOR_END
```

실행 시 실제 버전 경로·ID·seed·승인자를 명시한다.

```bash
set -eu
: "${PILOT_SELECTION_SCRIPT:?버전이 명시된 선택 스크립트 경로를 설정하시오}"
: "${PILOT_CANDIDATES:?버전이 명시된 108행 후보 파일을 설정하시오}"
: "${PILOT_OUTPUT:?버전이 명시된 선택 출력 경로를 설정하시오}"
: "${PILOT_FREEZE:?버전이 명시된 동결 기록 경로를 설정하시오}"
: "${PILOT_SELECTION_ID:?실제 PSEL- ID를 설정하시오}"
: "${PILOT_MASTER_SEED:?비음수 정수 master seed를 설정하시오}"
: "${PROMPT_REGISTRY_SHA256:?동결 레지스트리 SHA-256을 설정하시오}"
: "${PILOT_APPROVER_ID:?실제 승인자 ID를 설정하시오}"

python3 "$PILOT_SELECTION_SCRIPT" \
  "$PILOT_CANDIDATES" "$PILOT_OUTPUT" "$PILOT_FREEZE" \
  "$PILOT_SELECTION_ID" "$PILOT_MASTER_SEED" \
  "$PROMPT_REGISTRY_SHA256" "$PILOT_APPROVER_ID"
```

같은 입력·스크립트·master seed를 별도 빈 출력 경로에서 재실행하면 선택 출력 SHA-256이 같아야 한다. `generated_at` 때문에 동결 기록 자체의 해시는 달라질 수 있으므로 재현성 비교 대상은 선택 출력이다. 스크립트는 정확한 4/4/3·상황군 2/2/2/2/2/1·변이 6/5·모델별 반복 2/1/1·인간 참여자 1/1/1을 내부 검증한 뒤에만 파일을 동결한다.

#### 선택기 실행 검증 fixture

아래 fixture는 검증 전용 합성 후보이며 연구 자료로 이동하지 않는다. 실행 시간을 출력하고 11개 quota를 독립적으로 다시 검사한다.

```bash
set -eu
: "${PILOT_SELECTION_SCRIPT:?pilot-selector-v1.0.py 경로를 설정하시오}"
case "$PILOT_SELECTION_SCRIPT" in
  */pilot-selector-v1.0.py|pilot-selector-v1.0.py) ;;
  *) echo "ERROR selector filename/version mismatch" >&2; exit 1 ;;
esac

fixture_dir=$(mktemp -d)
trap 'rm -rf "$fixture_dir"' EXIT
candidate="$fixture_dir/pilot-candidates-v1.0.csv"
output="$fixture_dir/pilot-selection-v1.0.csv"
freeze="$fixture_dir/pilot-selection-freeze-v1.0.csv"

python3 - "$candidate" <<'PY'
import csv
import sys
from pathlib import Path

path = Path(sys.argv[1])
fields = (
    "blind_item_id",
    "source",
    "prompt_id",
    "family_id",
    "variant_id",
    "run_id",
    "participant_id",
)
rows = []
for source in ("modelA", "modelB"):
    for number in range(1, 13):
        for run_id in ("1", "2", "3"):
            rows.append({
                "blind_item_id": f"VALIDATOR_TEST_ONLY-{source}-{number}-{run_id}",
                "source": source,
                "prompt_id": f"P{number:02d}",
                "family_id": f"F{(number + 1) // 2}",
                "variant_id": "A" if number % 2 else "B",
                "run_id": run_id,
                "participant_id": "",
            })
for participant_id in ("HU-PTEST1", "HU-PTEST2", "HU-PTEST3"):
    for number in range(1, 13):
        rows.append({
            "blind_item_id": (
                f"VALIDATOR_TEST_ONLY-{participant_id}-{number}"
            ),
            "source": "human",
            "prompt_id": f"P{number:02d}",
            "family_id": f"F{(number + 1) // 2}",
            "variant_id": "A" if number % 2 else "B",
            "run_id": "",
            "participant_id": participant_id,
        })
with path.open("x", encoding="utf-8", newline="") as handle:
    writer = csv.DictWriter(handle, fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows)
PY

/usr/bin/time -p python3 "$PILOT_SELECTION_SCRIPT" \
  "$candidate" "$output" "$freeze" PSEL-VALIDATOR-TEST 424242 \
  aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa \
  APPROVER-VALIDATOR-TEST

python3 - "$output" "$freeze" <<'PY'
import csv
import sys
from collections import Counter
from pathlib import Path

output_rows = list(
    csv.DictReader(Path(sys.argv[1]).open(encoding="utf-8"))
)
freeze_rows = list(
    csv.DictReader(Path(sys.argv[2]).open(encoding="utf-8"))
)
assert len(output_rows) == 11
assert len(freeze_rows) == 1
freeze = freeze_rows[0]
assert Counter(row["source"] for row in output_rows) == Counter(
    {"modelA": 4, "modelB": 4, "human": 3}
)
families = Counter(row["family_id"] for row in output_rows)
assert sorted(families.values()) == [1, 2, 2, 2, 2, 2]
assert families[freeze["singleton_family"]] == 1
variants = Counter(row["variant_id"] for row in output_rows)
assert sorted(variants.values()) == [5, 6]
assert variants[freeze["majority_variant"]] == 6
for source in ("modelA", "modelB"):
    runs = Counter(
        row["run_id"] for row in output_rows if row["source"] == source
    )
    assert sorted(runs.values()) == [1, 1, 2]
    assert runs[freeze[f"{source}_doubled_run"]] == 2
humans = Counter(
    row["participant_id"]
    for row in output_rows
    if row["source"] == "human"
)
assert sorted(humans.values()) == [1, 1, 1]
print("PASS pilot selector fixture: exact quotas verified")
PY
```

### 9.2 독립 파일럿과 코드북 동결

1. 서로 다른 두 인간 평가자가 같은 11개 항목을 상대 점수·메모 없이 독립 코딩한다.
2. 두 원점수 파일을 잠근 뒤에만 차원별 불일치, Z1·Z2·Z3 기록 차이와 판단 불가능 사유를 대조한다.
3. 두 평가자는 불일치가 문구 모호성, 분석 단위 차이, 증거 누락 또는 실제 대안 해석에서 생겼는지 검토한다. 문화 분석 에이전트는 요청받은 블라인드 사례에 비채점 자문만 제공할 수 있다.
4. 수정이 필요하면 정의, 앵커, 포함·제외 규칙, 예시와 기록 필드를 고치고 변경 이유·제안자·영향 차원·이전 및 새 버전을 모두 기록한다.
5. 수정이 없으면 실제 검토 결과를 `변경 없음`으로 기록하고 그 근거를 남긴다.
6. 본 코딩 전에 코드북을 동결한다.
7. 동결된 코드북으로 **11개 전부를 두 인간 평가자가 다시 독립 코딩**한다. 최초 파일럿 점수는 덮어쓰지 않고 별도 보존한다.
8. 재코딩 완료와 독립성 검증 뒤에만 나머지 97개 본 코딩으로 진행한다.

### 9.3 파일럿 변경 기록 빈 스키마

```csv
change_id,review_date,old_codebook_version,new_codebook_version,dimension_or_field,issue_observed,decision,exact_change,rationale,affected_blind_item_ids,proposer_ids,approver_id,recode_scope,freeze_timestamp
```

실제 불일치 검토 때 실제 값을 새 행에 기록한다. 변경이 없더라도 11개 재코딩과 동결 기록은 생략하지 않는다.

## 10. 본 코딩과 평가자 간 신뢰도

### 10.1 본 코딩

- 파일럿에 사용되지 않은 **나머지 97개**가 본 코딩 집합이다. 두 평가자는 동결 코드북으로 이 97개를 처음 코딩하며, 이 점수 쌍이 주 신뢰도 분석의 유일한 입력이다.
- 파일럿 11개는 최초 훈련·불일치 검토 점수와 동결 코드북 재코딩 점수를 모두 가지지만 97개 주 분석에는 들어가지 않는다.
- 두 인간 평가자는 출처가 가려지고 독립적으로 무작위화된 파일을 각자 코딩한다.
- 결과 분석 에이전트는 전달, 완전성 검사, 계산과 분석만 수행하며 점수를 생성·변경하지 않는다.
- 원점수, Z1·Z2·Z3, 근거, 반례, 결측 사유를 평가자별 파일에 보존한다.
- 불일치 협의는 두 독립 파일을 잠근 뒤 두 인간 평가자만 수행한다. 파일럿의 `rater_1_initial`, `rater_2_initial`, `rater_1_frozen_recode`, `rater_2_frozen_recode`, 본 코딩의 `rater_1_original`, `rater_2_original`을 덮어쓰지 않는다. `consensus_score`와 `consensus_rationale`은 별도 파일에 기록한다.
- 협의값은 평가자 간 신뢰도 계산 입력으로 사용하지 않는다.

### 10.2 선형 가중 Cohen의 카파

여섯 채점 차원 각각에 대해 실제 두 평가자의 독립 점수만 사용하여 **선형 가중 Cohen의 카파**를 계산한다. 점수 범주가 0·1·2일 때 일치 가중치는 다음과 같이 사전 고정한다.

```text
w(i,j) = 1 - |i-j| / 2

w(0,0)=1, w(0,1)=0.5, w(0,2)=0
w(1,0)=0.5, w(1,1)=1, w(1,2)=0.5
w(2,0)=0, w(2,1)=0.5, w(2,2)=1

κw = (Po,w - Pe,w) / (1 - Pe,w)
```

세 분석 집합을 섞지 않고 별도로 산출한다.

1. **주 분석:** 파일럿에 전혀 들어가지 않은 97개 본 코딩 항목의 최초 독립 점수만 사용한다.
2. **보정 진단:** 11개 파일럿의 동결 코드북 재코딩 점수만 사용한다. 코드북 수정에 영향을 준 최초 파일럿 점수는 이 진단 입력으로 쓰지 않는다.
3. **민감도 분석:** 97개 본 코딩 최초 점수와 11개 동결 코드북 재코딩 점수를 합친 108개를 사용한다. 최초 파일럿 점수나 협의값을 섞지 않는다.

각 차원·분석 집합별로 사용한 쌍의 수, 3×3 혼동표, 단순 일치율, 평가자별 점수 분포, `Po,w`, `Pe,w`와 계산 코드 버전을 함께 보존한다. 보정 진단이나 108개 민감도 결과를 97개 주 결과로 표현하지 않는다.

### 10.3 결측과 해석 규칙

- 한 평가자의 차원 점수가 없으면 값을 대치하거나 협의값으로 채우지 않는다. 해당 항목은 그 차원의 카파 계산에서만 제외한다.
- 차원별 포함 쌍 수와 제외 수, 각 제외 사유를 보고한다.
- 주 분석은 차원별 최대 97쌍, 보정 진단은 최대 11쌍, 민감도 분석은 최대 108쌍이다. 결측 때문에 달라진 실제 `paired_n`을 각 집합에 별도로 보고한다.
- 두 평가자 모두 점수를 기록했지만 근거 열이 비어 있으면 계산 전에 완전성 오류로 돌려보내며 점수를 추정하지 않는다.
- 한 차원에서 범주 변이가 없어 분모가 0이 되면 카파를 임의로 0이나 1로 만들지 않고 `정의 불가`로 보고하고 분포와 단순 일치율을 제시한다.
- 카파 해석에 사후적인 합격 임계값을 만들지 않는다. 기존 문헌의 보편 임계값을 이 연구의 통과 기준으로 자동 적용하지 않는다.
- 높은 카파는 코드북의 내용 타당성, 중국 문화 적합성 또는 신소룡 이론 구현을 증명하지 않는다.

### 10.4 신뢰도 산출물 빈 스키마

```csv
analysis_population,score_source,dimension,codebook_version,weighting_scheme,eligible_n,paired_n,excluded_n,exclusion_reasons,agreement_count,simple_agreement,po_weighted,pe_weighted,kappa_weighted,calculation_status,script_version,input_hash,output_hash
```

`analysis_population`은 `primary_untouched_97`, `calibration_frozen_recode_11`, `sensitivity_all_108` 중 하나로 기록한다. `score_source`는 각 집합에 허용된 독립 원점수 파일만 식별한다. 실제 두 인간 평가자의 독립 점수가 모두 회수된 뒤 실제 계산값을 새 행에 기록한다.

## 11. 데이터 구조와 무결성

### 11.1 권장 폴더 구조

```text
data/
  protocol/
  prompts/
    registry/
  schedules/
  manifests/
  pilot-prompt/
  raw/
    ai/
    human-restricted/
  blinded/
  coding/
    rater-1-restricted/
    rater-2-restricted/
    consensus-restricted/
  derived/
    reliability/
    analysis/
  audit/
  consent-restricted/
  contact-restricted/
  keys-restricted/
```

민감한 실제 파일은 기관 승인 저장소에 두며, 저장소 경로가 바뀌면 실제 위치와 접근 통제를 데이터 관리 기록에 남긴다. Git에는 프로토콜, 비민감 코드와 빈 스키마만 두고 동의서, 식별 키, 제한 원문과 자격 증빙 원본을 커밋하지 않는다.

### 11.2 파일명 규칙

- AI 원문: `AI_<record_id>_<prompt_id>_r<repetition>.txt`
- 인간 제한 원문: `HU_<record_id>_<prompt_id>.txt`
- 블라인드 사본: `BL_<blind_item_id>.txt`
- 평가자 파일: `coding_<rater_id>_<codebook_version>.csv`
- 협의 파일: `consensus_<codebook_version>.csv`
- 프롬프트 레지스트리: `prompt-registry-v<주버전>.<부버전>.csv`
- AI entity config: `ai-entities-v<주버전>.<부버전>.csv`
- 인간 entity config: `human-entities-v<주버전>.<부버전>.csv`
- 일정 generator: `wiki/research/scripts/generate_experiment_schedules.py`
- AI 실행 일정: `ai-execution-schedule-v<주버전>.<부버전>.csv`
- AI 일정 동결 기록: `ai-execution-schedule-freeze-v<주버전>.<부버전>.csv`
- 인간 제시 일정: `human-presentation-schedule-v<주버전>.<부버전>.csv`
- 인간 일정 동결 기록: `human-presentation-schedule-freeze-v<주버전>.<부버전>.csv`
- 파일럿 선택 스크립트: `pilot-selector-v<주버전>.<부버전>.py`
- 파일럿 선택 출력: `pilot-selection-v<주버전>.<부버전>.csv`
- 파일럿 선택 동결 기록: `pilot-selection-freeze-v<주버전>.<부버전>.csv`
- AI 매니페스트: `ai-complete-v<주버전>.<부버전>.csv`
- 인간 매니페스트: `human-complete-v<주버전>.<부버전>.csv`
- 감사 로그: `audit-events_<version>.jsonl`

제한 원자료 파일은 접근 통제를 위해 `AI_`·`HU_` 출처 폴더 규칙을 사용하되 실제 모델명과 참여자 특성을 파일명에 넣지 않는다. 평가자에게 전달하는 블라인드 사본·패킷·코딩 파일에는 출처 유형, 모델, 참여자, 반복이나 관계 변이를 드러내는 문자열을 넣지 않는다. `record_id`와 `blind_item_id` 대응은 제한 키에서만 확인한다.

매니페스트 검증은 “최신” 파일을 자동 탐색하거나 가변 별칭을 사용하지 않는다. 실행자는 실제 버전 매니페스트·일정·일정 동결 기록 경로와 동결 기록 SHA-256을 AI/HUMAN 환경 변수에 각각 명시하고, 두 명령 모두 같은 실제 버전 레지스트리 경로·해시를 사용한다. 5.5와 6.8의 명령은 모든 파일명 버전, 일정 파일 해시와 동결 기록 자체의 외부 기대 해시를 검사한다. 감사 로그에는 각 환경 변수의 경로·해시, 검증 시각과 검증 명령 버전을 기록한다.

### 11.3 원문 불변성과 버전 관리

1. 수집 원문은 저장 직후 UTF-8 바이트 기준 SHA-256을 만들고 읽기 전용으로 전환한다.
2. 오탈자, 비식별화 또는 형식 정규화가 필요해도 원문을 덮어쓰지 않는다. 새 파생 파일과 변환 로그를 만들고 부모 해시를 기록한다.
3. AI 출력은 실패 시도까지 삭제하지 않고 시도 로그에 보존한다.
4. 인간 원문은 내용 변경 금지 원칙을 따르되, 참여자의 승인된 철회·삭제 권리가 불변성보다 우선한다.
5. 프로토콜, 프롬프트, 코드북, 분석 코드와 매니페스트는 버전 번호와 변경 이유를 가진다. 새 매니페스트 버전을 만들 때 이전 버전을 읽기 전용으로 보존하며, 결과를 본 뒤 과거 버전을 조용히 교체하지 않는다.
6. 모든 분석 산출물은 입력 파일 해시, 코드 버전, 실행 시각과 담당자를 기록한다.

### 11.4 감사 추적

감사 로그는 추가 전용으로 관리한다. 잘못된 행을 지우지 않고 새 정정 이벤트로 이전 이벤트를 참조한다.

```csv
event_id,event_timestamp,actor_id,action_type,target_path,target_hash,parent_event_id,reason,protocol_version,authorization_reference
```

실제 사건이 발생할 때 실제 값을 새 행에 기록한다. 수집, 이동, 해시 검증, 블라인드 생성, 접근, 코드북 동결, 계산, 철회와 삭제를 포함한다.

### 11.5 보안

- 최소 권한 원칙으로 원문, 동의, 식별 키, 평가자 증빙과 분석 파일의 접근 권한을 분리한다.
- 저장 중·전송 중 암호화를 사용하고 기관 승인 백업과 복구 절차를 적용한다.
- 식별 키와 동의 기록은 원문과 다른 제한 위치에 둔다.
- 평가자에게는 블라인드 사본만 전달하고 개인 기기 복제·외부 AI 업로드를 금지한다.
- 접근 권한, 보관 기간, 키 폐기와 파기 담당자를 실제 기관 정책에 맞춰 기록한다.

### 11.6 철회 처리

1. 운영자는 승인된 연락 경로로 접수된 철회 요청의 실제 접수 일시와 범위를 확인한다.
2. 연결 키가 남아 있고 삭제가 가능한 시기라면 해당 인간 원문, 분석용 사본과 파생 자료를 승인된 정책에 따라 제거하고 데이터셋을 재생성한다.
3. 감사 로그에는 응답 내용 없이 철회 처리 ID, 권한 근거, 영향 파일 범주, 처리 일시와 재계산 필요 여부만 남긴다.
4. 연결 키가 폐기되고 직접식별자가 제거되어 자료가 실질적으로 비식별화된 뒤 특정 자료를 찾을 수 없는 조건은 동의 전에 명확히 알린다.
5. 철회로 인간 완료 매니페스트가 36개 미만이 되면 결과 분석을 중단한다. 승인된 절차로 새 참여자를 모집·동의·수집하고 36개를 다시 검증하기 전에는 게이트를 열지 않는다.

## 12. 중단·진행 게이트와 인계

### 12.1 단계별 게이트

| 게이트 | 진행 조건 | 조건 미충족 시 |
| --- | --- | --- |
| G0 윤리·프로토콜 동결 | 적용되는 기관 윤리 상태, 동의문, 공유 프롬프트 레지스트리·코드북 초안, 보안 계획 승인 | 모집·수집 중단 |
| G1 AI 수집 시작 | 실행 시 확정한 두 모델, 접근 권한, 검증된 프롬프트 레지스트리·72셀 일정·동결 기록·셀 seed 정책 | AI 실행 중단 |
| G2 인간 수집 시작 | 실제 운영자, 모집 기준, 검증된 36셀 일정·동결 기록, 동의·철회·가명처리·비식별화 절차와 승인 저장소 | 인간 모집·수집 중단 |
| G3 수집 완료 | 중복 없는 AI 72행, 인간 36행, 원문·해시 연결, 참여자별 유효 동의 상태 | 결과 분석 차단, 실험 전 원고만 허용 |
| G4 평가자 파일럿 시작 | 서로 다른 실제 인간 평가자 2명, 자격·훈련·독립성·블라인드 기록 | 코딩 중단 |
| G5 본 코딩 시작 | 검증된 선택 스크립트·seed·quota로 뽑은 11개 독립 파일럿, 불일치 검토, 코드북 동결, 11개 전부 재코딩 | 나머지 97개 코딩 중단 |
| G6 신뢰도·결과 분석 | 97개 본 코딩, 11개 동결 재코딩, 최초 점수 보존, 세 분석 집합·결측 규칙·계산 코드 동결 | 점수·카파·경향 산출 중단 |
| G7 경험적 원고 작성 | G3∼G6 통과, 실제 분석표와 자료 ID 추적 가능 | 결과·논의 대신 실험 전 방법만 작성 |
| G8 제출 평가 | 근거 귀속, 윤리, 자료 추적, 최신 학술지 요건과 사용자 승인 | 제출 차단 |

**절대 게이트:** 72개 AI 완료 매니페스트, 36개 인간 완료 매니페스트, 서로 다른 두 실제 인간 평가자 기록과 참여자별 실제 동의 상태 중 하나라도 없으면 결과 분석·경험적 초안·카파 보고로 진행하지 않는다.

### 12.2 결과 분석 에이전트 인계

[결과 분석 에이전트](../agents/result-analysis-agent.md)에 다음을 전달한다.

- 동결 프로토콜·공유 프롬프트 레지스트리·AI/인간 일정과 동결 기록·코드북 버전과 해시
- AI 72행·인간 36행 완료 매니페스트와 검증 출력
- 제한 키 관리자가 만든 출처 중립 평가 패킷, 블라인드 ID와 무작위화 감사 기록
- 두 인간 평가자의 가명 자격·훈련·독립성 기록
- 파일럿 선택 스크립트·master seed·입출력 해시·quota 검증과 11개 파일럿의 최초·동결 후 독립 코딩, 불일치 검토와 변경 기록
- 97개 본 코딩, 11개 최초·재코딩, 결측 사유, 협의 파일과 세 신뢰도 분석 입력

결과 분석 에이전트는 완전성을 검증하고 실제 점수로 계산·분석할 뿐 평가자로 점수를 만들지 않는다.

### 12.3 초안작성 에이전트 인계

[초안작성 에이전트](../agents/draft-writing-agent.md)에 현재 게이트 상태를 명시해 전달한다.

- G3∼G6 전: 실험 전 설계, 예정 방법, 제한과 개발용 예시만 전달한다.
- G3∼G6 후: 실제 자료 ID, 독립 점수, 신뢰도 계산, 반례·불일치와 표본 제한을 함께 전달한다.
- 어떤 단계에서도 인증되지 않은 신소룡 직접 인용, 미수집 결과나 모델 우열을 전달하지 않는다.

### 12.4 평가 에이전트 인계

[평가 에이전트](../agents/evaluation-agent.md)에 근거 원장, 모든 게이트 증빙, 매니페스트 검사, 윤리·철회 기록, 블라인드·평가자·파일럿·코딩·계산 감사와 원고를 전달한다. 평가 에이전트는 증거로 `통과`, `보완`, `제출 차단`을 판정하며, 자료가 없으면 통과를 추정하지 않는다.

## 13. 재사용 기록 템플릿

모든 템플릿은 빈 스키마 또는 작성 지시다. 예시 사람, 모델, 날짜, 점수와 상태 행을 넣지 않는다.

### 13.1 프롬프트 동결 기록

```csv
prompt_version,freeze_date,approver_id,approved_prompt_ids,technical_pilot_ids,change_log_path,protocol_hash,decision_log_reference
```

동결 시 확인된 실제 값을 새 행에 기록한다.

### 13.2 동의 상태 기록

```csv
consent_record_id,participant_id,information_version,information_delivered_at,questions_resolved_at,decision_status,decision_recorded_at,withdrawal_deadline_explained,linkage_destruction_explained,ethics_reference,custodian_id
```

각 참여자가 실제 결정을 내릴 때 실제 값을 새 행에 기록한다. 동의하지 않은 사람의 대화 자료는 수집하지 않는다.

직접식별자와 연결 정보는 완료 매니페스트에 넣지 않고 다음 세 제한 접근 파일로 분리한다.

```csv
contact_record_id,participant_name,contact_channel_type,contact_channel_value,recruitment_contact_purpose,withdrawal_contact_purpose,access_role,retention_end_date,destruction_status,destruction_event_id
```

```csv
consent_record_id,participant_name,consent_signature_or_econfirmation,consent_decision,consent_timestamp,information_version,ethics_reference,access_role,retention_end_date,destruction_status,destruction_event_id
```

```csv
linkage_record_id,participant_id,contact_record_id,consent_record_id,created_at,authorized_custodian,withdrawal_lookup_allowed_until,linkage_destruction_date,destruction_status,destruction_event_id
```

모집·동의·연결 시 실제 값을 새 행에 기록한다. `retention_end_date`, `withdrawal_lookup_allowed_until`, `linkage_destruction_date`는 기관 승인 문서의 실제 날짜를 수집 전에 확정하며 임의 날짜를 넣지 않는다. 폐기 전에는 `destruction_status`를 완료로 표시하지 않고, 폐기 후 실제 감사 사건 ID를 연결한다.

### 13.3 출처 마스킹 기록

```csv
blind_item_id,source_record_id,randomization_run_id,source_key_path,evaluator_packet_path,evaluator_packet_hash,prompt_registry_sha256,scenario_context_verified,source_metadata_absent,masking_checked_by,masking_checked_at
```

제한 접근 파일에 실제 대응값을 기록한다. 평가자에게는 7.4의 출처 중립 상황 문맥과 블라인드 대화가 든 평가 패킷만 제공한다.

### 13.4 협의 기록

```csv
blind_item_id,coding_phase,dimension,rater_1_score_record_id,rater_1_independent_score,rater_2_score_record_id,rater_2_independent_score,consensus_score,consensus_rationale,discussion_date,codebook_version,source_still_blinded
```

독립 코딩을 잠근 뒤 실제 협의가 이루어진 항목만 새 행에 기록한다. `pilot_initial`, `pilot_frozen_recode`, `main_untouched` 단계의 독립 점수와 합의값은 서로 다른 행으로 보존하며 원점수나 재코딩 점수를 수정하지 않는다.

### 13.5 재코딩 범위 기록

```csv
recode_id,trigger_date,old_codebook_version,new_codebook_version,changed_dimension,reason,affected_item_ids,affected_raters,approved_by,recode_started_at,recode_completed_at,original_files_preserved
```

동결 뒤 변경이 승인된 경우에만 실제 범위와 값을 기록한다. 범위가 승인되기 전에는 본 코딩을 재개하지 않는다.

### 13.6 최종 게이트 점검표

- [ ] 실제 기관 윤리 조건과 동의·철회 문구가 승인됐다.
- [ ] 공유 프롬프트 레지스트리와 AI 실행·인간 제시 일정·동결 기록의 버전, 순서 master seed 또는 RNG 상태, entity config, generator 경로·버전·해시와 canonical replay 결과가 검증됐다.
- [ ] AI 매니페스트가 프로그램 검사에서 정확히 72행이다.
- [ ] 인간 매니페스트가 프로그램 검사에서 정확히 36행이다.
- [ ] 모든 인간 자료에 가명 ID, 유효 동의 상태, 무AI 작성 확인과 원문 해시가 있다.
- [ ] 서로 다른 두 인간 평가자의 자격·훈련·독립성·블라인드 기록이 있다.
- [ ] 평가 패킷은 동결 상황 문맥과 레지스트리 해시를 포함하고 출처·모델·참여자·반복을 가린다.
- [ ] 파일럿 선택 스크립트·master seed·입출력 해시와 정확한 quota를 검증했고, 출처 균형 11개 파일럿, 불일치 검토, 코드북 동결과 11개 재코딩이 기록됐다.
- [ ] 파일럿 밖 97개 본 코딩 원점수, 11개 최초·동결 재코딩과 협의값이 서로 분리돼 있다.
- [ ] 여섯 차원별 선형 가중 Cohen의 카파가 97개 주 분석, 11개 보정 진단, 108개 민감도 분석에서 각각 재현된다.
- [ ] 철회·결측·블라인드 훼손·재시도·제외 기록이 감사 추적에 있다.
- [ ] 경험적 문장은 실제 자료 ID와 계산 파일로 역추적된다.

하나라도 확인되지 않으면 완료 표시를 하지 않고 해당 게이트로 돌아간다.

## 14. 승인 근거와 내부 연결

### 14.1 핵심 연구 문서

- [승인된 연구 설계 명세](../../docs/superpowers/specs/2026-06-27-shen-xiaolong-ai-discourse-design.md)
- [실험·논문 실행 계획](../../docs/superpowers/plans/2026-06-27-shen-xiaolong-ai-discourse-papers.md)
- [공유 이론 프레임워크](../shen-xiaolong-cultural-grammar-framework.md)
- [승인된 근거 원장](shen-xiaolong-evidence-ledger.md)

### 14.2 에이전트 카드

- [통합 관리자 에이전트](../agents/integrated-manager-agent.md)
- [자료수집 에이전트](../agents/source-collection-agent.md)
- [중국어 문화 분석 에이전트](../agents/chinese-culture-analysis-agent.md)
- [AI 실험 설계 에이전트](../agents/ai-experiment-design-agent.md)
- [결과 분석 에이전트](../agents/result-analysis-agent.md)
- [초안작성 에이전트](../agents/draft-writing-agent.md)
- [평가 에이전트](../agents/evaluation-agent.md)

### 14.3 프로젝트 로그

- [프로젝트 로그 안내](../project-log/README.md)
- [결정 기록](../project-log/decisions.md)
- [진행 기록](../project-log/progress.md)
- [리뷰 기록](../project-log/review-notes.md)
- [출처 기록](../project-log/source-notes.md)

### 14.4 이 프로토콜에 사용한 승인 방법 근거

아래 자료는 모두 [근거 원장](shen-xiaolong-evidence-ledger.md)에 승인된 범위로 수록된 항목이다. 이 목록 밖의 방법 출처를 이 키트의 근거로 추가하지 않았다.

- Li(2004)와 Sun(2019): 화제 연쇄의 구조·통합 기능과 단순 빈도 해석의 한계.
- Chen and Ng(2015), Yang et al.(2021): 영형대명사 위치, 조응성·영 조응어 판별, 선행사 해소·영 조응의 구분.
- Li and Yu(2021), Huang et al.(2014), Zhang and Liu(2016): 의합·명시 연결과 담화 분석 단위의 기능적 판정.
- Wuyun(2022): 개체 연속성과 의미 관계를 함께 보는 담화 응집성.
- Gu(1990), Mao(1994), Chen et al.(2013), Liu et al.(2021): 관계·권력·거리·세대·매체 변이를 고려하는 화용 분석.
- C-Eval, CMMLU, CDEval, CBBQ, DialogBench: 중국어 원형 과제, 모델 조건 기록, 인간 검토와 대화 과업 설계의 비교 근거. 해당 벤치마크 점수를 이 연구의 담화 점수로 사용하지 않는다.
- Gregori-Giralt and Menéndez-Varela(2021), Weigle(1998), Artstein and Poesio(2008), O'Connor and Joffe(2020): 루브릭 내용 검토, 평가자 훈련, 순서형 평정의 가중 일치도와 투명한 코딩 절차.

직접 인용, 판본·쪽수와 사용 한계는 근거 원장의 현재 승인 상태를 따른다. 이 프로토콜은 실험과 기록 방법을 제공할 뿐 어떠한 경험적 결과도 보고하지 않는다.
