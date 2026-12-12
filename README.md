# 🚀 AD PILOT AI V3.0

### AI Advertising Performance & Sales Strategy Agent

> 데이터 분석부터 광고주별 세일즈 전략 수립까지,
> 생성형 AI를 활용한 광고 영업 업무 자동화 솔루션

---

## 1. Project Overview | 프로젝트 개요

AD PILOT AI는 광고 성과 데이터를 기반으로 주요 KPI를
자동 분석하고, 광고주의 성장 기회를 발굴하여 맞춤형
세일즈 전략을 제안하는 생성형 AI 에이전트입니다.

실제 이커머스 광고 영업 업무의 구조를 참고하여
반복적인 데이터 분석 업무를 효율화하고,
데이터 기반 의사결정을 지원하기 위해 개발하였습니다.

본 프로젝트는 세종사이버대학교 과제 및
생성형 AI·AI 에이전트 활용 공모전 출품을 목적으로
제작한 프로토타입입니다.

## 2. Problem | 개발 배경

기존 광고 영업 업무에서는 다음과 같은 어려움이 있습니다.

- 다수의 광고주 성과를 개별적으로 분석해야 하는 부담
- 광고비 증액 기회 및 우선순위 파악의 어려움
- 광고주별 맞춤형 세일즈 전략 수립에 필요한 시간
- 반복적인 보고서 및 제안 이메일 작성 업무

이러한 문제를 해결하기 위해 데이터 분석과
생성형 AI를 결합한 업무 지원 에이전트를 개발하였습니다.

## 3. Key Features | 주요 기능

| 기능 | 상세 내용 |
|---|---|
| Dashboard | 전체 광고 성과 및 주요 KPI 시각화 |
| Performance Analysis | 광고주별 성과 및 성장률 분석 |
| Sales Opportunity | 광고비 증액 검토 대상 및 영업 우선순위 도출 |
| Budget Simulation | 광고 예산 변경에 따른 가상 성과 시뮬레이션 |
| AI Sales Strategy | Gemini 기반 맞춤형 세일즈 전략 생성 |
| Report Download | 광고 성과 분석 결과 다운로드 |

## 4. AI Agent Workflow | 에이전트 작동 구조

1. 광고 데이터 업로드
2. Python 기반 KPI 자동 계산
3. 광고주별 성과 진단 및 영업 기회 분류
4. 분석 도구 실행 및 예산 시뮬레이션
5. Gemini API 기반 맞춤형 전략 생성
6. 세일즈 제안 및 이메일 초안 작성
7. 분석 결과 다운로드

## 5. Technology Stack | 활용 기술

- Python : 데이터 처리 및 분석 로직
- Pandas : 광고 데이터 분석
- Streamlit : 웹 애플리케이션 구현
- Plotly : 데이터 시각화
- Google Gemini API : 생성형 AI 전략 수립
- Function Calling : 분석 도구 연계
- Cursor AI / ChatGPT : 개발 지원
- GitHub : 소스 코드 관리 및 공유

## 6. Dataset | 데이터 구성

본 프로젝트는 실제 기업의 내부 데이터가 아닌
가상의 광고 데이터를 활용하였습니다.

- 광고주 : 30개 업체
- 분석 기간 : 2026년 6월 ~ 11월
- 데이터 규모 : 180행
- 카테고리 : Food, Electronics, Beauty,
  Fashion, Home & Living

### 주요 분석 지표

- GMV
- Ad Spend
- Ad Revenue
- ROAS
- Target Achievement
- Ads Penetration
- CTR / CVR / CPC
- MoM Growth

## 7. How to Run | 실행 방법

### 라이브러리 설치

```bash
pip install -r requirements.txt
```

### Gemini API Key 설정

프로젝트 폴더에 .env 파일을 생성하고
본인의 Gemini API Key를 입력합니다.

```env
GEMINI_API_KEY=YOUR_API_KEY
```

### 애플리케이션 실행

```bash
python -m streamlit run app.py
```

브라우저에서 localhost:8501에 접속합니다.

## 8. Expected Impact | 기대 효과

- 반복적인 광고 성과 분석 업무 효율화
- 데이터 기반 광고주 관리 및 우선순위 설정
- 광고비 증액 검토 기회 발굴
- 맞춤형 세일즈 전략 수립 지원
- 광고주 제안 자료 작성 시간 단축

## 9. Future Work | 향후 발전 방향

- 광고 성과 예측 모델 추가
- 카테고리별 광고 효율 벤치마크 고도화
- 광고주별 맞춤형 추천 알고리즘 개선
- 정기 성과 분석 및 알림 기능 구현
- 업무 생산성 개선 효과 정량적 검증

## 10. Demo Video | 시연 영상

YouTube 시연 영상 업로드 예정

---

## Disclaimer

본 프로젝트는 교육 및 공모전 출품을 목적으로
개발된 독립적인 AI 프로토타입입니다.

실제 기업의 내부 데이터 및 기밀정보를 사용하지 않았으며,
광고 성과 판단 기준과 시뮬레이션 결과는 가상의 기준과
가정에 기반합니다.

AI가 생성한 전략은 의사결정 지원용이며,
실제 광고 성과를 보장하지 않습니다.

---

**AD PILOT AI V3.0**

*From Data to Insight, From Insight to Action.*
