# 대한민국 코로나19 전후 예방접종률과 감염병 발생 변화 분석 에이전트

## 연구 주제와 목적
**주제: 대한민국의 코로나19 전후 예방접종률 변화와 백신 예방 가능 감염병 발생률 변화 분석**

본 프로젝트의 주된 목적은 코로나19 이전·유행기·이후 국내 예방접종률이 어떻게 달라졌는지, 백신으로 예방 가능한 감염병의 발생 건수와 발생률이 같은 기간 어떻게 변화했는지를 국내 공공데이터로 비교하는 것이다.

**영유아 사망률은 부가 분석 주제**다. 감염병 발생 변화가 영유아의 중증 질환·입원·사망 부담과 어떤 관련이 있는지 살펴본다.

## 핵심 연구 질문
1. 코로나19 전후 국내 영유아·어린이 예방접종률은 어떻게 변화했는가?
2. 백신 예방 가능 감염병의 연도별 발생 건수와 인구 대비 발생률은 어떻게 변화했는가?
3. 예방접종률과 질병별 발생률은 어떤 관계를 보이는가?
4. 마스크·거리두기·등교 및 모임 감소 등 코로나19 방역조치는 이 변화에 어떤 영향을 주었는가?
5. (부가) 영유아의 감염병 중증·사망 부담과 영아 사망률은 어떻게 변화했는가?

## 비교 기간
- 코로나19 이전: 2017~2019년
- 코로나19 유행기: 2020~2022년
- 코로나19 이후: 2023년 이후 (현재 감염병 발생 원자료는 2024년까지)

## 현재 저장된 국내 데이터
- `data/observed_global_regional_indicators.csv`: 기존 국내 6세 완전접종률·영아 사망률 자료. 원본 유지.
- `data/kdca_vaccine_preventable_disease_cases_2017_2024.csv`: 2017~2024년 예방접종 대상 감염병 국내 신고 건수(전 연령 합계).
- `reports/covid_before_after_vaccine_preventable_diseases.md`: 감염병 발생 변화 분석.
- `reports/preliminary_analysis.md`: 기존 접종률·영아 사망률 보조 분석.
- `reports/research_framework.md`: 개정된 연구 주제와 분석 방법.

## 주 분석 지표
- 백신별·연령별 접종률 및 완전접종률
- 감염병별 연간 신고 환자 수
- 연령별 인구 10만 명당 발생률
- 코로나19 전·중·후 기간별 평균 및 변화율
- 예방접종률과 질병별 발생률의 연도별 추이 및 관련성

## 부가 분석 지표
- 0세 및 1~4세 감염병 발생·입원·중증·사망
- 영아 사망률 및 사망원인별 추이
- 백신 예방 가능 감염병의 영유아 사망 부담

## 해석 원칙
현재 질병별 CSV는 국내 전 연령 신고 건수이며, 인구분모를 반영한 발생률이 아니다. 영유아 발생률로 해석하지 않는다. 감염병 감소를 백신 효과로 단정하지 않으며, 방역조치·의료이용·검사 및 신고 변화 등을 함께 고려한다.

## 국내 공식 출처
- 질병관리청 예방접종 대상 감염병 발생 현황: https://www.kdca.go.kr/kdca/3247/subview.do
- 질병관리청 전국 어린이 예방접종률: https://cert.kdca.go.kr/irhp/infm/goVcntInfo.do?menuCd=165&menuLv=1
- 국가데이터처 KOSIS: https://kosis.kr/
- e-나라지표 영아 사망률: https://www.index.go.kr/unity/potal/eNara/sub/showStblGams3.do?freq=Y&idx_cd=H0033&period=N&stts_cd=H003301

## 그래프
- `reports/figures/01_childhood_vaccination_coverage.svg`: 완전접종률
- `reports/figures/02_infant_mortality.svg`: 영아 사망률(부가 분석)
- `reports/figures/04_period_average_comparison.svg`: 영아 사망률 기간별 평균(부가 분석)
- `reports/figures/05_vaccination_vs_infant_mortality.svg`: 접종률과 영아 사망률의 탐색적 관계(부가 분석)
